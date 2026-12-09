"""Handlers of batches' lines of the refused finishes `work batch done` keeps (r291, r292, i1340): the batches service,
not a driver, keeps a task's refused finish with its reason, so any driver reads the count, and a finish done keeps
none. The When runs `work batch done` itself, no advance: of a refusal, over a batch whose tests fail; of a
completion, after each `the task t1 has the refused finish r1` a `work batch done` refused by a loose file in the task's
worktree, the file then removed. The Thens read what batch_refusals keeps of the task."""
import sys

import batch_git
import batch_refusals
import batch_rerun

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
four, parts = F.four, F.parts
BOTH = ("backlog", "batches")
GROUPS = {"g291", "g292"}
FAILING = '[batch]\ntests = "python3 -c \\"raise SystemExit(1)\\""\n'
LOOSE = "loose.txt"
requested = sys.modules["vocab"].vocab4.requested


def mine(step):
    found = requested.scenario(step.request.node)
    return found is not None and found.feature.filename.endswith("/batches.feature") and bool(GROUPS & set(found.tags))


def world(step):
    return step.context.setdefault("done refused", {})


def first(template, term):
    """`four`, the handler put first in its key's chain."""
    def mark(fn):
        four(template, term, *BOTH)(fn)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


@first("GivenK", "refused finish")
def introduced(step):
    """`a refused finish r1`: made by the refused `work batch done` the task's `has` stands for."""
    if not mine(step):
        return False


@first("GivenDoes", "finish")
def finishing(step):
    """`the driver finishes the task t1`: the request the When's reply is on."""
    if not mine(step):
        return False


@first("GivenDoes", "has")
def has(step):
    """`the task t1 has the refused finish r1`: one refused `work batch done` of the task before the When."""
    if not mine(step):
        return False
    (k1, _), (k2, n2) = parts(step)
    if (k1, k2) != ("task", "refused finish"):
        return False
    world(step).setdefault("before", []).append(n2)


def _key(step):
    return "%s-%s" % (T.batch_name(step, next(iter(step.context["given"]["batch"]))), T.task_id(step, "t1"))


def _done(step):
    return T.run_batch(step, "done", T.batch_name(step, next(iter(step.context["given"]["batch"]))),
                       T.task_id(step, "t1"))


@first("WhenHappens", "complete")
@first("WhenHappens", "refuse")
def replies(step):
    """`the batches service refuses (completes) the request to finish the task t1`: `work batch done` of the task, run
    by no driver; refused over tests that fail, completed over tests that pass after the task's refusals before."""
    if not mine(step):
        return False
    step.context.setdefault("given", {})
    step.context["given"].setdefault("task", {}).setdefault("t1", {})["status"] = "running"
    if step.term == "refuse":
        step.context["delivery"] = FAILING
    T.prepare(step)
    T.ensure_batch(step)
    found = step.context["given"]["task"]["t1"]
    tree = batch_git.trees_dir(step.repo) / _key(step)
    T.git(step, "worktree", "add", "-q", str(tree), "%s-%s" % (_key(step).rsplit("-", 1)[0], B.ident(found["item"])))
    loose = tree / W.prefix(step.repo) / LOOSE
    for _ in world(step).get("before", []):
        loose.write_text("loose\n")
        earlier = _done(step)
        assert earlier.returncode != 0, (step.text, earlier.stdout, earlier.stderr)
        loose.unlink()
    world(step)["kept before"] = batch_refusals.kept(step.repo, _key(step))
    done = _done(step)
    assert (done.returncode == 0) == (step.term == "complete"), (step.text, done.stdout, done.stderr)
    world(step)["done"] = done


def _kept(step):
    found = batch_refusals.kept(step.repo, _key(step))
    assert found["count"] >= 1, (step.text, found, world(step)["done"].stdout, world(step)["done"].stderr)
    return found


for _verb in requested.KEEPS:
    @first("ThenDoes", _verb)
    def keeps(step):
        """`the batches service keeps the refused finish r2`: a refused finish of the task kept, one."""
        if not mine(step):
            return False
        assert _kept(step)["count"] == 1, (step.text, _kept(step))

    @first("ThenDoesNot", _verb)
    def keeps_not(step):
        """`the batches service does not keep the refused finish r3`: the task's refused finishes before the
        completion were kept, one for each, and none is kept after it."""
        if not mine(step):
            return False
        before = world(step)["kept before"]
        assert before["count"] == len(world(step).get("before", [])) >= 1, (step.text, before)
        assert batch_refusals.kept(step.repo, _key(step))["count"] == 0, (step.text, batch_refusals.kept(
            step.repo, _key(step)))


@first("ThenDoes", "has")
def has_then(step):
    """`the task t1 has the refused finish r2`: kept under the task's key; `the refused finish r2 has the reason r3`:
    the reason of the refusal `work batch done` printed (batch_refusals' `reason`), with the tests it failed."""
    if not mine(step):
        return False
    (k1, _), (k2, _) = parts(step)
    found = _kept(step)
    if (k1, k2) == ("task", "refused finish"):
        assert T.task_id(step, step.names[0]) == _key(step).rsplit("-", 1)[1], (step.text, _key(step))
        return None
    if (k1, k2) == ("refused finish", "reason"):
        done = world(step)["done"]
        said = done.stderr[done.stderr.index("work batch done:"):] if "work batch done:" in done.stderr else done.stdout
        why = batch_refusals.reason(said, batch_rerun.kept(step.repo, _key(step)))
        assert found["reason"] and found["reason"] == why, (step.text, found, why)
        return None
    return False
