"""The product feature of a follow-up in features/epics.feature (r42, i1632; decision 0213), beside epics_handlers.py
and epics_handlers_then.py:
`a product feature p1` only named, `the item i1 moves forward the product feature p1` written as the item's
`feature: feature-p1` (epics_world's `write_item`); the Thens read the follow-up `work epic follow-up` wrote: its
file says the same `feature:`, and the epics service keeps it (the run said done, the follow-up's file in its commit).
Each takes a step only in a scenario of the epics capability, tried before epics_handlers' and epics_handlers_then's
own (it is loaded after them)."""
import sys

E = sys.modules["shop_epics_world"]
W = sys.modules["shop_work_queue_world"]
local = W.local


def said(name):
    """What the scenario's product feature `p<n>` is named by in an item's file (backlog_handlers_feature's)."""
    return "feature-%s" % name


def moves(step):
    return step.term in ("move forward", "moves forward")


@local("GivenK", "product feature")
def given_feature(step):
    """`a product feature p1`: named by the item that moves it forward."""
    if not E.mine(step):
        return False
    return None


@local("GivenDoes")
def given_moves(step):
    """`the item i1 moves forward the product feature p1`: the item written with `feature: feature-p1`."""
    if not E.mine(step) or not moves(step):
        return False
    E.world(step).setdefault("features", {})[step.names[0]] = said(step.names[-1])
    return None


def follow_up_file(step, name):
    """The follow-up's file the run wrote, from what it said."""
    return E.layout.located(step.repo).backlog / ("%s.md" % E.said_item(step, name))


@local("ThenDoes")
def then_follow_up(step):
    """`the follow-up f1 moves forward the product feature p1`: its file says `feature: feature-p1`; `the epics
    service keeps the follow-up f1`: said done, its file in the run's commit."""
    if not E.mine(step) or not step.names or not step.names[0].startswith("f"):
        return False
    done = step.context["result"]
    assert E.outcome(step) == "done", (step.text, done.stderr)
    path = follow_up_file(step, step.names[0])
    if moves(step):
        assert W.field(path, "feature") == said(step.names[-1]), (step.text, path.read_text())
    elif step.term == "write":
        rel = E.layout.located(step.repo).relative(path)
        assert W.head(step.repo) != step.context["head"] and str(rel) in W.committed(step.repo), (
            step.text, W.committed(step.repo))
    else:
        return False
    return None
