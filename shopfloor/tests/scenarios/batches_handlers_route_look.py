"""Handlers of batches' lines of an implementer's look at the failure of a scenario of no item in the batch (r371,
r372, r376, i1417, i1423, decision 0193), first in their keys' chains. Of r376 the When is batches_handlers_route_breaking's
(the batch's refused submits in a row of batches_handlers_submit_refused, the last the When's, routed), and the Thens
read the one next request: a look at, by r376 alone, holding the failed test of the scenario of no item
(batches_handlers_reach's test of the fixture's `review` capability), its failure as the refused submit named it, the
batch's workspace and the batch brief. Of r371 and r372 `the scenario s1 has the failure f1` is that failing test, the
When runs `work batch review` of the batch, refused with the `breaking scenario` reason so it keeps the failed test,
then routes the implementer's reply, `work batch route <batch> --from "implementers.look at" --outcome done|failed
--reply <file> --json`; the Thens read the batch submitted again (r371) or the run's end refused naming the scenario's
test (r372)."""
import json
import sys

import batch_driver
import batch_git
from plumbing import layout

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
LOOKED, ROUTED = {"g371", "g372"}, {"g376"}       # the groups whose When is this module's, route_breaking's
LOOK = "implementers.look at"
OUTCOMES = {"complete": "done", "fail": "failed"}


