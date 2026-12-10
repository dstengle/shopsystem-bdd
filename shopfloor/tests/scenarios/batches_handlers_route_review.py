"""Handlers of batches' submit lines of a kept change citing no item routed (r339, r342, r351, r359, r360, i1381, i1361,
i1397, i1403, decision 0193), first in their keys' chains: over batches_handlers_driven_review's Givens (the task's kept change citing no item
on its branch, the submit the When's reply is on) and batches_handlers_submit_refused's (the batch's refused submits in
a row), the When leaves the batch as the reply does, `work batch review` refused once for each refused submit (the
last the When's own, kept by the review), and runs `work batch route <batch> --from batches.submit --outcome refused
--reply <file> --json`, the reply the refused submit's own envelope; the Thens read the route's next requests: `the
task t1 has the workspace w1` and `the workspace w1 has the branch b2` bind the branch of the task, `the driver repairs
the task t1 with the kept change k1 and the branch b2` is a repair of the task alone holding the kept change's short
sha and that branch, by the scenario's own line (r342, or r359, r360 of a kept change batches_handlers_route_merged merges in), and `the driver parks the item i1` and `names the reason r2` the park of the task's item with the
reason of the refused submits kept."""
import json
import re
import sys
from pathlib import Path

import batch_git
import batch_refusals

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
GROUPS = {"g339", "g342", "g351", "g359", "g360"}
REPAIR, PARK = {"g342": "batches#r342", "g359": "batches#r359", "g360": "batches#r360"}, {"g339": "batches#r339", "g351": "batches#r351"}


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and Path(found.feature.filename).stem == "batches" and bool(GROUPS & set(found.tags))


def line(step, lines):
    """The scenario's own line of `lines` (r342, r359 or r360 a repair, r339 or r351 a park)."""
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return next(lines[g] for g in found.tags if g in lines)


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
    merged = step.context.get("route merged", {}).get("nobody's", set())     # held through a merge (r351, r359, r360)
    for name, found in step.context["given"].get("commit", {}).items():
        if found.get("uncited") and name not in merged:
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
    before = step.context.get("submit refused", {}).get("before", [])
    for _ in before[1:]:     # the batch's earlier refused submits in a row (r342, r339)
        earlier = T.run_batch(step, "review", batch, "--json")
        assert earlier.returncode != 0, (earlier.stdout, earlier.stderr)
    done = T.run_batch(step, "review", batch, "--json")
    assert done.returncode != 0, (done.stdout, done.stderr)
    envelope = T.outside(step) / "submit-refused.json"
    envelope.write_text(done.stdout, encoding="utf-8")
    routed = T.run_batch(step, "route", batch, "--from", "batches.submit", "--outcome", "refused", "--reply",
                         str(envelope), "--json")
    kept = batch_refusals.kept(step.repo, batch_refusals.submit_key(batch))
    assert kept["count"] == max(len(before), 1), (step.text, kept)
    world(step).update(refusal=json.loads(done.stdout), response=json.loads(routed.stdout), kept=kept)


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
    if (k1, k2) == ("task", "worktree"):        # `the task t1 has the workspace w1`: the task's branch in the plan
        assert T.task_row(step, workspace)[1], (step.text, workspace)
        return None
    assert (k1, k2) in (("worktree", "branch"), ("worktree", "git branch")), (step.text, F.parts(step))
    found = T.task_row(step, _task_of(step, workspace))[1]
    assert found, (step.text, workspace)
    world(step)["branches"][branch] = found


@first("ThenDoes", "repair")
def repairs(step):
    """`the driver repairs the task t2 with the kept change k1 and the branch b2`: the route returned a repair of the
    task, made by r342's routing decision, holding the kept change's short sha, the one the refusal names, and the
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
    assert held and all(r["lines"] == [line(step, REPAIR)] and r["branch"] == branch and sha.startswith(r["kept change"])
                        and r["kept change"] for r in held), (step.text, found)
    others = [r for r in found["content"]["requests"] if r not in held]
    assert not others, (step.text, found)      # only the task whose own kept change it is (r342)


def _parks(step):
    """The route's requests to park, each of r339 alone, and no repair."""
    found = world(step)["response"]
    assert found["outcome"] == "returned", (step.text, found)
    requests = found["content"]["requests"]
    held = [r for r in requests if r["operation"] == "batches.park"]
    assert held and held == requests and all(r["lines"] == [line(step, PARK)] for r in held), (step.text, found)
    return held


@first("ThenDoes", "park")
def parks(step):
    """`the driver parks the item i1`: the batch's submit refused a third time in a row for one reason, the route
    requested the park of the item of the task whose own kept change cites no item (r339)."""
    if not mine(step):
        return False
    assert [r["item"] for r in _parks(step)] == [B.ident(step.names[-1])], (step.text, _parks(step))


@first("ThenDoes", "name")
def names(step):
    """`the driver names the reason r2`: the park's question names the reason of the latest refused submit, the one
    `work batch review` kept with the count of three."""
    if not mine(step):
        return False
    kept = world(step)["kept"]
    assert kept["count"] == 3 and kept["reason"], (step.text, kept)
    assert all(kept["reason"] in r["question"] for r in _parks(step)), (step.text, _parks(step), kept)
