"""Handlers of batches' transition lines of the build flow (r259-r265, r293, r294, i1243) and of a building batch run's entry (r325, i1368): a reply of a node (the batches service's
resume or finish, an implementer's build or repair) and the driver's next request. The driver is the batch workflow,
plugin/workflows/batch.js, over `work batch advance --json`: the When runs the advance over batches_world's batch in
the state the reply leaves, and the Thens read the requests it took (`steps taken`) and the step it returned, and how
the workflow dispatches that step. A resume completed: the scenario's running tasks pending before it, each of an
item of its own no kept change cites. A build or repair completed: the task running, its workspace holding a kept
change that cites its item. A finish refused: the batch's tests fail. A build or repair refused with an open question:
the implementer's question passed to the advance (`--question <task> <text>`)."""
import json
import subprocess
import sys
from pathlib import Path

import batch_driver
import batch_git
from plumbing import plugin_home

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
four, parts = F.four, F.parts
BOTH = ("backlog", "batches")
GROUPS = {"g259", "g260", "g261", "g262", "g264", "g265", "g289", "g290", "g293", "g294", "g325"}
QUESTION = "Which of the two step forms does the line mean?"
FAILING = '[batch]\ntests = "python3 -c \\"raise SystemExit(1)\\""\n'
WORKFLOW = plugin_home.HOME / "workflows" / "batch.js"


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and Path(found.feature.filename).stem == "batches" and bool(GROUPS & set(found.tags))


def world(step):
    return step.context.setdefault("driven", {})


def first(template, term):
    """`four`, the handler put first in its key's chain."""
    def mark(fn):
        four(template, term, *BOTH)(fn)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


@first("GivenDoes", "build")
@first("GivenDoes", "repair")
@first("GivenDoes", "finish")
@first("GivenDoes", "resume")
def given_request(step):
    """`the driver builds (repairs, finishes) the task t1`, `the batches service resumes the batch b1`: the request
    the When's reply is on."""
    if not mine(step):
        return False
    world(step)["request"] = step.term


def _tasks(step):
    return step.context["given"].setdefault("task", {})


def _shape(step, reply):
    """The batch as the reply leaves it, before batches_world makes it."""
    tasks, request = _tasks(step), world(step).get("request")
    for name in T.named(step, "task"):
        tasks.setdefault(name, {})
    items = step.context["given"].setdefault("item", {})
    for name in list(step.context.get("items", {})):
        B.write_item(step, name, status="in-batch")
        items.setdefault(name, {})
    if request == "resume":         # each running task pending before the resume, of an item of its own, unbuilt;
        for k, (name, found) in enumerate(tasks.items()):   # a done task stays done, its item built
            item, done = "i8%d" % (k + 1), found.get("status") == "done"
            B.write_item(step, item, title="an item of the task %s" % name, status="in-batch")
            items[item] = {} if done else {"unbuilt": True}
            found.update(item=item, status="done" if done else "pending")
        return
    for found in tasks.values():
        found["status"] = "running"
    if reply == "refuse" and request == "build":       # asked, not built
        for name in items:
            items[name]["unbuilt"] = True
    if reply == "refuse" and request == "finish":
        step.context["delivery"] = FAILING


@first("WhenHappens", "complete")
@first("WhenHappens", "refuse")
def replies(step):
    """`the batches service completes the request to resume the batch b1`, `the implementers service refuses the
    request to build the task t1 with the `open question` reason`: `work batch advance --json` over the batch the
    reply leaves, an open question passed to it as the task's."""
    if not mine(step):
        return False
    step.context.setdefault("given", {})
    _shape(step, step.term)
    T.prepare(step)
    T.ensure_batch(step)
    trees = batch_git.trees_dir(step.repo)
    batch = next(iter(step.context["given"]["batch"]))
    n = T.batch_name(step, batch)
    for name, found in _tasks(step).items():
        if found["status"] == "running":
            tree = trees / ("%s-%s" % (n, T.task_id(step, name)))
            T.git(step, "worktree", "add", "-q", str(tree), "%s-%s" % (n, B.ident(found["item"])))
    asked = []
    if step.term == "refuse" and step.text.endswith(" with the `open question` reason"):
        asked = ["--question", T.task_id(step, step.names[0]), QUESTION]
    for _ in world(step).get("refused finishes", [])[1:]:   # the task's earlier refusals in a row (r289, r290)
        earlier = T.run_batch(step, "advance", n, "--json")
        world(step).setdefault("earlier", []).append(json.loads(earlier.stdout)["content"])
    done = T.run_batch(step, "advance", n, "--json", *asked)
    assert done.returncode == 0, (step.text, done.stdout, done.stderr)
    world(step)["step"] = json.loads(done.stdout)["content"]


def _step(step):
    found = world(step).get("step")
    assert found is not None, step.text
    return found


def _taken(step):
    return _step(step)["steps taken"]


def _batch(step):
    return T.batch_name(step, next(iter(step.context["given"]["batch"])))


def _dispatches(instruction, call):
    """Whether batch.js's loop dispatches the step `instruction` to its function `call`."""
    return ("step.instruction === '%s'" % instruction) in next(
        line for line in WORKFLOW.read_text(encoding="utf-8").splitlines() if "await %s(step)" % call in line)


@first("ThenDoes", "finish")
def finishes(step):
    """`the driver finishes the task t1`: the advance took `work batch done` of the task."""
    if not mine(step):
        return False
    done = "finish task: shop work batch done %s %s" % (_batch(step), T.task_id(step, step.names[-1]))
    assert done in _taken(step), (step.text, _step(step))


