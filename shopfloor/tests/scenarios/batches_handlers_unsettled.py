"""Handlers of batches' lines of a settled question that never stops its batch (r559-r565, i1834, r569, i1842), first in their keys'
chains. The world is batches_world's batch of two items, one depending on the other: the scenario's prerequisite `p1` is
the item file `b9`, an item no Given names a dependency of `b2` where the scenario needs one (r562).

r559, r561: `work batch amend` run for real on the prerequisite, its lines changed on main (batches_handlers_amend's
`_change`), the dependent's task `done`, or its worktree holding a file not committed. r560: that amendment run, then
the prerequisite's task `done` and its finish routed by `work batch route`; r569: its park instead. r562: the amendment refused for real, and
what holds the settler to say so: its definition, its prompt and its reply schema. r563-r565: the settler's reply
routed (batches_handlers_open_question's `settles`), that of a settler ending with no outcome, or refusing with no
reason, being the one the graph's own node run gives in its place, its `claude` stood in for."""
import json
import re
import sys
import types
from pathlib import Path

import backlog_items
import batch_git
import batch_plan
import langgraph_nodes
import langgraph_reply
import langgraph_runtime
from plumbing import plugin_home

B, T, F = (sys.modules[n] for n in ("shop_backlog_world", "shop_batches_world", "shop_world_four"))
MINE = {"r559", "r560", "r561", "r562", "r563", "r564", "r565", "r569"}
LOOSE = "uncommitted change in a dependent workspace"
ENDLESS, UNREASONED = "settler ending with no outcome", "refusal with no reason"
PREREQUISITE, DEPENDENT = "i9", "i2"
SETTLE = "settlers.settle"


def _scenario(step):
    return sys.modules["vocab"].vocab4.requested.scenario(step.request.node)


def tag(step):
    found = _scenario(step)
    if found is None or Path(found.feature.filename).stem != "batches":
        return None
    return next((t for t in found.tags if t in MINE), None)


def world(step):
    return step.context.setdefault("unsettled", {})


def _sibling(stem):
    return next(m for m in list(sys.modules.values())
                if getattr(m, "__file__", None) and Path(m.__file__).name == "%s.py" % stem)


def asking():
    return _sibling("batches_handlers_open_question")


def first(template, *terms):
    """`four`, the handler put first in the chain of each key, tried for a scenario of these lines alone."""
    def mark(fn):
        def held(step):
            return fn(step) if tag(step) else False
        for term in terms:
            F.four(template, term, "backlog", "batches")(held)
            chain = F.CHAINS[(template, term)]
            chain.insert(0, chain.pop())
        return fn
    return mark


@first("GivenK", "open question", "prerequisite", "dependency", "reopened task", "worktree", "uncommitted change",
       "task", "item", "batch")
def introduced(step):
    """The things the When builds: which items, tasks and changes there are is read off the scenario's line."""


@first("GivenK_A", "prerequisite", "item", "task", "reopened task")
def with_status(step):
    """`the status of the prerequisite p1 is in-batch`, `of the task t1 is done`: as the When builds them."""


@first("GivenDoes", "settle", "amend", "finish", "park", "on", "has", "holds", "wait", "wait for")
def related(step):
    """How the scenario's things stand to one another, as the When builds them."""


def build(step, prerequisite, dependent):
    """The batch of the items `prerequisite` and `dependent`, each with its task `done`, the second depending on the
    first: its name."""
    tasks = step.context.setdefault("given", {}).setdefault("task", {})
    step.context["given"].setdefault("item", {})
    for name, fields in ((prerequisite, {}), (dependent, {"depends_on": [B.ident(prerequisite)]})):
        B.write_item(step, name, status="in-batch", **fields)
        step.context["given"]["item"][name] = {}
        tasks["task of %s" % name] = {"item": name, "status": "done"}
    for name in T.named(step, "task"):      # the scenario's own name of a task: its item's is known
        tasks[name] = tasks.pop("task of %s" % (prerequisite if tag(step) in ("r560", "r562") else dependent))
    T.prepare(step)
    T.ensure_batch(step)
    world(step).update(batch=T.batch_name(step, next(iter(step.context["given"]["batch"]))),
                       prerequisite=B.ident(prerequisite), dependent=B.ident(dependent))
    return world(step)["batch"]


def task_of(step, item):
    """The task of the item file `item` in the batch's plan, as it stands."""
    return next(t for t in batch_plan.find(step.repo, world(step)["batch"]).tasks if t.item == item)


