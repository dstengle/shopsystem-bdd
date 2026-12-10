"""Handlers of batches' submit lines routed (r334, i1381, decision 0193), first in their keys' chains: over
batches_handlers_driven_review's Givens (the kept change citing no item on the workspace's branch, the submit the
When's reply is on), the When leaves the batch as the reply does, `work batch review` refused, and runs `work batch
route <batch> --from batches.submit --outcome refused --reply <file> --json`, the reply the refused submit's own
envelope; the Thens read the route's next requests: `the workspace w2 has the branch b2` binds the branch of the
workspace's task, and `the driver repairs the task t2 with the kept change k1 and the branch b2` is a repair of the
task holding the kept change's short sha and that branch."""
import json
import re
import sys
from pathlib import Path

import batch_git

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
GROUPS = {"g334"}


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and Path(found.feature.filename).stem == "batches" and bool(GROUPS & set(found.tags))


def world(step):
    return step.context.setdefault("route review", {"branches": {}})


def first(template, term):
    """`four`, the handler put first in its key's chain."""
    def mark(fn):
        F.four(template, term, "backlog", "batches")(fn)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


def _shape(step):
    """The batch made, each item the scenario names in it, its kept change citing no item on the own item's branch."""
    step.context.setdefault("given", {})
    items = step.context["given"].setdefault("item", {})
    for name in list(step.context.get("items", {})):
        B.write_item(step, name, status="in-batch")
        items.setdefault(name, {})
    for found in step.context["given"].get("commit", {}).values():
        if found.get("uncited"):
            found.setdefault("item", next(iter(items), T.OWN_IN))
    T.prepare(step)
    T.ensure_batch(step)
    batch_git.trees_dir(step.repo)


@first("WhenHappens", "refuse")
def submit_refused(step):
    """`the batches service refuses the request to submit the batch b1 with the `kept change citing no item` reason`:
    `work batch review` refused, its envelope the reply `work batch route` of the refused submit reads."""
    if not mine(step):
        return False
    _shape(step)
    batch = T.batch_name(step, next(iter(step.context["given"]["batch"])))
    done = T.run_batch(step, "review", batch, "--json")
    assert done.returncode != 0, (done.stdout, done.stderr)
    envelope = T.outside(step) / "submit-refused.json"
    envelope.write_text(done.stdout, encoding="utf-8")
    routed = T.run_batch(step, "route", batch, "--from", "batches.submit", "--outcome", "refused", "--reply",
                         str(envelope), "--json")
    world(step).update(refusal=json.loads(done.stdout), response=json.loads(routed.stdout))


def _task_of(step, workspace):
    """The scenario's task that has the workspace `workspace` (`the task t2 has the workspace w2`)."""
    texts = " ".join(W.scenario_texts(step))
    return next(m.group(1) for m in re.finditer(r"the task (\w+) has the workspace (\w+)", texts)
                if m.group(2) == workspace)


@first("ThenDoes", "has")
def has_branch(step):
    """`the workspace w2 has the branch b2`: b2 bound to the branch of the workspace's task in the batch's plan."""
    if not mine(step):
        return False
    (k1, workspace), (k2, branch) = F.parts(step)
    assert (k1, k2) in (("worktree", "branch"), ("worktree", "git branch")), (step.text, F.parts(step))
    found = T.task_row(step, _task_of(step, workspace))[1]
    assert found, (step.text, workspace)
    world(step)["branches"][branch] = found


@first("ThenDoes", "repair")
def repairs(step):
    """`the driver repairs the task t2 with the kept change k1 and the branch b2`: the route returned a repair of the
    task, made by r334's routing decision, holding the kept change's short sha, the one the refusal names, and the
    branch b2 is bound to."""
    if not mine(step):
        return False
    w = world(step)
    found = w["response"]
    assert found["outcome"] == "returned", (step.text, found)
    task, change, branch = step.names        # the task, its kept change and its branch
    sha, branch = step.context["commits"][change], w["branches"][branch]
    named = [n.split(":", 1)[1] for e in w["refusal"]["errors"] for n in e["names"] if n.startswith("kept change:")]
    assert named and sha.startswith(named[0]), (step.text, w["refusal"])
    task = T.task_id(step, task)
    held = [r for r in found["content"]["requests"] if r["operation"] == "implementers.repair" and r["task"] == task]
    assert held and all(r["lines"] == ["batches#r334"] and r["branch"] == branch and sha.startswith(r["kept change"])
                        and r["kept change"] for r in held), (step.text, found)
