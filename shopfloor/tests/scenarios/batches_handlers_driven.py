"""Handlers of batches' transition lines of the build flow (r261, r264, r290, i1243) and of a building batch
run's entry (r325, i1368): a reply of a node (the batches service's finish, an implementer's build or
repair) and the driver's next request. The driver is the batch workflow, plugin/workflows/batch.js, over `work batch
advance --json`: the When runs the advance over batches_world's batch in the state the reply leaves, and the Thens
read the requests it took (`steps taken`) and the step it returned, and how the workflow dispatches that step. A
build or repair completed: the task running, its workspace holding a kept change that cites its item. A finish
refused: the batch's tests fail. A build or repair refused with an open question: batches_handlers_route_park."""
import json
import subprocess
import sys
from pathlib import Path

import batch_driving
import batch_git
from plumbing import plugin_home

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
four = F.four
BOTH = ("backlog", "batches")
GROUPS = {"g261", "g264", "g290", "g325"}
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
def given_request(step):
    """`the driver builds (repairs, finishes) the task t1`: the request the When's reply is on."""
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
    for found in tasks.values():
        found["status"] = "running"
    if reply == "refuse" and request == "finish":
        step.context["delivery"] = FAILING


@first("WhenHappens", "complete")
@first("WhenHappens", "refuse")
def replies(step):
    """`the implementers service completes the request to build the task t1`, `the batches service refuses the
    request to finish the task t1`: `work batch advance --json` over the batch the reply leaves."""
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
    for _ in world(step).get("refused finishes", [])[1:]:   # the task's earlier refusals in a row (r290)
        earlier = T.run_batch(step, "advance", n, "--json")
        world(step).setdefault("earlier", []).append(json.loads(earlier.stdout)["content"])
    done = T.run_batch(step, "advance", n, "--json")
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


@first("ThenDoes", "finish")
def finishes(step):
    """`the driver finishes the task t1`: the advance took `work batch done` of the task."""
    if not mine(step):
        return False
    done = "finish task: shop work batch done %s %s" % (_batch(step), T.task_id(step, step.names[-1]))
    assert done in _taken(step), (step.text, _step(step))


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
    T.run_batch(step, "end", batch_driving.holder(step.repo, _batch(step))["name"])     # the entry's hold (r414)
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