def loosen(step):
    """The dependent's worktree, holding a file not committed."""
    task = task_of(step, world(step)["dependent"])
    tree = batch_git.tree_path(step.repo, "%s-%s" % (world(step)["batch"], task.task))
    batch_git.add_tree(step.repo, tree, task.branch)
    (tree / "half.txt").write_text("half\n")


def standing(step):
    """The base's files and every branch's head: what a refused request leaves as it was."""
    return (T.git(step, "for-each-ref", "--format=%(refname) %(objectname)", "refs/heads"),
            T.git(step, "status", "--porcelain"),
            [(step.repo / backlog_items.rel_of(step.repo, world(step)[k])).read_bytes()
             for k in ("prerequisite", "dependent")])


def amend(step, name):
    """`work batch amend` run on the item `name`, its lines changed: its envelope."""
    _sibling("batches_handlers_amend")._change(step, name)
    world(step)["before"] = standing(step)
    done = T.run_batch(step, "amend", B.ident(name), "--json")
    assert done.stdout, (step.text, done.stderr)
    return json.loads(done.stdout)


@first("WhenRuns", "`work batch amend`")
def amends(step):
    """`the person amends the prerequisite p1`."""
    build(step, PREREQUISITE, "i1")
    if tag(step) == "r561":
        loosen(step)
    world(step)["response"] = amend(step, PREREQUISITE)


def finished(step):
    """The dependent's task reopened by an amendment of the prerequisite, whose own task is then finished (r560), or
    which is then parked (r569): that finish or park routed."""
    build(step, PREREQUISITE, "i1")
    said = amend(step, PREREQUISITE)
    assert said["outcome"] == "done", said
    batch = batch_plan.find(step.repo, world(step)["batch"])
    own = task_of(step, world(step)["prerequisite"])
    reply = T.outside(step) / "reply.json"
    if tag(step) == "r569":
        node, about = "batches.park", ("--item", own.item)
        reply.write_text(T.run_batch(step, "park", batch.name, own.item, "--question", "Which?", "--json").stdout)
        assert backlog_items.find(step.repo, own.item).status == "needs-input", reply.read_text()
    else:
        node, about = "batches.finish", ("--task", own.task)
        next(t for t in batch.tasks if t.task == own.task).status = "done"
        batch_plan.commit(step.repo, batch, [], "work batch done: the amended item's task")
        reply.write_text(json.dumps({"outcome": "done", "content": "%s done" % own.task, "errors": []}))
    done = T.run_batch(step, "route", batch.name, "--from", node, "--outcome", "done", "--reply", str(reply), *about,
                       "--json")
    assert done.stdout, (step.text, done.stderr)
    world(step)["response"] = json.loads(done.stdout)


def given_by_the_run(final):
    """The reply the graph's node run of a settler gives, its `claude` printing `final` as its final result."""
    held = types.SimpleNamespace(run=langgraph_runtime.run_agent, log=langgraph_runtime.log_node_run,
                                 chosen=langgraph_runtime.chosen)
    langgraph_runtime.run_agent = lambda *_args, **_kw: langgraph_nodes.answered(final)
    langgraph_runtime.log_node_run = lambda *_args: None
    langgraph_runtime.chosen = lambda _node: {"agent": "question-settler", "model": None, "effort": None}
    try:
        node = {"operation": SETTLE, "invokes": {"plugin agent": "question-settler"}}
        request = {"operation": SETTLE, "batch": "batch-1", "task": "t1", "item": "b1", "branch": "batch-1-b1",
                   "open question": "Which?", "batch brief": "/b/brief.md"}
        return langgraph_runtime.ran_alone(node, request, None)[3]
    finally:
        langgraph_runtime.run_agent, langgraph_runtime.log_node_run = held.run, held.log
        langgraph_runtime.chosen = held.chosen


FINALS = {ENDLESS: {"type": "result", "is_error": True, "result": "API Error: overloaded"},
          UNREASONED: {"type": "result", "is_error": False, "structured_output": {"outcome": "refused"}}}


def settled(step):
    """r563-r565: the settler's refusal with the line's reason, routed."""
    O, w = asking(), world(step)
    batch = O.built(step)
    task = next(iter(step.context["given"]["task"]))
    O.world(step).update(batch=batch, task=task)
    w.update(batch=batch, item=B.ident(step.context["given"]["task"][task]["item"]), asked=O.QUESTION % "o1",
             reason=next(r for r in (LOOSE, ENDLESS, UNREASONED) if r in step.text))
    said = {"outcome": "refused", "reason": LOOSE}
    if w["reason"] in FINALS:
        given = given_by_the_run(FINALS[w["reason"]])
        said = dict(json.loads(given["text"] or "{}"), outcome=given["outcome"])
    w["response"] = O.settles(step, said["outcome"], said, w["asked"])


