"""Handlers of the driving run that holds a batch (batches r413-r417, i1472), first in their keys' chains. Over
batches_world's batch b1, every task of it done, the driving run d1 a Given names is the graph runner's, taken in a
session of its own as `work batch run` takes it (batch_driving's `take`), its process a stand-in that runs until the
test ends (`running`) or is killed before the When (`lost`). The When is a second run, `work batch run batch-1 --json`
in another session, whose graph's agents are batches_handlers_stand_in's (i1639), or the driver's `work batch end` of
d1. The Thens read the response, the driving runs as the graph's first agent found them while the run held the batch,
and batch_driving's `kept` and `holder`."""
import json
import os
import subprocess
import sys
from pathlib import Path

import batch_driver
import batch_driving
import batch_plan

T, F = (sys.modules[n] for n in ("shop_batches_world", "shop_world_four"))
GROUPS = {"g413", "g414", "g415", "g416", "g417"}
BATCH, FIRST, SECOND = "batch-1", "session-one", "session-two"
KEEPING = ("keep", "write", "commit", "post")      # the adapter's terms of keep


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and Path(found.feature.filename).stem == "batches" and bool(GROUPS & set(found.tags))


def world(step):
    return step.context.setdefault("driving", {"status": None})


def first(template, term):
    """`four`, the handler put first in its key's chain, taking this module's scenarios alone."""
    def mark(fn):
        def taking(step):
            return fn(step) if mine(step) else False
        F.four(template, term, "backlog", "batches")(taking)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


@first("GivenK", "driving run")
@first("GivenDoes", "hold")
@first("GivenDoes", "holds")
def given_run(step):
    """`a driving run d1`, `the driving run d1 holds the batch b1`, `no driving run holds the batch b1`: d1 is the one
    the first run keeps, its status said; the d2 of r417 the one the When's run keeps."""


@first("GivenK_A", "driving run")
def given_status(step):
    world(step)["status"] = step.values[0].strip("`")


@first("GivenK_A", "batch")
def given_batch(step):
    """The status of the batch b1; `awaiting-merge`, the one it is not, leaves it `building`."""
    said = step.values[0].strip("`")
    world(step)["batch"] = "building" if said == "awaiting-merge" else said


def stand_in():
    """batches_handlers_stand_in, the stand-in `claude` of the run's graph."""
    return next(m for m in list(sys.modules.values())
                if getattr(m, "__file__", None) and m.__file__.endswith("/batches_handlers_stand_in.py"))


def _run(step, *words, session, pid):
    """`work batch <words>` as `session`, whose process is `pid`: its response."""
    step.context["env"] = {"CLAUDE_CODE_SESSION_ID": session, "CLAUDE_PID": str(pid),
                           **stand_in().env(step, T.outside(step), BATCH)}
    done = step.context["result"] = T.run_batch(step, *words, "--json")
    return json.loads(done.stdout)


def _state(step):
    """What a refused run leaves as it was: the commits, the plan and the driver folder."""
    folder = batch_driver.path(step.repo, BATCH).parent
    return (T.git(step, "rev-parse", "HEAD", BATCH), T.plan_field(step, "b1", "status"),
            {p.name: p.read_bytes() for p in folder.glob("*")})


def _prepared(step):
    """The batch b1, in review through the batch's own submit where the Given says so, and d1 holding it."""
    w = world(step)
    step.context.setdefault("given", {})["batch"] = {"b1": {}}
    T.prepare(step)
    T.ensure_batch(step)
    if w.get("batch") == "in-review":
        done = T.run_batch(step, "review", BATCH)
        assert T.plan_field(step, "b1", "status") == "in-review", (done.stdout, done.stderr)
    if w["status"] is None:
        assert batch_driving.kept(step.repo, BATCH) == [], step.text
        return
    process = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(600)"])
    step.request.addfinalizer(lambda: (process.kill(), process.wait()))
    step.request.getfixturevalue("monkeypatch").setenv("CLAUDE_CODE_SESSION_ID", FIRST)
    w["d1"] = batch_driving.take(step.repo, batch_plan.find(step.repo, BATCH), batch_driving.GRAPH_RUNNER)
    batch_driving.runs_in(step.repo, w["d1"], process.pid)
    step.request.getfixturevalue("monkeypatch").delenv("CLAUDE_CODE_SESSION_ID")
    if w["status"] == "lost":
        process.kill()
        process.wait()


@first("WhenRuns", "`work batch run`")
def runs(step):
    """`the person runs the batch b1`: in a session whose process is this test's, not the first run's."""
    _prepared(step)
    w = world(step)
    w["before"] = _state(step)
    w["said"] = _run(step, "run", BATCH, session=SECOND, pid=os.getpid())


@first("WhenRuns", "`work batch end`")
def ends(step):
    """`the driver ends the driving run d1`."""
    _prepared(step)
    w = world(step)
    w["plan"] = T.plan_field(step, "b1", "status")
    w["said"] = _run(step, "end", w["d1"], session=FIRST, pid=os.getpid())
    assert w["said"]["outcome"] == "done", (step.text, w["said"])


@first("ThenDoes", "refuse")
def refuses(step):
    """`the batches service refuses this request`, with nothing changed (U17)."""
    w = world(step)
    assert w["said"]["outcome"] == "refused", (step.text, w["said"])
    assert _state(step) == w["before"], step.text


@first("ThenDoes", "name")
def names(step):
    """The refusal names the driving run d1, whose name says what it is by and its session, and the reason."""
    w = world(step)
    [error] = w["said"]["errors"]
    if step.names:
        assert error["names"] == ["driving run:%s" % w["d1"]], (step.text, error)
        assert batch_driving.GRAPH_RUNNER in w["d1"] and FIRST in w["d1"], (step.text, w["d1"])
    else:
        assert error["reason"] == step.nps[0].strip("`"), (step.text, error)


def _newest(step):
    """The driving run the When's run keeps, which its response names: it alone held the batch while the run's graph
    ran, as its first agent found the driving runs."""
    said = world(step)["said"]
    assert said["outcome"] == "done" and stand_in().asked(T.outside(step)), (step.text, said)
    running = [r for r in stand_in().held(T.outside(step)) if r["status"] == "running"]
    assert [r["name"] for r in running] == [said["content"]["driving run"]], (step.text, said, running)
    assert running[0]["session"] == SECOND and running[0]["name"] != world(step).get("d1"), (step.text, running)


def keeps(step):
    """`the batches service keeps the driving run d1` (d2, of r417), `the batch b2` of r416: the batch as it was."""
    if step.names[-1].startswith("b"):
        assert T.plan_field(step, "b1", "status") == world(step)["plan"], step.text
        return
    _newest(step)


for _verb in KEEPING:
    first("ThenDoes", _verb)(keeps)


@first("ThenDoes", "hold")
@first("ThenDoes", "holds")
def holds(step):
    _newest(step)


@first("ThenDoesNot", "hold")
@first("ThenDoesNot", "holds")
def holds_not(step):
    """`the driving run d1 does not hold the batch b2`: no driving run holds the batch d1 held."""
    assert batch_driving.holder(step.repo, BATCH) is None, (step.text, batch_driving.kept(step.repo, BATCH))


@first("ThenDoes", "set")
def sets(step):
    """`the batches service sets the status of the driving run d1 to `ended``."""
    w = world(step)
    [found] = [r for r in batch_driving.kept(step.repo, BATCH) if r["name"] == w["d1"]]
    assert found["status"] == step.values[-1].strip("`") == "ended", (step.text, found)
