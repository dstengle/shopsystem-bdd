"""The world of features/mail-client.feature's steps (test_mail_client.py): the conversations the Givens name, kept
before the mail client starts, the mail client driven with Textual's pilot and what its screen shows."""
import asyncio
import shlex
import sys
import time

import pytest


@pytest.fixture
def world(tmp_path, request, monkeypatch):
    rootpath = request.config.rootpath
    monkeypatch.syspath_prepend(str(rootpath / "scripts"))
    agent = shlex.join([sys.executable, str(rootpath / "tests" / "scenarios" / "stand_in_agent.py")])
    monkeypatch.setenv("MESSAGING_AGENT", agent)
    gate = tmp_path / "gate"
    gate.write_text("open\n")
    monkeypatch.setenv("STAND_IN_GATE", str(gate))
    return {"dir": tmp_path, "subjects": {}, "subject_of": {}, "listed": set(), "messages": {}, "answers": {},
            "conversations": [], "held": [], "ids": {}, "shows": None, "screen": None, "returned": [],
            "unread": set(), "answering": set(), "standing": set(), "answered": None, "gate": gate,
            "folders": {}, "filed": {}, "empty": set(), "made": set(), "decoy": None, "breaks": {}}


def store():
    import conversation_store
    return conversation_store


def folder(world, c):
    return world["dir"] / "conversations" / world["ids"][c]


def kept_messages(world, c):
    """The (author, text) of each message file of the conversation c, in the order written."""
    files = sorted(p for p in folder(world, c).iterdir() if p.name != "subject.txt")
    return [(p.stem.split("-", 1)[1], p.read_text().strip()) for p in files]


def kept(world):
    """The conversations and the messages the Givens name, kept before the mail client starts."""
    for c in world["conversations"]:
        subject = world["subjects"].get(world["subject_of"].get(c), "Subject of " + c)
        world["ids"][c] = store().start(world["dir"], subject)[0]
        world["subjects"].setdefault("of " + c, subject)
    for f in world["empty"] | world["made"]:
        store().make(world["dir"], world["folders"][f])
    for c, f in world["filed"].items():
        store().file(world["dir"], world["ids"][c], world["folders"][f])
    for c, m in world["held"]:
        store().add(world["dir"], world["ids"][c], "person", world["messages"][m])
    for c in world["unread"]:
        store().set_status(world["dir"], world["ids"][c], "unread")
    for c in world["answering"]:
        answer_on_its_way(world, c)


def answer_on_its_way(world, c):
    """Set the conversation c `answering` with no agent writing its answer: it stands so until the person writes."""
    store().set_progress(world["dir"], world["ids"][c], "answering")
    world["standing"].add(world["ids"][c])


def keep_progress(world):
    """Set every second conversation kept `answering`, so the mail client has both progresses to show."""
    for at, c in enumerate(world["conversations"]):
        if at % 2:
            answer_on_its_way(world, c)


def keep_last_messages(world):
    """Give each conversation kept a last message of its own, and every second one an answer not read, so the list
    has a last message and a status to show for each."""
    for at, c in enumerate(world["conversations"]):
        store().add(world["dir"], world["ids"][c], "person", "A first message of " + c)
        store().add(world["dir"], world["ids"][c], "agent" if at % 2 else "person", "The last message of " + c)
        if at % 2:
            store().set_status(world["dir"], world["ids"][c], "unread")