@first("WhenHappens", "refuse", "complete")
def replies(step):
    """The finish of the prerequisite's task (r560) or its park (r569), the amendment refused (r562), or the settler's refusal routed."""
    if tag(step) in ("r560", "r569"):
        finished(step)
    elif tag(step) == "r562":
        build(step, "i1", DEPENDENT)
        loosen(step)
        world(step)["response"] = amend(step, "i1")
    else:
        settled(step)


@first("ThenDoes", "set")
def reopened(step):
    """`the batches service sets the status of the task t1 to running`."""
    said = world(step)["response"]
    assert said["outcome"] == "done", (step.text, said)
    assert task_of(step, world(step)["dependent"]).status == "running", step.text


@first("ThenDoes", "keep", "write", "has", "wait", "wait for", "on")
def waits(step):
    """The reopened task, the dependent's own, kept as waiting for the prerequisite (r559); the open question is on the
    task of the amended item (r562)."""
    w = world(step)
    if tag(step) == "r562":
        assert task_of(step, w["prerequisite"]).task == T.task_id(step, T.named(step, "task")[0]), step.text
        return
    import batch_waiting  # here, not above: the vocabulary's audit loads this file beside scripts that may not hold it
    batch, task = batch_plan.find(step.repo, w["batch"]), task_of(step, w["dependent"])
    assert batch_waiting.waits_for(step.repo, batch, task) == [w["prerequisite"]], step.text
    assert batch_waiting.waits_for(step.repo, batch, task_of(step, w["prerequisite"])) == [], step.text


@first("ThenDoes", "refuse")
def refuses(step):
    """The amendment refused with its reason, changing nothing; of the settler (r562), what holds it to refuse with
    that reason: its definition, its prompt and the reasons its reply schema lets it give."""
    w = world(step)
    said = w["response"]
    assert said["outcome"] == "refused" and said["errors"][0]["reason"] == LOOSE, (step.text, said)
    assert standing(step) == w["before"], step.text
    if tag(step) == "r562":
        definition = (plugin_home.AGENTS / "question-settler.md").read_text()
        assert re.search(r"depends on yours.*Refuse with `%s`" % LOOSE, definition), step.text
        assert LOOSE in langgraph_reply.schema_of(SETTLE)["properties"]["reason"]["enum"], step.text


@first("ThenDoes", "name")
def names(step):
    """The item whose workspace holds the change (r561); the reason, in the settler's prompt (r562) or in the question
    the item is parked with (r563)."""
    w = world(step)
    if tag(step) == "r561":
        assert "item:%s" % w["dependent"] in w["response"]["errors"][0]["names"], (step.text, w["response"])
    elif tag(step) == "r562":
        asked = {"operation": SETTLE, "batch": w["batch"], "task": "t1", "item": w["prerequisite"], "branch": "x",
                 "open question": "Which?", "batch brief": "/b/brief.md"}
        assert "`%s`" % LOOSE in langgraph_nodes.prompt({"operation": SETTLE}, asked, None), step.text
    else:
        assert LOOSE in w["response"]["content"]["requests"][0]["question"], (step.text, w["response"])


def requests(step):
    said = world(step)["response"]
    assert said["outcome"] == "returned", (step.text, said)
    return said["content"]["requests"]


@first("ThenDoes", "park")
def parks(step):
    """One park of the item, its question the implementer's own, with the reason only where the line names it."""
    w = world(step)
    why = " (%s)" % LOOSE if w["reason"] == LOOSE else ""
    assert requests(step) == [{"operation": "batches.park", "batch": w["batch"], "item": w["item"],
                               "question": w["asked"] + why, "lines": ["batches#%s" % tag(step)]}], (
        step.text, w["response"])


@first("ThenDoes", "finish")
def finishes(step):
    """One finish of the reopened task, the dependent's own."""
    w = world(step)
    task = task_of(step, w["dependent"])
    assert requests(step) == [{"operation": "batches.finish", "batch": w["batch"], "task": task.task,
                               "item": w["dependent"], "lines": ["batches#%s" % tag(step)]}], (step.text, w["response"])
