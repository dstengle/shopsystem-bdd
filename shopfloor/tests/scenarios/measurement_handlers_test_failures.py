"""Handlers of the test failures listed (measurement r27-r30, b1196), `local`s of work_queue_world's table that take only a
step of their own scenarios: a repository in which batch_failures kept the failure the Givens say of a test, on the
commit they give it (one of its own where they give none), then the later runs in which the test passed, on that
commit or on another; `shop measure list failures --json` run there, and the Thens reading what it returned, and
that it printed the same for a person."""
import json
import sys
from types import SimpleNamespace

from vocab import handler

W = sys.modules["shop_work_queue_world"]
requested = sys.modules["vocab"].vocab4.requested
GROUPS = {"r27", "r28", "r29", "r30"}
TEST = "tests/x.py::test_breaks"
ERROR = "AssertionError: broke here"
OUTPUT = "____ test_breaks ____\n\nE   %s\nE   and more\n=== short test summary info ===\nFAILED %s - Asse...\n" % (
    ERROR, TEST)


def mine(step):
    found = requested.scenario(step.request.node)
    return found is not None and requested.capability(step.request.node) == "measurement" and bool(
        GROUPS & set(found.tags))


def world(step):
    return step.context.setdefault("listed failures", {"passes": [], "fails on": None})


def local(template):
    """`W.local`, the handler taking only a step of a scenario of its own."""
    def mark(fn):
        W.local(template)(lambda step: fn(step) if mine(step) else False)
        return fn
    return mark


@local("GivenK")
def introduced(step):
    """`a test failure t1`, `a batch b1`, `a test t2`, `an error line e1`, `a kept change k1`: made by the When."""
    assert step.kind in ("test failure", "batch", "test", "error line", "kept change"), step.text


@local("GivenDoes")
@local("GivenDoesNot")
def said(step):
    """`the test failure t1 has the kept change k1`: the commit it broke on; `the test t2 passes later on the kept change
    k2`: a later run it passed in; `passes later on no kept change` and `does not pass later on`: none."""
    if step.term == "has":
        if step.nps[-1].startswith("the kept change "):
            world(step)["fails on"] = step.names[-1]
        return
    assert "later on" in step.text, step.text
    if step.template == "GivenDoes" and not step.nps[-1].startswith("no "):
        world(step)["passes"].append(step.names[-1])


def _commit(step, name):
    """The commit of the scenario's kept change `name`, checked out."""
    commits = world(step).setdefault("commits", {})
    if name not in commits:
        W.git(step.repo, "commit", "-q", "--allow-empty", "-m", "the kept change %s" % name)
        commits[name] = W.head(step.repo)
    W.git(step.repo, "checkout", "-q", commits[name])
    return commits[name]


@local("WhenRuns")
def lists(step):
    """`the person lists the failures`: `shop measure list failures`, over the failure and the later passes kept."""
    import batch_failures     # imported when run, so an audit by an earlier plugin loads this file
    assert step.command == "`measure list failures`", (step.text, step.command)
    W.init(step.repo)
    world(step)["commit"] = _commit(step, world(step)["fails on"] or "its own")
    batch_failures.keep(step.repo, step.repo, ("batch-1", "submit"), SimpleNamespace(
        returncode=1, stdout=OUTPUT, stderr=""))
    for name in world(step)["passes"]:
        _commit(step, name)
        batch_failures.watched(step.repo, step.repo, lambda args, env: (
            "pytest", SimpleNamespace(returncode=0, stdout="1 passed\n", stderr="")))([TEST])
    done = step.run("measure", "list", "failures", "--json")
    assert done.returncode == 0, (done.stdout, done.stderr)
    reply = json.loads(done.stdout)
    assert reply["outcome"] == "returned", reply
    world(step).update(rows=reply["content"], said=step.run("measure", "list", "failures").stdout)


def _row(step):
    rows = world(step)["rows"]
    assert len(rows) == 1, (step.text, rows)
    return rows[0]


@local("ThenPrints")
def returns(step):
    """`the measurement service returns the batch b1`, ... `the batch operation of the test failure t1`."""
    np, row = step.nps[0], _row(step)
    want = {"the batch operation of": ("batch operation", "submit"), "the batch ": ("batch", "batch-1"),
            "the test failure ": ("test", TEST), "the test ": ("test", TEST), "the error line ": ("error line", ERROR),
            "the kept change ": ("commit", world(step)["commit"])}
    key, value = next(v for start, v in want.items() if np.startswith(start))
    assert row[key] == value, (step.text, row)
    assert (value[:12] if key == "commit" else value) in world(step)["said"], (step.text, world(step)["said"])


@handler("ThenK_A", "test failure")
def later_pass(step):
    """`the later pass of the test failure t1 is `same commit``."""
    assert mine(step) and step.attribute == "later pass", step.text
    value = step.values[0].strip("`")
    assert _row(step)["later pass"] == value, (step.text, _row(step))
    assert "later pass: %s" % value in world(step)["said"], (step.text, world(step)["said"])
