"""Handlers of a batch that shares a number with another bounded context's batch (batches r578-r580, measurement r40,
i1870), each taking only a step of these scenarios (`mine`), first in its key's chain of batches and a `local` of
measurement's.

The scenario's repository holds a second context folder, `OTHER`, beside the batch batches_world makes. Each batch the
Givens say shares a number with that one is OTHER's, never made here: what the Givens say it has is kept as OTHER's own
commands keep it, by the same modules asked from OTHER's folder, under the same batch name: its test run, its opening
time and its opening phase (batch_timings), its task's refused finish (batch_refusals) and the test that broke in its
test run (batch_rerun), a real test that writes to a log when it runs. The batch made here has timings of its own
(`OWN`), which its measurement and its summary still give."""
import json
import sys

import batch_refusals
import batch_rerun
import batch_timings
import measure_cost

W, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_batches_world", "shop_world_four"))
requested = sys.modules["vocab"].vocab4.requested
parts = F.parts
GROUPS = {"batches": {"r578", "r579", "r580"}, "measurement": {"r40"}}
OTHER = "c2"
SECONDS = {"test run": 1234, "opening time": 4321, "opening phase": 2345}     # OTHER's batch's
OWN = {"test run": 61, "opening time": 95, "opening phase": 7}
KINDS = {"test run": "done", "opening time": "opening", "opening phase": "phase"}
REASON = "refused in the other bounded context"
BREAKS = "def test_broke():\n    open(%r, 'a').write('ran\\n')\n    raise AssertionError('broke')\n"


def mine(step):
    found = requested.scenario(step.request.node)
    return found is not None and bool(GROUPS.get(requested.capability(step.request.node), set()) & set(found.tags))


def world(step):
    return step.context.setdefault("same number", {"has": set()})


def taking(template, *terms):
    """The handler of a step of these scenarios of `template` and one of `terms`, tried before any other."""
    def mark(fn):
        def run(step):
            return fn(step) if mine(step) and step.term in terms else False
        for term in terms:
            F.four(template, term, "batches")(run)
            chain = F.CHAINS[(template, term)]
            chain.insert(0, chain.pop())
        W.local(template)(run)
        return fn
    return mark


def others(step):
    """The scenario's batches of OTHER: each said to share a number with the batch made here."""
    said = [t.split(" shares a number with the batch ") for t in W.scenario_texts(step) if " shares a number with " in t]
    return {one.rsplit(" ", 1)[1]: here for one, here in said}


def _kinds(step):
    return tuple(k for k, _ in parts(step))


@taking("GivenK", "batch")
def a_batch(step):
    """`a batch b1` of OTHER: named as the batch made here is, and not made."""
    here = others(step).get(step.names[0])
    if here is None:
        return False
    step.context.setdefault("batches", {})[step.names[0]] = T.batch_name(step, here)
    step.context.setdefault("plans", {})[step.names[0]] = None


@taking("GivenK", "test run", "test", "opening time", "opening phase", "refused finish")
def a_thing(step):
    """What a batch of OTHER, or the task finished, has: kept once the batch is made (`keep_others`)."""


@taking("GivenDoes", "share a number")
def shares(step):
    """`the batch b1 shares a number with the batch b2`: read by `others`."""


@taking("GivenDoes", "has")
def has(step):
    """What a batch of OTHER or its task has; `the task t3 has the test run t4`: the run the finish is not to make."""
    (k1, n1), (k2, _) = parts(step)
    if n1 in others(step) or k2 in ("refused finish", "test run"):
        world(step)["has"].add(k2)
        return None
    return False


@taking("GivenDoes", "select", "fail")
def selects_and_breaks(step):
    """`the test run t1 selects the test t2`, `the test t2 breaks`: the test OTHER's batch keeps as broken."""
    if parts(step)[0][0] not in ("test run", "test"):
        return False
    world(step)["breaks"] = True


def _keep(root, batch, seconds, kinds):
    for kind in kinds:
        batch_timings.kept(root, batch, KINDS[kind], seconds[kind], "t1" if kind == "test run" else None,
                           phase="lay" if kind == "opening phase" else None)


