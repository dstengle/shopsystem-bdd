"""Handlers of batches' lines of a task whose finish is refused for its change, repaired (r320-r324, r353, i1366,
decision 0193), first in their keys' chains: each `the task t1 has the refused finish r2` one refusal in a row of the
task's finish, the last of them the When's, kept with the When's reason as `work batch done` keeps it (batch_refusals).
The When runs `work batch route <batch> --from batches.finish --outcome refused --reply <file> --task <task> --json`
over batches_world's batch, the reply a refused envelope with the When's reason; the Then reads the next request: a
repair of the task, made by the routing decision of the scenario's own line."""
import json
import sys
from pathlib import Path

import batch_refusals

W, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_batches_world", "shop_world_four"))
LINES = {"g320": "batches#r320", "g321": "batches#r321", "g322": "batches#r322", "g323": "batches#r323",
         "g324": "batches#r324", "g353": "batches#r353"}


def _scenario(step):
    return sys.modules["vocab"].vocab4.requested.scenario(step.request.node)


def mine(step):
    found = _scenario(step)
    return found is not None and Path(found.feature.filename).stem == "batches" and bool(set(LINES) & set(found.tags))


def world(step):
    return step.context.setdefault("route repair", {"refused": []})


def first(template, term):
    """`four`, the handler put first in its key's chain."""
    def mark(fn):
        F.four(template, term, "batches")(fn)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


@first("GivenK", "refused finish")
def introduced(step):
    """`a refused finish r2`: made by the When's refusal, which the task's `has` counts."""
    if not mine(step):
        return False


@first("GivenDoes", "has")
def has(step):
    """`the task t1 has the refused finish r2`: one more refusal in a row of the task's finish."""
    if not mine(step):
        return False
    (k1, _), (k2, n2) = F.parts(step)
    if (k1, k2) != ("task", "refused finish"):
        return False
    world(step)["refused"].append(n2)


@first("GivenDoes", "finish")
def finishing(step):
    """`the driver finishes the task t1`: the request the When's refusal is on, the node batches.finish."""
    if not mine(step):
        return False


@first("WhenHappens", "refuse")
def refuses(step):
    """`the batches service refuses the request to finish the task t1 with the `chore breaking` reason`: the task's
    refusals in a row kept with the reason, then `work batch route` of the refused finish, its reply naming the reason
    and a file."""
    if not mine(step):
        return False
    reason = step.nps[-1].strip("`") if step.nps else step.text.split("`")[1]
    step.context.setdefault("given", {})
    T.prepare(step)
    T.ensure_batch(step)
    batch = T.batch_name(step, next(iter(step.context["given"]["batch"])))
    task = T.task_id(step, step.names[0])
    for _ in world(step)["refused"] or [None]:
        batch_refusals.count(step.repo, "%s-%s" % (batch, task), reason)
    envelope = T.outside(step) / "finish-refused.json"
    envelope.write_text(json.dumps({"outcome": "refused", "errors": [{"reason": reason, "names": ["file:src/a.py"]}]}))
    done = T.run_batch(step, "route", batch, "--from", "batches.finish", "--outcome", "refused", "--reply",
                       str(envelope), "--task", task, "--json")
    world(step).update(response=json.loads(done.stdout), batch=batch, task=task)


@first("ThenDoes", "repair")
def repairs(step):
    """`the driver repairs the task t1`: the route returned one repair of the task, with the file the refusal names and
    its branch, made by the scenario's own line, and no other request."""
    if not mine(step):
        return False
    w = world(step)
    found = w["response"]
    assert found["outcome"] == "returned", (step.text, found)
    line = next(LINES[t] for t in _scenario(step).tags if t in LINES)
    requests = found["content"]["requests"]
    assert [(r["operation"], r["task"], r["lines"]) for r in requests] == [
        ("implementers.repair", T.task_id(step, step.names[-1]), [line])], (step.text, found)
    assert requests[0]["file"] == ["src/a.py"] and requests[0]["branch"], (step.text, found)
