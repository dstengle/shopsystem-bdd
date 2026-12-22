"""Handlers of the test failures listed (measurement r27-r34, b1196, i1829), `local`s of work_queue_world's
table that take only a step of their own scenarios: a repository in which batch_failures kept the failure the Givens say
of a test, on the commit they give it (one of its own where they give none), then the later runs in which the test
passed, on that commit, on another of the same content or on one of other content, and the run whose report does not say
that it passed or that wrote none, on the commit it broke on; `shop measure list failures --json` run there, and the
Thens reading what it returned, and that it printed the same for a person."""
import json
import sys
from pathlib import Path
from types import SimpleNamespace

from vocab import handler

W = sys.modules["shop_work_queue_world"]
requested = sys.modules["vocab"].vocab4.requested
GROUPS = {"r27", "r28", "r30", "r31", "r32", "r33", "r34"}
TEST = "tests/x.py::test_breaks"
ERROR = "AssertionError: broke here"
OUTPUT = "____ test_breaks ____\n\nE   %s\nE   and more\n=== short test summary info ===\nFAILED %s - Asse...\n" % (
    ERROR, TEST)


def mine(step):
    found = requested.scenario(step.request.node)
    return found is not None and requested.capability(step.request.node) == "measurement" and bool(
        GROUPS & set(found.tags))


def world(step):
    return step.context.setdefault("listed failures", {"passes": [], "fails on": None, "matches": {}, "report": None})


def local(template):
    """`W.local`, the handler taking only a step of a scenario of its own."""
    def mark(fn):
        W.local(template)(lambda step: fn(step) if mine(step) else False)
        return fn
    return mark


@local("GivenK")
def introduced(step):
    """`a test failure t1`, `a batch b1`, `a test t2`, `an error line e1`, `a kept change k1`, `a test run t3`, `a test
    report t4`: made by the When."""
    assert step.kind in ("test failure", "batch", "test", "error line", "kept change", "test run", "test report"), (
        step.text)


@local("GivenDoes")
@local("GivenDoesNot")
def said(step):
    """`the test failure t1 has the kept change k1`: the commit it broke on; `the test t2 passes later on the kept change
    k2`: a later run it passed in; `passes later on no kept change` and `does not pass later on`: none. `the kept change
    k2 matches the kept change k1`: a commit of the same content; `no kept change matches`: each of its own. `the test
    run t3 has the test report t4`, which `does not confirm the test`: a later run whose report leaves the test out;
    `has no test report`: one that wrote none."""
    if step.term == "has":
        if step.nps[-1].startswith("the kept change "):
            world(step)["fails on"] = step.names[-1]
        elif "test report" in step.nps[-1]:
            world(step)["report"] = "none" if step.nps[-1].startswith("no ") else "leaves it out"
        return
    if step.term == "match":
        if not step.nps[0].startswith("no "):
            world(step)["matches"][step.names[0]] = step.names[-1]
        return
    if step.term in ("select", "confirm"):
        assert (step.term == "select") == (step.template == "GivenDoes"), step.text
        return
    assert "later on" in step.text, step.text
    if step.template == "GivenDoes" and not step.nps[-1].startswith("no "):
        world(step)["passes"].append(step.names[-1])


def _commit(step, name):
    """The commit of the scenario's kept change `name`, checked out: its content its own, or that of the one it matches."""
    commits = world(step).setdefault("commits", {})
    if name not in commits:
        (step.repo / "content.txt").write_text(world(step)["matches"].get(name, name) + "\n")
        W.git(step.repo, "add", "content.txt")
        W.git(step.repo, "commit", "-q", "--allow-empty", "-m", "the kept change %s" % name)
        commits[name] = W.head(step.repo)
    W.git(step.repo, "checkout", "-q", commits[name])
    return commits[name]


def _runs(step, report):
    """A run of the test alone that holds, its report naming the tests of `report`, or none written (None)."""
    import batch_failures

    def run(args, env):
        if report is not None:
            Path(env[batch_failures.ENV]).write_text("".join(test + "\n" for test in report))
        return "pytest", SimpleNamespace(returncode=0, stdout="1 passed\n", stderr="")
    batch_failures.watched(step.repo, step.repo, run)([TEST])


@local("WhenRuns")
def lists(step):
    """`the person lists the failures`: `shop measure list failures`, over the failure and the later passes kept."""
    import batch_failures  # imported when run, so an audit by an earlier plugin loads this file
    assert step.command == "`measure list failures`", (step.text, step.command)
    W.init(step.repo)
    world(step)["commit"] = _commit(step, world(step)["fails on"] or "its own")
    batch_failures.keep(step.repo, step.repo, ("batch-1", "submit"), SimpleNamespace(
        returncode=1, stdout=OUTPUT, stderr=""))
    for name in world(step)["passes"]:
        _commit(step, name)
        _runs(step, [TEST])
    if world(step)["report"]:
        _runs(step, None if world(step)["report"] == "none" else ["tests/x.py::test_other"])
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
