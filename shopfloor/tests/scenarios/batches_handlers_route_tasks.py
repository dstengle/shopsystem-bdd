"""Handlers of batches' lines of a task repaired for a scenario of no item in the batch (r460, r461, i1560, decision
0193), first in their keys' chains. The scenario is the test of the fixture's `review` capability, which no item of the
batch holds and no change touches, so only a run of it on each task's branch tells whose change breaks it: it fails
where the built files (`src/b<j>.txt`) of the items it names are all there. Of r460 that is the item of the task that
breaks it alone, the plan's last, after the sound task `t2`, of the world's own item; of r461 the item of the last task
and the world's own item together, so it fails in the batch's workspace and in no task's own. The When is
batches_handlers_route_breaking's, the batch's refused submits in a row batches_handlers_submit_refused's, and the kept
changes and workspace of r461 batches_handlers_route_kept's; the Thens read the one next request, a repair of the task
by the scenario's own line, with the failing test, its failure as the refused submit named it, the batch brief and the
branch: the task's own, or, of r461, the batch's."""
import sys

import batch_driver
from plumbing import layout

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
ALONE, TOGETHER = "g460", "g461"
LINES = {ALONE: "batches#r460", TOGETHER: "batches#r461"}
BREAKS = """from pathlib import Path


def test_breaks():
    assert not all(Path(p).exists() for p in %r), "the changes break it"
"""


def group(step):
    """The scenario's group, where it is one of this module's, else None."""
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    if found is None or not found.feature.filename.endswith("/batches.feature"):
        return None
    return next((g for g in LINES if g in found.tags), None)


def world(step):
    return step.context.setdefault("route tasks", {"sound": [], "workspaces": {}})


def first(template, term):
    """`four`, the handler put first in its key's chain."""
    def mark(fn):
        F.four(template, term, "backlog", "batches")(fn)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


def _module(stem):
    """A handler module of the glob, by its file's stem."""
    return next(m for m in list(sys.modules.values())
                if getattr(m, "__file__", None) and m.__file__.endswith("/%s.py" % stem))


def _test(step):
    lay = layout.located(step.repo)
    return "%s::test_breaks" % lay.relative(lay.scenario_test(_module("batches_handlers_reach").CAPABILITY))


@first("GivenDoes", "fail")
def breaks(step):
    """`the scenario s1 breaks in the workspace w1`, of the batch or of a task; `no scenario of an item in the batch b1
    breaks in the workspace w1` and `the scenario s1 breaks in no workspace of a task`: the test the When writes, of no
    item's capability, fails in the one and in none of the other."""
    if group(step) is None:
        return False


@first("GivenDoesNot", "fail")
def breaks_not(step):
    """`the scenario s1 does not break in the workspace w3`: the workspace of a task whose change is sound."""
    if group(step) is None:
        return False
    world(step)["sound"].append(F.parts(step)[-1][1])


@first("GivenDoes", "follow")
def follows(step):
    """`no task of the batch b1 follows ...`: the task the line repairs is the plan's last (`_last`)."""
    if group(step) is None:
        return False


@first("GivenDoes", "has")
def has_workspace(step):
    """`the task t1 has the workspace w2`, `the batch b1 has the workspace w1`: the worktrees the shop makes."""
    if group(step) is None:
        return False
    (k1, n1), (k2, n2) = F.parts(step)
    if k2 not in ("workspace", "worktree"):
        return False
    if k1 == "task":
        world(step)["workspaces"][n2] = n1


def _sound(step):
    """The scenario's tasks in whose workspaces the test does not fail."""
    found = world(step)
    return [found["workspaces"][w] for w in found["sound"]]


def _last(step):
    """The task the line repairs put after every other task of the batch, so in r460 the sound one comes first."""
    if group(step) is None:
        return
    tasks = step.context["given"]["task"]
    tasks["t1"] = tasks.pop("t1")


T.BEFORE_BATCH.append(_last)


@first("WhenHappens", "refuse")
def written(step):
    """The test of no item written before the batch is made, failing where the items' built files it names all are;
    the When itself is route_breaking's."""
    if group(step) is None:
        return False
    for task in _sound(step):
        B.write_item(step, T.OWN_IN, title="an item the world builds", status="in-batch")
        T.given(step, "item", T.OWN_IN)
        T.given(step, "task", task).update(item=T.OWN_IN, status="done")
    items = [T.given(step, "task", "t1")["item"]] + ([T.OWN_IN] if group(step) == TOGETHER else [])
    reach, lay = _module("batches_handlers_reach"), layout.located(step.repo)
    step.context["delivery"] = reach.delivery(step)
    reach.make_tests(step)
    lay.scenario_test(reach.CAPABILITY).write_text(BREAKS % (["src/%s.txt" % B.ident(i) for i in items],))
    return False


def _repair(step):
    """The one repair the route returned, by the scenario's own line, with the run going on."""
    found = step.context["route breaking"]["response"]
    assert found["outcome"] == "returned", (step.text, found)
    requests = found["content"]["requests"]
    assert [(r["operation"], r["lines"]) for r in requests] == [
        ("implementers.repair", [LINES[group(step)]])] and found["content"]["ends"] is None, (step.text, found)
    return requests[0]


def _batch(step):
    return T.batch_name(step, next(iter(step.context["given"]["batch"])))


@first("ThenDoes", "has")
def then_has(step):
    """`the scenario s1 has the failure f1`: the repair holds the failing test and its failure, as the refused submit
    named it; `the batch b1 has the batch brief b2`: the brief `work batch start` writes; `the workspace w1 has the
    branch b2`: the batch's branch."""
    if group(step) is None:
        return False
    kinds = tuple(k for k, _ in F.parts(step))
    if kinds == ("scenario", "failure"):
        found = _repair(step)
        named = [n for e in step.context["route breaking"]["refusal"]["errors"] for n in e.get("names") or []]
        failures = [n.split(":", 1)[1].strip() for n in named if n.startswith("failure:")]
        assert found["scenario"] == [_test(step)] and found["file"] == [], (step.text, found)
        assert len(failures) == 1 and found["failure"] == failures, (step.text, found, named)
        assert "the changes break it" in failures[0], (step.text, failures)
    elif kinds == ("batch", "batch brief"):
        assert _repair(step)["batch brief"] == str(batch_driver.path(step.repo, _batch(step))), step.text
    elif kinds in (("workspace", "branch"), ("worktree", "branch")):
        assert _repair(step)["branch"] == _batch(step), (step.text, _repair(step))
    else:
        return False


@first("ThenDoes", "repair")
@first("ThenDoesNot", "repair")
def repairs(step):
    """`the driver repairs the task t1 with ...`: the one repair is the task's, on its own branch where it breaks the
    test alone, with the batch's branch where the tasks break it together; `does not repair the task t2`: none is the
    sound task's."""
    if group(step) is None:
        return False
    found = _repair(step)
    task = next(n for k, n in F.parts(step) if k == "task")
    if step.template == "ThenDoesNot":
        assert task in _sound(step) and found["task"] != T.task_id(step, task), (step.text, found)
        return
    own = T.task_row(step, task)[1]
    assert found["task"] == T.task_id(step, task) == "t%d" % len(step.context["given"]["task"]), (step.text, found)
    assert found["branch"] == (own if group(step) == ALONE else _batch(step)) and found["kept change"], (step.text, found)
    assert found["scenario"] and found["failure"] and found["batch brief"], (step.text, found)
