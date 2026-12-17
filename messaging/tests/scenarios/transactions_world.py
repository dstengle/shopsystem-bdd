"""The world of features/transactions.feature's steps (test_transactions.py): the transactions the Givens name, kept
through the transactions program before the request, each taken to its state; what the program kept, read from its
files; and the mail client driven with Textual's pilot to open a transaction's conversation."""
import asyncio
import subprocess
import sys

import pytest

STATES = ("open", "accepted", "countered", "delivered", "withdrawn")
OTHER = {"accepted": "countered", "delivered": "accepted", "open": "accepted", "countered": "open",
         "withdrawn": "accepted"}       # the state a transaction "is not X" is kept in
STEPS = {"open": [], "accepted": ["accept"], "countered": ["counter"], "delivered": ["accept", "deliver"],
         "withdrawn": ["withdraw"]}     # the steps that take an open transaction to each state


@pytest.fixture
def tw(tmp_path, request, monkeypatch):
    rootpath = request.config.rootpath
    monkeypatch.syspath_prepend(str(rootpath / "scripts"))
    return {"dir": tmp_path, "program": rootpath / "scripts" / "transactions.py", "run": None,
            "works": {}, "recipients": {}, "keys": {}, "messages": {}, "transactions": {}, "ids": {},
            "conversations": {}, "held": {}, "mailboxes": {}, "tmessages": {}, "before": None, "screen": None}


def program(tw, *args):
    tw["run"] = subprocess.run([sys.executable, str(tw["program"]), "--root", str(tw["dir"]), *args],
                               capture_output=True, text=True, env={"PATH": "/usr/bin:/bin"})
    return tw["run"]


def transaction(tw, t):
    """What the Givens say of the transaction t: its work, recipient, key and state."""
    return tw["transactions"].setdefault(t, {})


def store():
    import transaction_store
    return transaction_store


def conversation_store():
    import conversation_store
    return conversation_store


def boxes():
    import mailboxes
    return mailboxes


def fields(tw, t):
    return store().fields(tw["dir"], tw["ids"][t])


def messages(tw, t):
    """The (type, text) of every transaction message of the transaction t, in the order kept."""
    return conversation_store().messages(tw["dir"], fields(tw, t)["conversation"])


def snapshot(tw):
    """The transactions kept and the messages of each conversation, before the request."""
    root = tw["dir"]
    tw["before"] = {"transactions": store().ids(root),
                    "messages": {c: len(conversation_store().messages(root, c))
                                 for c, _ in conversation_store().listed(root)}}


def new_messages(tw):
    """The (conversation, type, text) of every message kept since the request began."""
    root, found = tw["dir"], []
    for c, _ in conversation_store().listed(root):
        kept = conversation_store().messages(root, c)
        found += [(c, kind, text) for n, (kind, text) in enumerate(kept)
                  if n >= tw["before"]["messages"].get(c, 0)]
    return found


def step(tw, t, name):
    args = {"counter": ["--message", "The counter-offer of " + t], "deliver": ["--message", "The delivery of " + t]}
    run = program(tw,name, "--transaction", tw["ids"][t], *args.get(name, []))
    assert run.returncode == 0, run.stderr


def kept(tw):
    """Keep the transactions the Givens name, each opened with its work, recipient and key and taken to its state; a
    transaction that holds messages the Givens name is countered, accepted and delivered in turn until it holds as
    many. Then note what is kept before the request."""
    for at, (t, given) in enumerate(tw["transactions"].items()):
        args = ["--work", given.get("work", "work-of-" + t), "--recipient", given.get("recipient", "recipient-of-" + t)]
        args += ["--key", given["key"]] if "key" in given else []
        run = program(tw,"open", *args)
        assert run.returncode == 0, run.stderr
        tw["ids"][t] = run.stdout.split()[0]
        held = tw["held"].get(t, [])
        state = given.get("state") or (None if held else STATES[at % len(STATES)])
        for name in STEPS[state] if state else ["counter", "accept", "deliver"][:len(held) - 1]:
            step(tw, t, name)
        for n, m in enumerate(held):
            tw["tmessages"][m] = (fields(tw, t)["conversation"],) + tuple(messages(tw, t)[n])
        for c, of in tw["conversations"].items():
            if of == t:
                tw["conversations"][c] = fields(tw, t)["conversation"]
    snapshot(tw)


def shown(tw, c):
    """Start the mail client, open the conversation c from the list and keep what it shows: the messages and the
    state of the transaction shown."""
    from mail_client import MailClient
    listed = [n for n, _ in conversation_store().listed(tw["dir"])]
    at = listed.index(tw["conversations"][c])

    async def run():
        app = MailClient(tw["dir"])
        async with app.run_test() as pilot:
            await pilot.pause()
            await pilot.press("ctrl+l", *(["up"] * len(listed)), *(["down"] * at), "enter")
            await pilot.pause()
            text = lambda widget: str(widget.visual).strip()
            tw["screen"] = {"messages": [tuple(text(w).split(":\n", 1)) for w in app.query(".message")],
                            "state": next((text(w) for w in app.query("#shown-state")), "")}
    asyncio.run(run())
