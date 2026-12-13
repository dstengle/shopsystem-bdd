"""Handlers of batches' submit lines of a breaking scenario routed (r344, r373, i1367, decision 0193), first in their
keys' chains: over batches_world's batch, the scenario of an item that breaks (batches_handlers4's `failing`, the
suite batches_handlers_next's `failing_suite` fails naming the item's scenario test) or the scenario of no item
(batches_handlers_reach's failing test of the fixture's `review` capability); `the item i1 does not have the task t3`
a task of the world's own in-batch item. The When leaves the batch as the reply does, `work batch review --json`
refused with the `breaking scenario` reason, then routes the refused submit, `work batch route <batch> --from
batches.submit --outcome refused --reply <file> --json`, the reply the refusal's envelope; the Thens read the route's
repairs of r344, one of each task of the item and none of another item's task, or its end of r373, the run refused
naming the scenario's test."""
import json
import sys

import batch_refusals
from plumbing import layout

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
GROUPS = {"g344", "g373", "g460", "g461"}      # of g460 and g461 the When alone: batches_handlers_route_tasks
BREAKING = "breaking scenario"


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and found.feature.filename.endswith("/batches.feature") and bool(GROUPS & set(found.tags))


def world(step):
    return step.context.setdefault("route breaking", {"others": []})


def first(template, term):
    """`four`, the handler put first in its key's chain."""
    def mark(fn):
        F.four(template, term, "backlog", "batches")(fn)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


def _module(stem):
    """A handler module of the glob, by its file's stem."""
    return next(m for m in list(sys.modules.values())
                if getattr(m, "__file__", None) and m.__file__.endswith("/%s.py" % stem))


@first("GivenDoes", "submit")
@first("GivenDoes", "run")
def given_request(step):
    """`the batches service submits the batch b1`, `the person runs the batch b1`: the requests the When's reply is
    on, the submit a node run of the batch's run."""
    if not mine(step):
        return False
    world(step)[step.term] = step.names[-1]


@first("GivenDoesNot", "has")
def has_not_task(step):
    """`the item i1 does not have the task t3`: the task of another item in the batch, the world's own in-batch one."""
    if not mine(step):
        return False
    (k1, _), (k2, task) = F.parts(step)
    assert (k1, k2) == ("item", "task"), (step.text, F.parts(step))
    world(step)["others"].append(task)


def _shape(step):
    """The batch made: the item whose scenario breaks with its tasks done, the world's own item with every task of
    another item, all done; the failing suite of the item's scenario where it breaks."""
    step.context.setdefault("given", {})
    others = world(step)["others"]
    if others:
        B.write_item(step, T.OWN_IN, title="an item the world builds", status="in-batch")
        T.given(step, "item", T.OWN_IN)
        for task in others:
            T.given(step, "task", task).update(item=T.OWN_IN, status="done")
    failing = step.context.get("failing")
    if failing:
        step.context["delivery"] = _module("batches_handlers_next").failing_suite(step, failing)
    T.prepare(step)
    T.ensure_batch(step)


@first("WhenHappens", "refuse")
def submit_refused(step):
    """`the batches service refuses the request to submit the batch b1 with the `breaking scenario` reason`: `work
    batch review` refused with the reason, its envelope the reply `work batch route` of the refused submit reads."""
    if not mine(step):
        return False
    _shape(step)
    batch = T.batch_name(step, next(iter(step.context["given"]["batch"])))
    before = step.context.get("submit refused", {}).get("before", [])
    for _ in before[1:]:     # the batch's earlier refused submits in a row (r373, r460)
        earlier = T.run_batch(step, "review", batch, "--json")
        assert earlier.returncode != 0, (earlier.stdout, earlier.stderr)
    done = T.run_batch(step, "review", batch, "--json")
    assert done.returncode != 0, (done.stdout, done.stderr)
    refusal = json.loads(done.stdout)
    assert [e["reason"] for e in refusal["errors"]] == [BREAKING], (step.text, refusal)
    envelope = T.outside(step) / "submit-refused.json"
    envelope.write_text(done.stdout, encoding="utf-8")
    routed = T.run_batch(step, "route", batch, "--from", "batches.submit", "--outcome", "refused", "--reply",
                         str(envelope), "--json")
    kept = batch_refusals.kept(step.repo, batch_refusals.submit_key(batch))
    assert kept["count"] == max(len(before), 1), (step.text, kept)
    world(step).update(refusal=refusal, response=json.loads(routed.stdout))


def _content(step):
    found = world(step).get("response")
    assert found is not None and found["outcome"] == "returned", (step.text, found)
    return found["content"]


@first("ThenDoes", "repair")
@first("ThenDoesNot", "repair")
def repairs(step):
    """`the driver repairs the task t1`: the route returned a repair of the task, of r344 alone, with the task's own
    branch and the failed test's file; `does not repair the task t3`: none of the task of another item."""
    if not mine(step):
        return False
    content, task = _content(step), T.task_id(step, step.names[-1])
    assert all(r["operation"] == "implementers.repair" and r["lines"] == ["batches#r344"]
               for r in content["requests"]) and content["ends"] is None, (step.text, content)
    held = [r for r in content["requests"] if r["task"] == task]
    if step.template == "ThenDoesNot":
        assert not held, (step.text, content)
        return None
    branch = T.task_row(step, step.names[-1])[1]
    assert len(held) == 1 and held[0]["branch"] == branch and held[0]["kept change"], (step.text, content)
    lay = layout.located(step.repo)
    assert held[0]["file"] == [lay.relative(lay.scenario_test("work-queue"))], (step.text, content)


@first("ThenDoes", "refuse")
def refuses_run(step):
    """`the batches service refuses the request to run the batch b1`: the route repaired no task and ended the run
    refused with the `breaking scenario` reason, the end r373 alone gives the refused submit."""
    if not mine(step):
        return False
    content = _content(step)
    assert content["requests"] == [], (step.text, content)
    assert content["ends"] and content["ends"]["outcome"] == "refused", (step.text, content)
    assert content["ends"]["reason"] == BREAKING, (step.text, content)
    lines = json.loads(T.run_batch(step, "route", "--lines", "--json").stdout)["content"]
    exits = [d["line"] for d in lines if d["node"] == "batches.submit" and d["reason"] == BREAKING and d["exit"]]
    assert exits == ["batches#r373"], (step.text, exits)


@first("ThenDoes", "name")
def names_scenario(step):
    """`the batches service names the scenario s1`: the run's end names the failing test of the scenario's capability,
    as the refused submit named it."""
    if not mine(step):
        return False
    kind, _ = F.parts(step)[-1]
    assert kind == "scenario", (step.text, F.parts(step))
    lay = layout.located(step.repo)
    test = "%s::" % lay.relative(lay.scenario_test(_module("batches_handlers_reach").CAPABILITY))
    named = _content(step)["ends"]["names"]
    assert named and all(n.startswith("scenario:" + test) for n in named), (step.text, named)