def _tags(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    if found is None or not found.feature.filename.endswith("/batches.feature"):
        return set()
    return set(found.tags)


def mine(step, groups=LOOKED | ROUTED):
    return bool(groups & _tags(step))


def world(step):
    return step.context.setdefault("route look", {})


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


def _test(step):
    """The failing test of the scenario of no item: the test of the fixture's `review` capability."""
    lay = layout.located(step.repo)
    return "%s::test_breaks" % lay.relative(lay.scenario_test(_module("batches_handlers_reach").CAPABILITY))


@first("GivenK", "failure")
def introduced(step):
    """`a failure f1`: the failure of the scenario's test, made by the refused submit the When runs."""
    if not mine(step, LOOKED):
        return False


@first("GivenDoes", "look at")
def looking(step):
    """`the driver looks at the failure f1 in the workspace w1`: the request the When's reply is on."""
    if not mine(step, LOOKED):
        return False


@first("GivenDoes", "run")
def running(step):
    """`the person runs the batch b1`: the run the When's reply ends or goes on with."""
    if not mine(step, LOOKED):
        return False


@first("GivenDoes", "has")
def has(step):
    """`the scenario s1 has the failure f1`: the scenario's test fails, a test of a capability no item holds
    (batches_handlers_reach's); `the batch b1 has the workspace w1`: the batch's own, made by `work batch start`."""
    if not mine(step, LOOKED):
        return False
    (k1, _), (k2, _) = F.parts(step)
    if (k1, k2) == ("scenario", "failure"):
        step.context["delivery"] = _module("batches_handlers_reach").delivery(step)
        _module("batches_handlers_reach").make_tests(step)
        return None
    if (k1, k2) in (("batch", "workspace"), ("batch", "worktree")):
        return None
    return False


@first("WhenHappens", "complete")
@first("WhenHappens", "fail")
def looked_at(step):
    """`the implementers service completes (fails) the request to look at the failure f1 in the workspace w1`: `work
    batch review` refused for the failing test, then `work batch route` of the look at's node run, the implementer's
    reply its outcome (a failed one with its own reason)."""
    if not mine(step, LOOKED):
        return False
    step.context.setdefault("given", {})
    T.prepare(step)
    T.ensure_batch(step)
    batch = T.batch_name(step, next(iter(step.context["given"]["batch"])))
    done = T.run_batch(step, "review", batch, "--json")
    assert done.returncode != 0 and [e["reason"] for e in json.loads(done.stdout)["errors"]] == [
        "breaking scenario"], (step.text, done.stdout, done.stderr)
    outcome = OUTCOMES[step.term]
    said = {"outcome": outcome, **({"reason": "the failure is outside the batch"} if outcome == "failed" else {})}
    envelope = T.outside(step) / "looked-at.json"
    envelope.write_text(json.dumps(said), encoding="utf-8")
    routed = T.run_batch(step, "route", batch, "--from", LOOK, "--outcome", outcome, "--reply", str(envelope),
                         "--json")
    world(step).update(response=json.loads(routed.stdout), batch=batch)


def _content(step):
    found = world(step).get("response") or step.context.get("route breaking", {}).get("response")
    assert found is not None and found["outcome"] == "returned", (step.text, found)
    return found["content"]


def _look(step):
    """The one next request of a look at, by r376 alone, with the run going on."""
    content = _content(step)
    assert [(r["operation"], r["lines"]) for r in content["requests"]] == [(LOOK, ["batches#r376"])], (
        step.text, content)
    assert content["ends"] is None, (step.text, content)
    return content["requests"][0]


@first("ThenDoes", "has")
def then_has(step):
    """`the scenario s1 has the failure f1`: the look at holds the scenario's failing test and its failure, as the
    refused submit named it; `the batch b1 has the batch brief b2`: the brief `work batch start` writes."""
    if not mine(step, ROUTED):
        return False
    (k1, _), (k2, _) = F.parts(step)
    found = _look(step)
    if (k1, k2) == ("scenario", "failure"):
        named = [n for e in step.context["route breaking"]["refusal"]["errors"] for n in e.get("names") or []]
        failures = [n.split(":", 1)[1].strip() for n in named if n.startswith("failure:")]
        assert found["scenario"] == [_test(step)], (step.text, found)
        assert failures and found["failure"] == failures and "test_breaks" in failures[0], (step.text, found, named)
        return None
    if (k1, k2) == ("batch", "batch brief"):
        batch = T.batch_name(step, next(iter(step.context["given"]["batch"])))
        assert found["batch brief"] == str(batch_driver.path(step.repo, batch)), (step.text, found)
        return None
    return False


@first("ThenDoes", "look at")
def looks_at(step):
    """`the driver looks at the failure f1 in the workspace w1 with the scenario s1 and the batch brief b2`: the one
    next request is a look at in the batch's own workspace, holding the scenario, its failure and the brief."""
    if not mine(step, ROUTED):
        return False
    found = _look(step)
    batch = T.batch_name(step, next(iter(step.context["given"]["batch"])))
    assert found["batch"] == batch and found["workspace"] == str(batch_git.tree_path(step.repo, batch).resolve()), (
        step.text, found)
    assert found["scenario"] and found["failure"] and found["batch brief"], (step.text, found)


@first("ThenDoes", "submit")
def submits(step):
    """`the driver submits the batch b1`: the one next request is the batch's submit, by r371 alone."""
    if not mine(step, LOOKED):
        return False
    content = _content(step)
    assert content["requests"] == [{"operation": "batches.submit", "batch": world(step)["batch"],
                                    "lines": ["batches#r371"]}] and content["ends"] is None, (step.text, content)


@first("ThenDoes", "refuse")
def refuses_run(step):
    """`the batches service refuses the request to run the batch b1`: no next request, the run ended refused with the
    implementer's own reason, by the exit r372 alone of a failed look at."""
    if not mine(step, LOOKED):
        return False
    content = _content(step)
    assert content["requests"] == [] and content["ends"]["outcome"] == "refused", (step.text, content)
    assert content["ends"]["reason"] == "the failure is outside the batch", (step.text, content)
    lines = json.loads(T.run_batch(step, "route", "--lines", "--json").stdout)["content"]
    exits = [d["line"] for d in lines if d["node"] == LOOK and d["outcome"] == "failed" and d["exit"]]
    assert exits == ["batches#r372"], (step.text, exits)


@first("ThenDoes", "name")
def names_scenario(step):
    """`the batches service names the scenario s1`: the run's end names the scenario's failing test, as the refused
    submit kept it."""
    if not mine(step, LOOKED):
        return False
    assert _content(step)["ends"]["names"] == ["scenario:%s" % _test(step)], (step.text, _content(step))
