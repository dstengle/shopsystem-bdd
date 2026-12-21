"""Handlers of batches' lines of a test that reads a file a task's kept change touches (r463-r465, i1516; of a kept change
of the batch, its lines commit among them, r507, i1733), first in their keys' chains. The file is `src/bounds.txt`,
`fine` on main before the batch forks; the test is a script test, `test_bounds.py` among the context's script tests,
whose text names the file and that reads it: it marks that it ran (a file beside the repository) and breaks unless the
file still says `fine`. The kept change is a commit on the task's item's branch, citing the item, that writes the file
again: `fine, and more` where the test does not break, `broken` where `the test t2 breaks`. Of g507 the kept change is
the batch's lines commit of the item, which writes its capability's feature (work-queue's), the file
the test reads; the test breaks where the feature differs from main's, which only the lines commit makes it do. `[batch] tests` is pytest over the context's tests, so `work batch done` runs the test only
when the change reaches it (batch_reach). The item's scenario that succeeds is the world's built item's, which no test
of the world runs. The When is batches_handlers_parked's `work batch done`, or, of g465, batches_handlers_route_repair's
refused finishes routed; the Thens read the test's mark and the refusal."""
import sys
from pathlib import Path

from plumbing import layout

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
parts = F.parts
GROUPS = {"r463", "r464", "r465", "r507"}
LINES = "r507"      # the kept change the batch's lines commit, the file the item's capability's feature
READ = "src/bounds.txt"
TEST = ("import pathlib\n\n\ndef test_bounds():\n    text = pathlib.Path(%r).read_text()\n"
        "    pathlib.Path(%r).write_text('ran\\n')\n    assert text.startswith('fine'), %r + ': ' + text\n")
# g507's test: it reads the feature and, where it breaks, breaks once the feature differs from main's
FEATURED = ("import pathlib\nimport subprocess\n\n\ndef test_bounds():\n    text = pathlib.Path(%r).read_text()\n"
            "    pathlib.Path(%r).write_text('ran\\n')\n    main = subprocess.run(['git', 'show', 'main:./' + %r], "
            "capture_output=True, text=True).stdout\n    assert %r or text == main, %r + ' differs from main'\n")


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and Path(found.feature.filename).stem == "batches" and bool(GROUPS & set(found.tags))


def lines(step):
    """Whether the step is g507's, whose kept change is the batch's lines commit."""
    return LINES in sys.modules["vocab"].vocab4.requested.scenario(step.request.node).tags


def _feature(step):
    """r507's file: the feature of the capability the world gives the item its line in, relative to the context."""
    lay = layout.located(step.repo)
    return lay.relative(lay.feature(Path(T.CAP).stem))


def _write_test(step):
    """The script test that reads the file, on main: g507's breaking once the feature differs where it breaks."""
    path = step.repo / _test(step)
    path.parent.mkdir(parents=True, exist_ok=True)
    if lines(step):
        path.write_text(FEATURED % (_feature(step), str(_mark(step)), _feature(step), not world(step)["breaks"],
                                    _feature(step)))
    else:
        path.write_text(TEST % (READ, str(_mark(step)), READ))


def first(template, term):
    """`four`, the handler put first in its key's chain."""
    def mark(fn):
        F.four(template, term, "batches")(fn)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


def world(step):
    return step.context.setdefault("reads", {"touch": {}, "breaks": False})


def _mark(step):
    return T.outside(step) / "test-bounds-ran"


def _test(step):
    """The test's path, relative to the context folder."""
    lay = layout.located(step.repo)
    return lay.relative(lay.script_tests / "test_bounds.py")


@first("GivenK", "file")
def given_file(step):
    """`a file f1`: `src/bounds.txt`, `fine` on main, committed when the world is prepared."""
    if not mine(step):
        return False
    if not lines(step):
        path = step.repo / READ
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("fine\n")
    step.context.setdefault("given", {})
    lay = layout.located(step.repo)
    step.context["delivery"] = "[batch]\ntests = 'python3 -m pytest -q -p work_items -p no:cacheprovider %s'\n" % (
        lay.relative(lay.tests))


@first("GivenK", "test")
def given_test(step):
    """`a test t2`: the script test that reads the file, on main."""
    if not mine(step):
        return False
    _write_test(step)


@first("GivenDoes", "read")
def given_reads(step):
    """`the test t2 reads the file f1`: the test's text names the file, and it opens it."""
    if not mine(step):
        return False
    (k1, _), (k2, _) = parts(step)
    if (k1, k2) != ("test", "file"):
        return False


@first("GivenDoes", "touch")
def given_touches(step):
    """`the kept change k1 touches the file f1`: the kept change writes the file."""
    if not mine(step):
        return False
    (_, change), (_, file) = parts(step)
    world(step)["touch"][change] = file


@first("GivenDoes", "fail")
def given_breaks(step):
    """`the test t2 breaks`: the kept change writes the file so that the test breaks."""
    if not mine(step) or parts(step)[0][0] != "test":
        return False
    world(step)["breaks"] = True
    _write_test(step)


@first("GivenDoes", "has")
def given_lines_commit(step):
    """`the batch b1 has the kept change k1` (g507): the batch's lines commit of the item, which writes its feature."""
    if not mine(step) or not lines(step) or [k for k, _ in parts(step)] != ["batch", "commit"]:
        return False


@first("GivenDoes", "pass")
def given_succeeds(step):
    """`the scenario s1 succeeds in the workspace w1`: the world's built item's scenario, which no test runs."""
    if not mine(step):
        return False


def _changing(step, name):
    """Once the batch is made: each kept change a commit on its item's branch writing the file, citing the item."""
    if not mine(step) or not world(step)["touch"] or lines(step):     # g507's the lines commit, made already
        return
    n = T.batch_name(step, name)
    for change in world(step)["touch"]:
        item = step.context["given"].get("commit", {}).get(change, {}).get("item") or next(
            f["item"] for f in step.context["given"]["task"].values() if f["batch"] == name)
        b = B.ident(item)
        top = T.outside(step) / ("tree-reads-%s" % b)
        T.git(step, "worktree", "add", "-q", str(top), "%s-%s" % (n, b))
        tree = top / W.prefix(step.repo)
        (tree / READ).write_text("broken\n" if world(step)["breaks"] else "fine, and more\n")
        T.git(step, "commit", "-q", "-am", "%s writes the bounds\n\nItem: %s" % (change, b), cwd=tree)
        T.git(step, "worktree", "remove", "--force", str(top))


T.AFTER_BATCH.append(_changing)


@first("ThenDoes", "select")
def selects(step):
    """`the test run t3 selects the test t2`: the run `work batch done` kept ran the test, which marked it."""
    if not mine(step):
        return False
    (k1, run), (k2, _) = parts(step)
    if (k1, k2) != ("test run", "test"):
        return False
    assert run in step.context.get("kept_runs", {}), (step.text, "no test run kept")
    assert _mark(step).is_file(), (step.text, "the test did not run", step.context["result"].stdout)


@first("ThenDoes", "name")
def names_test(step):
    """`the batches service names the test t2`: the refusal names the test that broke, by its id."""
    if not mine(step):
        return False
    kind, _ = parts(step)[-1]
    if kind != "test":
        return False
    done = step.context["result"]
    said = done.stdout + done.stderr
    assert done.returncode != 0 and "%s::test_bounds" % _test(step) in said, (step.text, said)
