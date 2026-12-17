"""The world of features/notices.feature's steps (test_notices.py): the mailboxes, subscriptions and notices the Givens
name, kept through notice_store before the request; the request, the notices program run with the command and options
of spec/adapters/cli.toml; and what it kept, read from its files."""
import subprocess
import sys

import pytest


@pytest.fixture
def nw(tmp_path, request, monkeypatch):
    rootpath = request.config.rootpath
    monkeypatch.syspath_prepend(str(rootpath / "scripts"))
    return {"dir": tmp_path, "program": rootpath / "scripts" / "notices.py", "run": None,
            "participants": {}, "milestones": {}, "keys": {}, "mailboxes": {}, "subscriptions": {}, "notices": {},
            "unsubscribed": set(), "ids": {}, "before": None}


def program(nw, *args):
    nw["run"] = subprocess.run([sys.executable, str(nw["program"]), "--root", str(nw["dir"]), *args],
                               capture_output=True, text=True, env={"PATH": "/usr/bin:/bin"})
    return nw["run"]


def store():
    import notice_store
    return notice_store


def milestone(nw, m):
    return nw["milestones"].setdefault(m, "milestone-" + m)


def owner(nw, box):
    """The participant whose mailbox `box` is, the box's own name when no Given says."""
    return nw["mailboxes"].setdefault(box, "participant-of-" + box)


def kept(nw):
    """Keep what the Givens name: each subscription in its mailbox, each notice in its mailbox with its key; a mailbox
    the Givens give no subscription, and do not say holds none, follows each milestone the scenario names. Then note
    the notices kept before the request."""
    root, followed = nw["dir"], set()
    for s, given in nw["subscriptions"].items():
        participant = owner(nw, given["mailbox"])
        nw["ids"][s] = store().subscribe(root, participant, given.get("milestone", "milestone-of-" + s))
        followed.add(given["mailbox"])
    for box in nw["mailboxes"]:
        if box not in followed and box not in nw["unsubscribed"]:
            for name in nw["milestones"].values():
                store().subscribe(root, owner(nw, box), name)
    for n, given in nw["notices"].items():
        nw["ids"][n] = store().keep(root, owner(nw, given["mailbox"]), given.get("milestone", "milestone-of-" + n),
                                    given.get("key"))
    nw["before"] = store().notices(root)


def returned(nw):
    """The (id, the fields named) of each line the request printed."""
    run = nw["run"]
    assert run.returncode == 0, run.stderr
    lines = [line.split() for line in run.stdout.splitlines() if line.strip()]
    return {words[0]: dict(word.split("=", 1) for word in words[1:]) for words in lines}


def new_notices(nw):
    return [n for n in store().notices(nw["dir"]) if n not in nw["before"]]
