"""Handlers of the test failures a batch keeps (batches r534, r535, reviews r40-r42, b1196), first in their keys' chains:
over batches_world's batch, a real pytest run of the fixture's `tests/scenarios/test_work_queue.py`, whose one test
breaks while a file outside the repository is missing (`BREAKS`), or, for a submit done though the test broke (r41),
while the run collects another test file too (`FLAKY`), so that it passes run again alone.

The When runs `shop work batch done` of the task or `shop work batch review` of the batch. A test failure a Given names
is kept by such a run, refused, before it; the file is then made, so the When's run passes. The Thens read what
batch_failures keeps, and that its commit is the one the run was on.

And of the check results a submit keeps (reviews r43, b1198): the When, `shop work batch review` of the batch whose
one-test run passes, and the Thens, the test's verdict kept (check_results) for the head the batch's branch has."""
import sys

import batch_git
from plumbing import layout

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
requested = sys.modules["vocab"].vocab4.requested
parts = F.parts
GROUPS = {"batches": {"r534", "r535"}, "reviews": {"r40", "r41", "r42", "r43"}}
ERROR = "AssertionError: broke here"
BREAKS = "def test_selected():\n    assert __import__('pathlib').Path(%r).exists(), 'broke here\\nand more'\n"
FLAKY = ("def test_selected(request):\n    assert not any('test_review' in i.nodeid for i in request.session.items), "
         "'broke here\\nand more'\n")
TESTS = "[batch]\ntests = 'python3 -m pytest -q -p work_items -p no:cacheprovider'\nworktrees = '%s'\n"


def listed(step):
    """batch_failures' `listed`, imported when a step runs, so an audit by an earlier plugin loads this file."""
    import batch_failures
    return batch_failures.listed(step.repo)


def mine(step):
    found = requested.scenario(step.request.node)
    return found is not None and bool(GROUPS.get(requested.capability(step.request.node), set()) & set(found.tags))


def world(step):
    return step.context.setdefault("test failures", {"earlier": False, "breaks": False})


def first(template, term):
    """`four`, the handler put first in its key's chain, taking only a step of a scenario of its own."""
    def mark(fn):
        def run(step):
            return fn(step) if mine(step) else False
        F.four(template, term, "backlog", "batches")(run)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


@first("GivenK", "test failure")
def earlier_failure(step):
    """`a test failure t1`: kept by a refused run before the When's."""
    world(step)["earlier"] = True


@first("GivenK", "test run")
@first("GivenK", "test")
def introduced(step):
    """`a test run t1`, `a test t2`: the When's run and the fixture's one test."""


@first("GivenDoes", "has")
def has(step):
    """What has the test run or the test failure: the scenario's task, or its batch."""
    (k1, n1), (k2, n2) = parts(step)
    assert (k1, k2) in (("batch", "task"), ("batch", "test run"), ("task", "test run"), ("batch", "test failure")), (
        step.text)
    T.given(step, k1, n1)
    if k2 == "task":
        T.given(step, k2, n2)["batch"] = n1


@first("GivenDoes", "select")
def selects(step):
    """`the test run t1 selects the test t2`: the run collects the fixture's test."""
    assert [k for k, _ in parts(step)] == ["test run", "test"], step.text


@first("GivenDoes", "fail")
def breaks(step):
    """`the test t2 breaks` in the When's run."""
    assert parts(step)[0][0] == "test", step.text
    world(step)["breaks"] = True


@first("GivenDoes", "finish")
@first("GivenDoes", "submit")
def requests(step):
    """`the driver finishes the task t2`, `the driver submits the batch b1`: the request the When's reply is on."""
    world(step)["operation"] = step.term


def _tests(step, flaky):
    """The fixture's tests and `[batch] tests`, written before the batch is made."""
    lay, mended = layout.located(step.repo), T.outside(step) / "mended"
    lay.scenarios.mkdir(parents=True, exist_ok=True)
    lay.scenario_test("work-queue").write_text(FLAKY if flaky else BREAKS % str(mended))
    lay.scenario_test("review").write_text("def test_passes():\n    pass\n")
    step.context["delivery"] = TESTS % (T.outside(step) / "worktrees").as_posix()
    return mended


def _run(step):
    """(the run of the request, the commit its tests ran on)."""
    batch = T.batch_name(step, next(iter(step.context["given"]["batch"])))
    if world(step)["operation"] == "submit":
        done = T.run_batch(step, "review", batch)
        tree = batch_git.tree_path(step.repo, batch)
    else:
        task = T.task_id(step, T.named(step, "task")[0])
        done = T.run_batch(step, "done", batch, task)
        tree = batch_git.tree_path(step.repo, "%s-%s" % (batch, task))
    return done, T.git(step, "rev-parse", "HEAD", cwd=tree).strip()


