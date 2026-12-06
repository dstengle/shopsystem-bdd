"""Handlers of a test run that starts no pytest-xdist worker (b1195, batches r236, r237): "the test run t2 selects the
test t3" counts the tests the task's run selects: the passing item's scenario (batches_handlers_parked's bound test)
and one more test for each other it selects, each failing in an xdist worker, appended to the bound test file just
before `work batch done` runs, with `-n auto` in the run's PYTEST_ADDOPTS, so that the done passes only when its run is
serial. The Thens read the test run `work` kept (batch_timings' line of the run, of the task under `done`, of the
batch under `start`) and its parallelism."""
import json
import sys

import batch_timings

W, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_batches_world", "shop_world_four"))
four, parts = F.four, F.parts
BOTH = ("backlog", "batches")
TEST = "\n\ndef test_selected_%d():\n    assert not __import__('os').environ.get('PYTEST_XDIST_WORKER'), 'in a worker'\n"


@four("GivenDoes", "has", *BOTH)
def task_has_run(step):
    """The task has the test run: the run `work batch done` makes of the tests its change reaches."""
    if [k for k, _ in parts(step)] != ["task", "test run"]:
        return False


@four("GivenDoes", "select", *BOTH)
def run_selects(step):
    """The test run selects the test: one more test of the run."""
    (k1, _), (k2, test) = parts(step)
    if (k1, k2) != ("test run", "test"):
        return False
    step.context.setdefault("selected", []).append(test)


def selected_tests(step):
    """Just before the run: the tests selected but the passing scenario's own added to its bound test file, and every
    pytest run given `-n auto`."""
    count = len(step.context.get("selected", ()))
    bound = T.outside(step) / "passing" / "test_passing.py"
    if not count or not bound.is_file():
        return
    with open(bound, "a", encoding="utf-8") as out:
        out.write("".join(TEST % k for k in range(1, count)))
    # no worker named by the suite's own run, when it runs in one
    step.context.setdefault("env", {}).update(PYTEST_ADDOPTS="-n auto", PYTEST_XDIST_WORKER="")


T.BEFORE_RUN.append(selected_tests)


@four("GivenK", "test", *BOTH)
def given_test(step):
    """A test, one the test run selects."""


def _runs(step):
    """The test runs `work` kept of the scenario's batch, in the order kept."""
    done = step.context["result"]
    assert done.returncode == 0, (step.text, done.stdout, done.stderr)
    path = batch_timings.path(step.repo)
    lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
    return [entry for entry in map(json.loads, lines) if entry.get("kind") in ("done", "laid")]


@four("ThenDoes", "write", *BOTH)
def keeps_run(step):
    """`work` kept the test run: its last line, named for the Thens after."""
    found = parts(step)
    if found[-1][0] != "test run":
        return False
    runs = _runs(step)
    assert runs, (step.text, "no test run was kept")
    step.context.setdefault("kept_runs", {})[found[-1][1]] = runs[-1]


@four("ThenDoes", "has", *BOTH)
def has_run(step):
    """The task (its plan's id) or the batch (its name) has the kept test run."""
    (k1, owner), (k2, run) = parts(step)
    if k2 != "test run" or k1 not in ("task", "batch") or run not in step.context.get("kept_runs", {}):
        return False
    entry = step.context["kept_runs"][run]
    if k1 == "task":
        assert (entry["kind"], entry["task"]) == ("done", T.task_id(step, owner)), (step.text, entry)
    else:
        assert (entry["kind"], entry["batch"]) == ("laid", T.batch_name(step, owner)), (step.text, entry)


@four("ThenK_A", "test run", *BOTH)
def run_parallelism(step):
    """`the parallelism of the test run t13 is `serial``: the kept test run's parallelism is the value."""
    entry = step.context.get("kept_runs", {}).get(step.names[0])
    assert entry is not None, ("no test run kept", step.text)
    assert entry.get("parallelism") == step.values[0].strip("`"), (step.text, entry)
