"""The world of features/threads.feature's steps (test_threads.py): the conversations, their participants, subjects and
messages, the mailboxes that hold them and a listing a participant was given, kept through conversation_store and
mailboxes before the request; the request, the threads program run with the command and options of
spec/adapters/cli.toml; and what it returned, read from its output."""
import subprocess
import sys

import pytest

ELSEWHERE = "participant-elsewhere"     # the one a conversation no Given puts a participant in is with


@pytest.fixture
def tw(tmp_path, request, monkeypatch):
    rootpath = request.config.rootpath
    monkeypatch.syspath_prepend(str(rootpath / "scripts"))
    return {"dir": tmp_path, "program": rootpath / "scripts" / "threads.py", "run": None,
            "participants": {}, "subjects": {}, "phrases": {}, "messages": {}, "contains": {},
            "conversations": {}, "mailboxes": {}, "listings": {}, "listed": set(), "ids": {}}


def program(tw, *args):
    tw["run"] = subprocess.run([sys.executable, str(tw["program"]), "--root", str(tw["dir"]), *args],
                               capture_output=True, text=True, env={"PATH": "/usr/bin:/bin"})
    return tw["run"]


def store():
    import conversation_store
    return conversation_store


def boxes():
    import mailboxes
    return mailboxes


def participant(tw, p):
    return tw["participants"].setdefault(p, "participant-" + p)


def conversation(tw, c):
    return tw["conversations"].setdefault(c, {"with": [], "subject": None, "messages": [], "boxes": []})


def owner(tw, box):
    """The participant whose mailbox `box` is, the box's own name when no Given says."""
    return tw["mailboxes"].setdefault(box, "participant-of-" + box)


def text(tw, m):
    """The words of the message m: each phrase it contains among them."""
    return " ".join(["Message %s says" % m] + [tw["phrases"][p] for p in tw["contains"].get(m, [])])


def _keep(tw, c):
    given, root = tw["conversations"][c], tw["dir"]
    id_, _ = store().start(root, tw["subjects"].get(given["subject"]) or "Subject of " + c)
    tw["ids"][c] = id_
    store().set_participants(root, id_, given["with"] or [ELSEWHERE])
    for m in given["messages"]:
        store().add(root, id_, "person", text(tw, m))
    for box in given["boxes"]:
        boxes().hold(root, owner(tw, box), id_)


def kept(tw):
    """Keep what the Givens name. A listing the Givens say does not hold a conversation is a list of the threads run
    before that conversation was kept; every message no conversation holds is kept in one with no participant named."""
    left_out = {c for listing in tw["listings"].values() for c in listing["not"]}
    for c in [c for c in tw["conversations"] if c not in left_out]:
        _keep(tw, c)
    for listing in tw["listings"].values():
        if listing["not"]:
            listing["stdout"] = program(tw, "list", "--participant", listing["of"]).stdout
    for c in [c for c in tw["conversations"] if c in left_out]:
        _keep(tw, c)
    held = {m for given in tw["conversations"].values() for m in given["messages"]}
    loose = [m for m in tw["messages"] if m not in held]
    if loose:
        id_, _ = store().start(tw["dir"], "Elsewhere")
        store().set_participants(tw["dir"], id_, [ELSEWHERE])
        for m in loose:
            store().add(tw["dir"], id_, "person", text(tw, m))


def returned(tw):
    """The output of the request, which succeeded."""
    run = tw["run"]
    assert run.returncode == 0, run.stderr
    return run.stdout


def returned_ids(tw, stdout=None):
    """The id of each conversation a request returned: the lines `<id> <subject>`."""
    lines = (stdout if stdout is not None else returned(tw)).splitlines()
    return [line.split(" ", 1)[0] for line in lines if line.split(" ", 1)[0].isdigit()]


def returned_subjects(tw):
    return [line.split(" ", 1)[1] for line in returned(tw).splitlines()
            if line.split(" ", 1)[0].isdigit() and " " in line]
