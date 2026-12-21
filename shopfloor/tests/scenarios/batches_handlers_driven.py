"""Handlers of batches' transition lines of the build flow (r261, r264, r290, i1243) and of a building batch
run's entry (r325, i1368; its graph's agents batches_handlers_stand_in's, i1639): a reply of a node (the batches
service's finish, an implementer's build or repair) and the driver's next request, which `work batch route` gives
(decision 0193, i1630): the When routes the reply over batches_world's batch in the state it leaves (`work batch route
<batch> --from <node> --outcome <outcome> --task <task> --json`), and the Thens read the requests the route returned.
A build or repair completed: the task running, its workspace holding a kept change that cites its item. A finish
refused: the batch's tests fail, and `work batch done` is refused once for each refused finish in a row, the last of
them the When's, whose envelope is the reply. A build or repair refused with an open question: batches_handlers_open_question."""
import json
import subprocess
import sys
from pathlib import Path

import batch_driving
import batch_git
import batch_plan
import batch_queries

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
four = F.four
BOTH = ("backlog", "batches")
GROUPS = {"r261", "r264", "r290", "r325"}
FAILING = '[batch]\ntests = "python3 -c \\"raise SystemExit(1)\\""\n'
NODES = {"build": "implementers.build", "repair": "implementers.repair", "finish": "batches.finish"}


def stand_in():
    """batches_handlers_stand_in, the stand-in `claude` of the run's graph."""
    return next(m for m in list(sys.modules.values())
                if getattr(m, "__file__", None) and m.__file__.endswith("/batches_handlers_stand_in.py"))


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
    request to finish the task t1`: `work batch route` of the reply over the batch it leaves; of a refused finish,
    `work batch done` refused once for each refused finish in a row, the last envelope the reply."""
    if not mine(step):
        return False
    step.context.setdefault("given", {})
    _shape(step, step.term)
    T.prepare(step)
    T.ensure_batch(step)
    trees = batch_git.trees_dir(step.repo)
    n = _batch(step)
    task = T.task_id(step, step.names[-1])
    for name, found in _tasks(step).items():
        if found["status"] == "running":
            tree = trees / ("%s-%s" % (n, T.task_id(step, name)))
            T.git(step, "worktree", "add", "-q", str(tree), "%s-%s" % (n, B.ident(found["item"])))
    request, args = world(step).get("request"), ()
    if step.term == "refuse":
        envelope = T.outside(step) / "finish-refused.json"
        for _ in world(step).get("refused finishes") or [None]:     # the task's refusals in a row (r290)
            done = T.run_batch(step, "done", n, task, "--json")
        assert json.loads(done.stdout)["outcome"] == "refused", (step.text, done.stdout, done.stderr)
        envelope.write_text(done.stdout)
        world(step)["refusal"] = json.loads(done.stdout)
        args = ("--reply", str(envelope))
    routed = T.run_batch(step, "route", n, "--from", NODES[request], "--outcome",
                         "refused" if step.term == "refuse" else "done", "--task", task, *args, "--json")
    assert routed.returncode == 0, (step.text, routed.stdout, routed.stderr)
    world(step)["response"] = json.loads(routed.stdout)


def requests(step, operation):
    """The requests of the operation `operation` the When's route returned."""
    found = world(step).get("response")
    assert found is not None and found["outcome"] == "returned", (step.text, found)
    return [r for r in found["content"]["requests"] if r["operation"] == operation]


def _batch(step):
    return T.batch_name(step, next(iter(step.context["given"]["batch"])))


@first("ThenDoes", "finish")
def finishes(step):
    """`the driver finishes the task t1`: the route requests the task's finish, by the scenario's own line."""
    if not mine(step):
        return False
    task = T.task_id(step, step.names[-1])
    line = "batches#r%s" % next(t for t in sorted(GROUPS) if t in sys.modules["vocab"].vocab4.requested.scenario(
        step.request.node).tags)[1:]
    found = [(r["batch"], r["task"], r["lines"]) for r in requests(step, "batches.finish")]
    assert found == [(_batch(step), task, [line])], (step.text, world(step)["response"])


@first("WhenRuns", "`work batch run`")
def runs(step):
    """`the person runs the batch b1`: `work batch run <batch> --json` over the batch as `work batch start` leaves
    it, each of its tasks pending, the agents of its graph batches_handlers_stand_in's; the run's entry routed (`work
    batch route --from batches.run`) just before."""
    if not mine(step):
        return False
    step.context.setdefault("given", {})
    T.prepare(step)
    T.ensure_batch(step, resume=True)
    for before in T.BEFORE_RUN:
        before(step)
    world(step)["routed"] = T.run_batch(step, "route", _batch(step), "--from", "batches.run", "--json")
    T.run_batch(step, "end", batch_driving.holder(step.repo, _batch(step))["name"])     # the entry's hold (r414)
    env = dict(T.env(step), **stand_in().env(step, T.outside(step), _batch(step)))
    done = B.run_work(step, "batch", "run", _batch(step), "--json", env=env, stdin=subprocess.DEVNULL, timeout=300)
    world(step)["run"] = done


@first("ThenDoes", "resume")
def resumes(step):
    """`the driver resumes the batch b1`: the run's graph resumed the batch, `work batch resume`'s commit on the base
    branch, which sets every task of it running, and `work batch route` routes the run's entry of the building batch
    to its resume (r325)."""
    if not mine(step):
        return False
    done = world(step).get("run")
    assert done is not None and done.returncode == 0 and stand_in().asked(T.outside(step)), (
        step.text, done and (done.stdout, done.stderr))
    batch = T.batch_name(step, step.names[-1])
    tasks = batch_queries.tasks(step.repo, batch_plan.find(step.repo, batch))
    subjects = T.git(step, "log", "--format=%s", "main").splitlines()
    resumed = [s for s in subjects if s.startswith("work batch resume: %s " % batch)]
    assert tasks and len(resumed) == 1 and all("%s running" % t.task in resumed[0] for t in tasks), (
        step.text, tasks, subjects)
    routed = world(step)["routed"]
    found = json.loads(routed.stdout)["content"]["requests"]
    assert [(r["operation"], r["batch"], r["lines"]) for r in found] == [
        ("batches.resume", batch, ["batches#r325"])], (step.text, routed.stdout, routed.stderr)