@first("WhenHappens", "refuse")
@first("WhenHappens", "complete")
def replies(step):
    """The batches service refuses (completes) the request: `shop work batch done` or `review`, after the refused one
    that kept the failure a Given names."""
    completes, submits = step.term == "complete", world(step)["operation"] == "submit"
    step.context.setdefault("given", {})
    if not submits:
        T.given(step, "task", T.named(step, "task")[0])["status"] = "running"
    mended = _tests(step, flaky=completes and world(step)["breaks"])
    T.prepare(step)
    T.ensure_batch(step)
    if not submits:
        name = T.named(step, "task")[0]
        batch = step.context["given"]["task"][name]["batch"]
        top = batch_git.trees_dir(step.repo) / ("%s-%s" % (T.batch_name(step, batch), T.task_id(step, name)))
        T.git(step, "worktree", "add", "-q", str(top), T.task_row(step, name)[1])
    if world(step)["earlier"]:
        done, commit = _run(step)
        assert done.returncode != 0, (step.text, done.stdout, done.stderr)
        world(step)["before"], world(step)["commit"] = listed(step), commit
        assert len(world(step)["before"]) == 1, (step.text, world(step)["before"])
        mended.write_text("")
    done, commit = _run(step)
    assert (done.returncode == 0) == completes, (step.text, done.stdout, done.stderr)
    assert completes or "breaking scenario" in done.stderr, (step.text, done.stderr)
    world(step).setdefault("commit", commit)


@first("GivenK_A", "test")
def verdict(step):
    """`the verdict of the test t2 is `passed``: the run's one test does not break."""
    assert step.values == ["`passed`"], step.text


@first("WhenRuns", "`work batch review`")
def submits(step):
    """`the person submits the batch b1` (r43): its worktree's run passes, no check result kept before it."""
    world(step)["operation"] = "submit"
    mended = _tests(step, flaky=False)
    mended.write_text("")
    T.prepare(step)
    T.ensure_batch(step)
    done, world(step)["commit"] = _run(step)
    assert done.returncode == 0, (step.text, done.stdout, done.stderr)
    step.context["result"] = done


def _check_result(step):
    """The run's test has a check result for the head of the batch's branch, and a test the run did not select none."""
    import check_results      # when a step runs, as `listed` imports
    lay, head = layout.located(step.repo), world(step)["commit"]
    batch = T.batch_name(step, next(iter(step.context["given"]["batch"])))
    assert T.git(step, "rev-parse", batch).strip() == head, step.text
    test = "%s::test_selected" % lay.relative(lay.scenario_test("work-queue"))
    assert check_results.passed(step.repo, head, [test, "%s_too" % test]) == [test], (step.text, head)


def _kept(step):
    """The one test failure kept, still the one kept before a run that passed."""
    found = listed(step)
    assert len(found) == 1, (step.text, found)
    for before in world(step).get("before", []):
        assert {k: v for k, v in found[0].items() if k != "later pass"} == {
            k: v for k, v in before.items() if k != "later pass"}, (step.text, before, found)
    return found[0]


def _holds(step, kind):
    """The kept failure's part named by `kind` is the run's own; a check result, or its head, as `_check_result`."""
    if kind in ("check result", "head"):
        return _check_result(step)
    found, lay = _kept(step), layout.located(step.repo)
    want = {"test failure": None, "error line": ("error line", ERROR), "commit": ("commit", world(step)["commit"]),
            "test": ("test", "%s::test_selected" % lay.relative(lay.scenario_test("work-queue")))}
    assert kind in want, step.text
    if want[kind]:
        key, value = want[kind]
        assert found[key] == value, (step.text, found, value)


for _verb in requested.KEEPS:
    @first("ThenDoes", _verb)
    def keeps(step):
        """`the batches service keeps the test failure t3`, `... the error line e1`, `... the kept change k1`."""
        _holds(step, parts(step)[-1][0])


@first("ThenDoes", "for")
@first("ThenDoes", "has")
def has_then(step):
    """`the batch b1 has the test failure t3`: kept under the batch; `the test failure t3 has the test t2`, ... ; `the
    batch b1 has the head h1`, `the check result c1 is for the head h1`, `the test t2 has the check result c1`."""
    (k1, n1), (k2, _) = parts(step)
    if k1 == "batch" and k2 != "head":
        assert _kept(step)["batch"] == T.batch_name(step, n1), (step.text, _kept(step))
    _holds(step, k2)


@first("ThenDoes", "set")
def sets(step):
    """`the batches service sets the batch operation of the test failure t3 to `submit``."""
    value = step.values[0].strip("`")
    assert value in ("finish", "submit") and _kept(step)["batch operation"] == value, (step.text, _kept(step))