@first("ThenDoes", "submit")
def submits(step):
    """`the driver submits the batch b1`: the advance took `work batch review` of the batch, after the finish; after a
    resume whose every task is done (r294), with no task built or finished before it."""
    if not mine(step):
        return False
    taken = _taken(step)
    submit = "submit batch: shop work batch review %s" % _batch(step)
    found = [k for k, t in enumerate(taken) if t.startswith(submit)]
    finished = [k for k, t in enumerate(taken) if t.startswith("finish task: ")]
    if world(step).get("request") == "resume":
        assert found and not finished and taken[0].startswith(submit), (step.text, taken)
        return
    assert found and finished and finished[-1] < found[0], (step.text, taken)


@first("ThenDoes", "repair")
def repairs(step):
    """`the driver repairs the task t1`: the advance returned `finish task` of the task with the refusal of its
    finish, which batch.js dispatches to the task's implementer as a repair."""
    if not mine(step):
        return False
    found = _step(step)
    assert found["instruction"] == "finish task" and found["refused"], (step.text, found)
    assert found["task"]["task"] == T.task_id(step, step.names[-1]), (step.text, found)
    assert _dispatches("finish task", "repair"), (step.text, "batch.js does not repair a refused finish")


@first("ThenDoes", "park")
def parks(step):
    """`the driver parks the item i1`: the advance took `work batch park` of the item with the implementer's
    question, the item `needs-input`; batch.js passes an implementer's question to the advance."""
    if not mine(step):
        return False
    b = B.ident(step.names[-1])
    park = "park item: shop work batch park %s %s" % (_batch(step), b)
    assert any(t.startswith(park) for t in _taken(step)), (step.text, _step(step))
    assert B.status_of(step, b) == "needs-input", (step.text, _step(step))
    item = (step.repo / B.item_rel(step.context, step.names[-1])).read_text()
    assert QUESTION in item, (step.text, item)
    source = WORKFLOW.read_text(encoding="utf-8")
    assert "work batch advance ${B} --json${asking}" in source and " --question ${task} " in source, (
        step.text, "batch.js passes no implementer's question to the advance")


@first("ThenDoes", "has")
def has_brief(step):
    """`the batch b1 has the batch brief b2`: the step returns the batch's brief, where `work batch start` writes it."""
    if not mine(step):
        return False
    (k1, _), (k2, _) = parts(step)
    if (k1, k2) != ("batch", "batch brief"):
        return False
    assert _step(step)["batch brief"] == str(batch_driver.path(step.repo, _batch(step))), (step.text, _step(step))


@first("ThenDoes", "build")
def builds(step):
    """`the driver builds the task t1 with the batch brief b2`: once the advance resumed the batch, it returned `build
    task` with the task among its tasks and the batch brief, which batch.js dispatches to an implementer per task."""
    if not mine(step):
        return False
    found = _step(step)
    assert found["steps taken"][:1] == ["prepare task: shop work batch resume %s" % _batch(step)], (step.text, found)
    assert found["instruction"] == "build task" and found["batch brief"], (step.text, found)
    assert T.task_id(step, step.names[0]) in [t["task"] for t in found["tasks"]], (step.text, found)
    assert _dispatches("build task", "build"), (step.text, "batch.js does not build a task")


@first("WhenRuns", "`work batch run`")
def runs(step):
    """`the person runs the batch b1`: `work batch run <batch> --json` over the batch as `work batch start` leaves
    it, each of its tasks pending; the run's entry routed (`work batch route --from batches.run`) just before."""
    if not mine(step):
        return False
    step.context.setdefault("given", {})
    T.prepare(step)
    T.ensure_batch(step, resume=True)
    for before in T.BEFORE_RUN:
        before(step)
    world(step)["routed"] = T.run_batch(step, "route", _batch(step), "--from", "batches.run", "--json")
    done = B.run_work(step, "batch", "run", _batch(step), "--json", env=T.env(step), stdin=subprocess.DEVNULL,
                      timeout=120)
    world(step)["run"] = done


@first("ThenDoes", "resume")
def resumes(step):
    """`the driver resumes the batch b1`: the run's first request was `work batch resume` of the batch, its commit on
    the base branch, `work batch route` routes the run's entry of the building batch to its resume (r325), and
    batch.js begins its run with `work batch run`, before its loop."""
    if not mine(step):
        return False
    done = world(step).get("run")
    assert done is not None and done.returncode == 0, (step.text, done and (done.stdout, done.stderr))
    taken = json.loads(done.stdout)["content"]["steps taken"]
    batch = T.batch_name(step, step.names[-1])
    assert taken[:1] == ["prepare task: shop work batch resume %s" % batch], (step.text, taken)
    subjects = T.git(step, "log", "--format=%s", "main").splitlines()
    assert any(s.startswith("work batch resume: %s " % batch) for s in subjects), (step.text, subjects)
    routed = world(step)["routed"]
    requests = json.loads(routed.stdout)["content"]["requests"]
    assert [(r["operation"], r["batch"], r["lines"]) for r in requests] == [
        ("batches.resume", batch, ["batches#r325"])], (step.text, routed.stdout, routed.stderr)
    source = WORKFLOW.read_text(encoding="utf-8")
    assert "work batch run ${B} --json" in source, (step.text, "batch.js does not begin its run with work batch run")
    assert source.index("work batch run ${B}") < source.index("while (step.instruction !== 'stop')"), (
        step.text, "batch.js runs the batch after its loop")
