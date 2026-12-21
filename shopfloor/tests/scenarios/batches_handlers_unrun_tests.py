"""Handlers of batches' refused finish whose tests are not run (r508-r510, i1734): a cheap check refuses `work batch
done` before the tests the change reaches run, each handler taking only a step of a scenario of its groups (`mine`),
first in its key's chain.

The test that reads the file and breaks is the world's `[batch] tests`, made to read the file the kept change touches
(the chore's file, batches_handlers_chore's; the Python file, batches_handlers_checked's) and exit 1. The test run the
task has is the `done` run `work batch done` times (batch_timings); the Then reads that none of the task was kept."""
import sys
from pathlib import Path

import batch_timings

T, F = (sys.modules[n] for n in ("shop_batches_world", "shop_world_four"))
parts = F.parts
GROUPS = {"r508", "r509", "r510"}
TESTS = 'tests = "python3 -c pass"'


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and Path(found.feature.filename).stem == "batches" and bool(GROUPS & set(found.tags))


def first(template, term):
    """`four`, the handler put first in its key's chain."""
    def mark(fn):
        F.four(template, term, "backlog", "batches")(fn)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


def world(step):
    return step.context.setdefault("unrun tests", {})


@first("GivenK", "test")
@first("GivenK", "test run")
def given_thing(step):
    """A test or a test run: made by what the Givens say of it."""
    if not mine(step):
        return False


@first("GivenDoes", "read")
def test_reads(step):
    """`the test t2 reads the file f1` (or the Python file p1): the world's tests read the file's path."""
    if not mine(step):
        return False
    (k1, _), (k2, name) = parts(step)
    if k1 != "test":
        return False
    says = step.context.get("says", {})
    files = step.context.get("checked", {}).get("files", {})
    world(step)["reads"] = says[name] if k2 == "file" else files[name]


@first("GivenDoes", "fail")
def test_breaks(step):
    """`the test t2 breaks`: the world's `[batch] tests` read the file and exit 1."""
    if not mine(step) or parts(step)[0][0] != "test":
        return False
    read = world(step)["reads"]
    check = "import pathlib, sys; p = pathlib.Path(%r); p.exists() and p.read_text(); sys.exit(1)" % read
    delivery = step.context.get("delivery", T.DELIVERY)
    assert TESTS in delivery, (step.text, delivery)
    step.context["delivery"] = delivery.replace(TESTS, "tests = '''python3 -c \"%s\"'''" % check)


@first("GivenDoes", "has")
def task_has_run(step):
    """`the task t1 has the test run t3`: the `done` run `work batch done` would time of the task."""
    if not mine(step) or tuple(k for k, _ in parts(step)) != ("task", "test run"):
        return False


def every_keep(fn):
    """`first` on each verb requested.py tries of a keep in turn, so no other verb's handler takes the step."""
    for verb in sys.modules["vocab"].vocab4.requested.KEEPS:
        first("ThenDoesNot", verb)(fn)
    return fn


@every_keep
def keeps_no_run(step):
    """`the batches service does not keep the test run t3`: refused, and no `done` run of the task timed."""
    if not mine(step) or parts(step)[-1][0] != "test run":
        return False
    done = step.context["result"]
    assert done.returncode == 1, (step.text, done.stdout, done.stderr)
    task = next(iter(step.context["given"]["task"]))
    batch = T.batch_name(step, step.context["given"]["task"][task]["batch"])
    runs = [e for e in batch_timings.of(step.repo, batch) if e["kind"] == "done" and e["task"] == T.task_id(step, task)]
    assert not runs, (step.text, runs, done.stderr)
