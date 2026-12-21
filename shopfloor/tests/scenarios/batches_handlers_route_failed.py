"""Handlers of batches' lines of an implementer's request failed, the run refused naming the task or the review finding
(r356-r358, i1404, decision 0193), first in their keys' chains. The When runs `work batch route <batch> --from
implementers.<build|repair|correct> --outcome failed --reply <file> --task <task> | --finding <finding> --json` over
batches_world's batch, the reply the agent's own (`{outcome, reason}`) failing with its reason; a correction's finding
is the first `fix now` finding of a review recorded on the batch (batches_handlers_open_finding's `reviewed`). The Thens
read the route's end: the run refused by the scenario's own line, with the agent's reason, naming the task or the
finding, and no next request."""
import json
import sys
from pathlib import Path

import batch_plan

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
LINES = {"r356": "batches#r356", "r357": "batches#r357", "r358": "batches#r358"}
NODES = {"build": "implementers.build", "repair": "implementers.repair", "correct": "implementers.correct"}
REASON = "the agent's own reason it failed the request"


def _scenario(step):
    return sys.modules["vocab"].vocab4.requested.scenario(step.request.node)


def mine(step):
    found = _scenario(step)
    return found is not None and Path(found.feature.filename).stem == "batches" and bool(set(LINES) & set(found.tags))


def world(step):
    return step.context.setdefault("route failed", {})


def _module(stem):
    """A handler module of the glob, by its file's stem."""
    return next(m for m in list(sys.modules.values())
                if getattr(m, "__file__", None) and m.__file__.endswith("/%s.py" % stem))


def first(template, term):
    """`four`, the handler put first in its key's chain."""
    def mark(fn):
        F.four(template, term, "backlog", "batches")(fn)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


@first("GivenDoes", "build")
@first("GivenDoes", "repair")
@first("GivenDoes", "correct")
def requesting(step):
    """`the driver builds (repairs) the task t1`, `the driver corrects the review finding r2`: the request the When's
    failure is on, its graph node the implementer's operation."""
    if not mine(step):
        return False
    world(step)["node"] = NODES[step.term]


@first("GivenK", "review finding")
@first("GivenK", "proposed change")
def introduced(step):
    """`a review finding r2`: made by the review the When records; `a proposed change p1`: the batch's own."""
    if not mine(step):
        return False


@first("GivenDoes", "run")
def runs(step):
    """`the person runs the batch b1`: the run the failed node run is of."""
    if not mine(step):
        return False


@first("GivenDoes", "has")
def has(step):
    """`the batch b1 has the task t1`: the batch's task; `... the proposed change p1`: the batch's, reviewed."""
    if not mine(step):
        return False
    (k1, _), (k2, _) = F.parts(step)
    if k1 != "batch" or k2 not in ("task", "proposed change", "pull request"):
        return False


@first("GivenDoes", "on")
def on(step):
    """`the review finding r2 is on the proposed change p1`: the review the When records is of the batch's change."""
    if not mine(step):
        return False


@first("WhenHappens", "fail")
def fails(step):
    """`the implementers service fails the request to build the task t1`: `work batch route` of the failed request,
    the agent's reply failing with its own reason."""
    if not mine(step):
        return False
    step.context.setdefault("given", {})
    T.prepare(step)
    T.ensure_batch(step)
    batch = T.batch_name(step, next(iter(step.context["given"]["batch"])))
    reply = T.outside(step) / "implementer-reply.json"
    reply.write_text(json.dumps({"outcome": "failed", "reason": REASON}))
    node = world(step)["node"]
    if node == "implementers.correct":
        item = batch_item(step, batch)
        _module("batches_handlers_open_finding").reviewed(step, batch, item)
        about, named = ["--finding", "f1"], "review finding:f1"
    else:
        task = T.task_id(step, step.names[0])
        about, named = ["--task", task], "task:%s" % task
    done = T.run_batch(step, "route", batch, "--from", node, "--outcome", "failed", "--reply", str(reply), *about,
                       "--json")
    world(step).update(response=json.loads(done.stdout), named=named)


def batch_item(step, batch):
    """The item of the batch's first task, the one the reviewer's finding cites."""
    return batch_plan.find(step.repo, batch).tasks[0].item


def _ends(step):
    found = world(step).get("response")
    assert found is not None and found["outcome"] == "returned", (step.text, found)
    return found["content"]


@first("ThenDoes", "refuse")
def refuses_run(step):
    """`the batches service refuses the request to run the batch b1`: the route made no next request and ended the run
    refused with the agent's own reason, by the scenario's own exit line."""
    if not mine(step):
        return False
    content = _ends(step)
    assert content["requests"] == [], (step.text, content)
    assert content["ends"] and content["ends"]["outcome"] == "refused", (step.text, content)
    assert content["ends"]["reason"] == REASON, (step.text, content)
    line = next(LINES[t] for t in _scenario(step).tags if t in LINES)
    lines = json.loads(T.run_batch(step, "route", "--lines", "--json").stdout)["content"]
    exits = [d["line"] for d in lines if d["node"] == world(step)["node"] and d["outcome"] == "failed" and d["exit"]]
    assert exits == [line], (step.text, exits)


@first("ThenDoes", "name")
def names(step):
    """`the batches service names the task t1` (the review finding r2): the run's end names the task the build or
    repair was of, or the finding the correction was of."""
    if not mine(step):
        return False
    kind, _ = F.parts(step)[-1]
    named = world(step)["named"]
    assert named.startswith(kind + ":"), (step.text, named)
    assert named in (_ends(step)["ends"].get("names") or []), (step.text, _ends(step))
