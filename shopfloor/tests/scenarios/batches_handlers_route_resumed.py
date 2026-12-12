"""Handlers of batches.run's resumed building batch (r370, r396-r398, i1420, i1484, decision 0193), first in their
keys' chains: a running task whose item holds a requirement or a chore finished where its branch holds a kept change
citing the item (r397), built with the batch brief where it holds none (r398) or an amendment alone (r396), as the poll
does (r144, r150); one whose item holds only model lines or terms finished with no build asked, as `work batch advance`
does (r368). The Given keeps the request the reply is on; the When runs `work batch route <batch> --from batches.resume
--outcome done --json` over batches_world's batch as the resume leaves it: its items `in-batch`, its tasks `running`,
each branch holding the kept changes the Givens say. The Thens read the route's requests: the build of the task holding
the batch brief, and no finish of it; or the finish of the task, and no build of it."""
import json
import sys
from pathlib import Path

import batch_driver

B, T, F = (sys.modules[n] for n in ("shop_backlog_world", "shop_batches_world", "shop_world_four"))
GROUPS = {"g370", "g396", "g397", "g398"}


def _scenario(step):
    return sys.modules["vocab"].vocab4.requested.scenario(step.request.node)


def mine(step):
    found = _scenario(step)
    return found is not None and Path(found.feature.filename).stem == "batches" and bool(GROUPS & set(found.tags))


def world(step):
    return step.context.setdefault("resumed", {})


def first(template, term):
    """`four`, the handler put first in its key's chain."""
    def mark(fn):
        F.four(template, term, "backlog", "batches")(fn)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


def _line(step):
    return "batches#r%s" % next(t for t in _scenario(step).tags if t in GROUPS)[1:]


@first("GivenDoes", "resume")
def given_resume(step):
    """`the batches service resumes the batch b1`: the request the When's reply is on."""
    if not mine(step):
        return False
    world(step)["request"] = step.names[-1]
    return None


@first("WhenHappens", "complete")
def completes(step):
    """`the batches service completes the request to resume the batch b1`: `work batch route` of the resume, done, over
    the batch as it leaves it: every item it holds `in-batch`, every task `running`."""
    if not mine(step):
        return False
    given = step.context.setdefault("given", {})
    items, tasks = given.setdefault("item", {}), given.setdefault("task", {})
    for name in list(step.context.get("items", {})):
        B.write_item(step, name, status="in-batch")
        items.setdefault(name, {})
    for name in T.named(step, "task"):
        tasks.setdefault(name, {})["status"] = "running"
    T.prepare(step)
    T.ensure_batch(step)
    name = T.batch_name(step, next(iter(given["batch"])))
    done = T.run_batch(step, "route", name, "--from", "batches.resume", "--outcome", "done", "--json")
    assert done.returncode == 0, (step.text, done.stdout, done.stderr)
    world(step)["response"] = json.loads(done.stdout)
    return None


def _requests(step, operation):
    found = world(step).get("response")
    assert found is not None and found["outcome"] == "returned", (step.text, found)
    return [r for r in found["content"]["requests"] if r["operation"] == operation]


def _batch(step):
    return T.batch_name(step, next(iter(step.context["given"]["batch"])))


@first("ThenDoes", "has")
def has_brief(step):
    """`the batch b1 has the batch brief b2`: every build the route requests holds the batch's brief, where `work batch
    start` writes it."""
    if not mine(step):
        return False
    builds = _requests(step, "implementers.build")
    brief = str(batch_driver.path(step.repo, _batch(step)))
    assert builds and all(r["batch brief"] == brief for r in builds), (step.text, builds)
    return None


@first("ThenDoes", "build")
def builds(step):
    """`the driver builds the task t1 with the batch brief b2`: the route requests the task's build, of its scenario's
    line (r396, r398), holding the batch brief, and no finish of it."""
    if not mine(step):
        return False
    task = T.task_id(step, step.names[0])
    mine_ = [r for r in _requests(step, "implementers.build") if r["task"] == task]
    assert len(mine_) == 1 and mine_[0]["lines"] == [_line(step)] and mine_[0]["batch brief"], (step.text, mine_)
    assert not [r for r in _requests(step, "batches.finish") if r["task"] == task], (step.text, world(step))
    return None


@first("ThenDoes", "finish")
def finishes(step):
    """`the driver finishes the task t1 with the batch b1`: the route requests the task's finish, of its scenario's
    line (r370, r397), and asks no build of it."""
    if not mine(step):
        return False
    task = T.task_id(step, step.names[0])
    finished = [r for r in _requests(step, "batches.finish") if r["task"] == task]
    assert len(finished) == 1 and finished[0]["lines"] == [_line(step)], (step.text, world(step)["response"])
    assert finished[0]["batch"] == T.batch_name(step, step.names[-1]), (step.text, finished)
    assert not [r for r in _requests(step, "implementers.build") if r["task"] == task], (step.text, world(step))
    return None
