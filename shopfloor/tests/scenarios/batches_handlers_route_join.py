"""Handlers of batches.run's join lines (r400, r401, r411, i1370, i1483, i1486, i1490, decision 0193), first in their keys'
chains: a batch submitted once every task of an item still in it is done, when a task is finished, an item parked or
the batch resumed, with no open `fix now` finding of such an item. The Givens keep the request the reply is on; the When runs `work
batch route <batch> --from <node> --outcome done [--task t | --item i] --json` over batches_world's batch as the reply leaves it: each item the batch holds
`in-batch` with its tasks `done`, but the parked item `needs-input` with its task still `running`, so only the tasks of
an item still in the batch are read. The Then reads the route's one request to submit the batch, of the line the
scenario is tagged with."""
import json
import sys
from pathlib import Path

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
GROUPS = {"g400": "finish", "g401": "park", "g411": "resume"}
NODES = {"finish": "batches.finish", "park": "batches.park", "resume": "batches.resume"}


def _scenario(step):
    return sys.modules["vocab"].vocab4.requested.scenario(step.request.node)


def mine(step):
    found = _scenario(step)
    return found is not None and Path(found.feature.filename).stem == "batches" and bool(set(GROUPS) & set(found.tags))


def world(step):
    return step.context.setdefault("joined", {})


def first(template, term):
    """`four`, the handler put first in its key's chain."""
    def mark(fn):
        F.four(template, term, "backlog", "batches")(fn)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


@first("GivenDoes", "finish")
@first("GivenDoes", "park")
@first("GivenDoes", "resume")
def given_request(step):
    """`the driver finishes the task t1`, `the driver parks the item i2`, `the batches service resumes the batch b1`:
    the request the When's reply is on, and the thing it names."""
    if not mine(step):
        return False
    world(step)["request"] = (step.term, step.names[-1])
    return None


@first("GivenDoes", "holds")
def no_open_finding(step):
    """`no review of the batch b1 holds a review finding whose triage is `fix now` whose status is `open` that cites an
    item ...`: the batch has no review yet, so no finding."""
    if not mine(step) or not step.text.startswith("no review of the batch "):
        return False
    return None


def _shape(step):
    """The batch as the reply leaves it: every item it holds `in-batch`, its tasks `done`; a parked item
    `needs-input`, its task `running`."""
    request, named = world(step)["request"]
    given = step.context.setdefault("given", {})
    items, tasks = given.setdefault("item", {}), given.setdefault("task", {})
    parked = named if request == "park" else None
    for name in list(step.context.get("items", {})):
        B.write_item(step, name, status="needs-input" if name == parked else "in-batch")
        items.setdefault(name, {})
    for name in T.named(step, "task"):
        tasks.setdefault(name, {})["status"] = "done"
    if parked:
        tasks["_%s" % parked] = {"item": parked, "status": "running"}


@first("WhenHappens", "complete")
def completes(step):
    """`the batches service completes the request to finish the task t1` (to park the item i2, to resume the batch
    b1): `work batch route` of the node run, done, naming its task or item."""
    if not mine(step):
        return False
    _shape(step)
    T.prepare(step)
    T.ensure_batch(step)
    request, named = world(step)["request"]
    name = T.batch_name(step, next(iter(step.context["given"]["batch"])))
    things = {"finish": ["--task", T.task_id(step, named)], "park": ["--item", B.ident(named)]}.get(request, [])
    done = T.run_batch(step, "route", name, "--from", NODES[request], "--outcome", "done", *things, "--json")
    assert done.returncode == 0, (step.text, done.stdout, done.stderr)
    world(step)["response"] = json.loads(done.stdout)
    return None


@first("ThenDoes", "submit")
def submits(step):
    """`the driver submits the batch b1`: the route returned one request to submit the batch, of the scenario's line."""
    if not mine(step):
        return False
    found = world(step).get("response")
    assert found is not None and found["outcome"] == "returned", (step.text, found)
    name = T.batch_name(step, step.names[-1])
    submits = [r for r in found["content"]["requests"] if r["operation"] == "batches.submit"]
    line = "batches#r%s" % next(t for t in _scenario(step).tags if t in GROUPS)[1:]
    assert len(submits) == 1 and submits[0]["batch"] == name and submits[0]["lines"] == [line], (step.text, found)
    return None
