"""The world of features/runs.feature's steps (test_runs.py, runs_steps.py, runs_handoff_steps.py): mail_client_world's,
with the runs, the participants, the effects, the branches, the checkpoints, the skills and the directives the Givens
name, and each conversation a handoff is of made long, kept before the request."""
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
                  "branches": {}, "branch_of": None, "skills": {}, "directives": {}, "handoffs": {}, "references": {},
                  "checkpoints": {}, "shop": {}, "started": None, "refused": None, "named": {}})
    return world


def handoff():
    import handoff as service
    return service


def checkpoints():
    import checkpoints as service
    return service


LONG, BUDGET = 24, 1000     # a long conversation's turns, of 100 tokens each, and the budget it is given


def long_conversations(world):
    """Each conversation a handoff is of made long, past its budget: turns of a hundred tokens each, the person's
    and the agent's in turn, a message a handoff references among the first of them, the person's last."""
    referenced = {world["handoffs"][h]: m for h, m in world["references"].items()}
    for c in set(world["handoffs"].values()):
        turns = [("person" if n % 2 == 0 else "agent", ("Turn %02d of %s: " % (n, c)).ljust(400, "w"))
                 for n in range(LONG)]
        if c in referenced:
            turns.insert(3, ("person", text_of(world, referenced[c])))
        for author, text in turns + [("person", "The last message of " + c)]:
            store().add(world["dir"], world["ids"][c], author, text)
        handoff().set_budget(world["dir"], world["ids"][c], BUDGET)


def kept_checkpoints(world):
    """The checkpoints the Givens name: one on a branch kept by the run on the conversation with the branch, marking
    its partial work; one on no branch named kept by a run on a conversation of its own, on a branch of its own."""
    for k, b in world["checkpoints"].items():
        if b is not None:
            c, branch = world["branch_of"]
            assert branch == b
            run = next(world["runs"][r] for r, on in world["on"].items() if on == c)
        else:
            other = store().start(world["dir"], "The conversation of " + k)[0]
            store().set_branch(world["dir"], other, "work/elsewhere-" + k)
            run = world["runs"]["other-" + k] = runs().start(world["dir"], other).run
        world["named"][k] = runs().checkpoint(run, work="The partial work of " + k).ref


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
    kept(world)
    long_conversations(world)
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
    kept_checkpoints(world)


def asked(world, c):
    """Ask the runs service to start a run on the conversation c, as the watcher does; what it returned or its
    refusal."""
    world["refused"] = None
    try:
        world["started"] = runs().start(world["dir"], world["ids"][c])
    except runs().Refused as refused:
        world["refused"] = refused