def keep_others(step, name):
    """Once the batch is made: what the Givens say OTHER's batch of its name has, and the batch's own timings."""
    if not mine(step):
        return
    batch, other, has_ = T.batch_name(step, name), step.repo / OTHER, world(step)["has"]
    other.mkdir(exist_ok=True)
    timed = [k for k in KINDS if k in has_]
    _keep(step.repo, batch, OWN, timed)
    _keep(other, batch, SECONDS, timed)
    task = "%s-%s" % (batch, T.task_id(step, T.named(step, "task")[0])) if T.named(step, "task") else None
    if "refused finish" in has_:
        batch_refusals.count(other, task, REASON)
    if world(step).get("breaks"):
        world(step)["log"] = T.outside(step) / "broken-ran.log"
        broken = T.outside(step) / "test_broken.py"
        broken.write_text(BREAKS % str(world(step)["log"]))
        batch_rerun.keep(other, task, ["%s::test_broke" % broken])


T.AFTER_BATCH.append(keep_others)


@taking("WhenRuns", "`work batch status`")
def monitors(step):
    """`the person monitors the batch b2`: `work batch status --json`."""
    T.prepare(step)
    T.ensure_batch(step)
    done = T.run_batch(step, "status", "--json", T.batch_name(step, step.names[-1]))
    assert done.returncode == 0, (step.text, done.stdout, done.stderr)
    world(step)["reply"] = json.loads(done.stdout)["content"]["batch"]


@taking("ThenPrints", "`work`")
def returns(step):
    """`the batches service returns the batch b2`: the batch made here, by its id."""
    if _kinds(step)[-1] != "batch":
        return False
    assert world(step)["reply"]["id"] == T.batch_name(step, step.names[-1]), (step.text, world(step)["reply"])


def _figures(step):
    """The figures of the measurement kept."""
    ran = step.context["world"]
    assert ran.code == 0, (step.text, ran.err)
    return ran.figures()


def _given(step, kind):
    """What the When gave of `kind`: seconds of the measurement's, else the batch summary's text of it."""
    if "world" in step.context:
        figures = _figures(step)
        return {"test run": [r["seconds"] for r in figures["test_runs"]],
                "opening time": [figures["opening_time_seconds"]],
                "opening phase": [p["seconds"] for p in figures["opening_phases"]]}[kind]
    done = step.context["result"]
    assert done.returncode == 0, (step.text, done.stdout, done.stderr)
    label = {"test run": "- test runs: ", "opening time": "- opening time: "}[kind]
    return next(line for line in done.stdout.splitlines() if line.startswith(label))[len(label):]


@taking("ThenPrintsNot", "`work`", "`measure`")
def returns_not(step):
    """The refused finish of OTHER's task, or a timing of OTHER's batch, is not returned; the batch's own timing is."""
    (kind, name) = parts(step)[-1]
    if kind == "refused finish":
        reply = world(step)["reply"]
        assert reply["tasks"] and not reply.get("refused finishes"), (step.text, reply)
        assert REASON not in json.dumps(reply), (step.text, reply)
        return
    if kind == "duration":
        kind = next(k for k in ("test run", "opening phase") for t in W.scenario_texts(step)
                    if t.startswith("the %s " % k) and t.endswith(" has the duration %s" % name))
    found = _given(step, kind)
    if isinstance(found, list):
        assert found == [OWN[kind]], (step.text, found)
    else:
        assert measure_cost.duration(SECONDS[kind]) not in found and measure_cost.duration(OWN[kind]) in found, (
            step.text, found)


@taking("ThenDoes", "has")
def has_then(step):
    """`the test run t1 has the duration d1`: as OTHER keeps it; `the batch b2 has the measurement m1`."""
    kinds = _kinds(step)
    if kinds == ("batch", "measurement"):
        assert _figures(step)["batch"] == T.batch_name(step, step.names[0]), step.text
        return
    assert kinds[1] == "duration", step.text
    here = next(iter(others(step).values()))
    kept = [e["seconds"] for e in batch_timings.of(step.repo / OTHER, T.batch_name(step, here))
            if e["kind"] == KINDS[kinds[0]]]
    assert kept == [SECONDS[kinds[0]]], (step.text, kept)


@taking("ThenDoes", *requested.KEEPS)
def keeps(step):
    """`the measurement service keeps the measurement m1`: its record is written."""
    if _kinds(step)[-1] != "measurement":
        return False
    assert _figures(step) and step.context["world"].record().is_file(), step.text


@taking("ThenDoesNot", *requested.KEEPS)
def keeps_not(step):
    """`the batches service does not keep the test run t4`: the test that broke in OTHER's batch never ran."""
    if _kinds(step)[-1] != "test run":
        return False
    done = step.context["result"]
    assert done.returncode == 0, (step.text, done.stdout, done.stderr)
    assert not world(step)["log"].exists(), (step.text, done.stdout, done.stderr)