def screen(app):
    """What the mail client shows: the subjects listed, each conversation's row in the list (its subject, its last
    message and its status), the conversation shown, its messages, the status line, the folders and those offered
    when filing, whether a new conversation's subject is asked for and the widget focused."""
    text = lambda widget: str(widget.visual).strip()
    subject = app.query_one("#subject")
    first = lambda item, kind: next((text(w) for w in item.query(kind)), "")
    rows = [{"subject": first(item, ".subject-line"), "last": first(item, ".last-line"),
             "status": first(item, ".status-line"), "progress": first(item, ".progress-line")}
            for item in app.query("#conversations ListItem")]
    return {"listed": [text(w) for w in app.query(".subject-line")], "rows": rows,
            "subject": text(app.query_one("#shown-subject")),
            "messages": [tuple(text(w).split("\n", 1)) for w in app.query(".message")],
            "status": text(app.query_one("#status")), "progress": next((text(w) for w in app.query("#progress")), ""),
            "folders": [text(w) for w in app.query(".folder-line")], "offered": list(getattr(app, "offered", [])),
            "new": (subject.value,) if subject.display else None,
            "focused": getattr(app.focused, "id", None)}


def answering(world):
    """The conversations kept whose answer an agent is writing (none the Givens set `answering` with no agent)."""
    return [c for c, _ in store().listed(world["dir"])
            if store().progress(world["dir"], c) == "answering" and c not in world["standing"]]


async def settled(world, app, pilot):
    """Wait until every answer on its way has landed and the mail client has shown it."""
    for _ in range(1500):
        seen = getattr(app, "progress", {})     # the progress of each conversation as the mail client saw it last
        if not answering(world) and all(v != "answering" or c in world["standing"] for c, v in seen.items()):
            return
        await pilot.pause(0.02)
    raise AssertionError("an answer is still on its way: %s" % answering(world))


def landed(world):
    """Wait, with no mail client started, until every answer on its way has landed."""
    for _ in range(1500):
        if not answering(world):
            return
        time.sleep(0.02)
    raise AssertionError("an answer is still on its way: %s" % answering(world))


def snapped(world, name):
    """Keep what the mail client shows at this point under `name`."""
    async def action(pilot):
        world[name] = dict(screen(pilot.app), kept={c: store().progress(world["dir"], c)
                                                    for c, _ in store().listed(world["dir"])})
    return action


def written(world, c, m):
    """Open the conversation c and write the message m in it."""
    world["standing"].discard(world["ids"][c])
    return [opened(world, c), keys("ctrl+r"), typed(world["messages"][m]), keys("enter")]


def row(world, c, shown=None):
    """The row of the list that shows the conversation c, by its subject, on the screen `shown` or the last one."""
    subject = (folder(world, c) / "subject.txt").read_text().strip()
    rows = [r for r in (shown or world["screen"])["rows"] if r["subject"] == subject]
    assert len(rows) == 1, (shown or world["screen"])["rows"]
    return rows[0]


def drive(world, *actions, waiting=True, settle=True):
    """Start the mail client on the world's folder, run each action with the pilot, and keep what it shows. Not
    `waiting`, an answer still being written goes on through the actions after it, waited for at the end; not
    `settle`, the mail client quits with it still on its way."""
    from mail_client import MailClient

    async def run():
        app = MailClient(world["dir"])
        async with app.run_test() as pilot:
            await pilot.pause()
            for action in actions:
                await action(pilot)
                if waiting:
                    await settled(world, app, pilot)
                await pilot.pause()
            if settle:
                await settled(world, app, pilot)
            await pilot.pause()
            world["screen"] = screen(app)
    asyncio.run(run())


def typed(text):
    """Type `text`, a line break in it as the key that starts a new line in every terminal (alt+enter)."""
    async def action(pilot):
        await pilot.press(*[{" ": "space", "\n": "alt+enter"}.get(ch, ch) for ch in text])
    return action


def keys(*names):
    async def action(pilot):
        await pilot.press(*names)
    return action


def opened(world, c):
    """Open the conversation c from the list: focus the list, go up to its top, down to c and select it."""
    ids = [world["ids"][k] for k in world["conversations"]]
    return keys("ctrl+l", *(["up"] * len(ids)), *(["down"] * ids.index(world["ids"][c])), "enter")


def gate(world, open_):
    """Let the stand-in agent answer (open) or hold its answer back until the gate opens."""
    async def action(pilot):
        if open_:
            world["gate"].write_text("open\n")
        elif world["gate"].exists():
            world["gate"].unlink()
    return action
