"""The world of features/runs.feature's steps (test_runs.py, runs_steps.py): mail_client_world's, with the runs, the
participants, the effects, the branches, the skills and the directives the Givens name, kept before the request."""
import subprocess
import sys

import pytest

from mail_client_world import kept, store


def runs():
    import runs as service
    return service


def mailboxes():
    import mailboxes as service
    return service


@pytest.fixture
def rw(world):
    world.update({"participants": {}, "with": {}, "runs": {}, "on": {}, "lost": set(), "effects": {}, "has": {},
                  "firsts": {}, "lasts": {}, "branches": {}, "branch_of": None, "skills": {}, "directives": {},
                  "shop": {}, "started": None, "refused": None, "named": {}})
    return world


def text_of(world, m):
    return world["messages"].setdefault(m, "The text of " + m)


def dead_host():
    """The id of a process that has exited: a run it hosted has lost its state."""
    proc = subprocess.Popen([sys.executable, "-c", "pass"])
    proc.wait()
    return proc.pid


def kept_participants(world):
    for c, names in world["with"].items():
        store().set_participants(world["dir"], world["ids"][c], names)


def kept_runs(world):
    """The conversations, their messages, participants and branches, and the runs and effects the Givens name: a run
    on a conversation whose host is gone when its status is `lost`, each with a node response in its log, and an
    effect of no run named an effect of another run, on a conversation of its own."""
    for c in world["conversations"]:
        first, last = world["firsts"].get(c), world["lasts"].get(c)
        if first:
            world["held"].insert(0, (c, first))
        if last:
            text_of(world, "between " + c)
            world["held"].extend([(c, "between " + c), (c, last)])
    kept(world)
    kept_participants(world)
    if world["branch_of"]:
        c, b = world["branch_of"]
        store().set_branch(world["dir"], world["ids"][c], world["branches"][b])
    for r, c in world["on"].items():
        world["runs"][r] = runs().start(world["dir"], world["ids"][c],
                                        host=dead_host() if r in world["lost"] else None).run
        runs().log(world["runs"][r], {"node": "lost-node", "response": "A lost response of " + r})
    for e, r in world["effects"].items():
        if r is None:
            other = store().start(world["dir"], "Another conversation")[0]
            r = "other-" + e
            world["runs"][r] = runs().start(world["dir"], other).run
        runs().effect(world["runs"][r], "effect " + e)


def asked(world, c):
    """Ask the runs service to start a run on the conversation c, as the watcher does; what it returned or its
    refusal."""
    world["refused"] = None
    try:
        world["started"] = runs().start(world["dir"], world["ids"][c])
    except runs().Refused as refused:
        world["refused"] = refused
