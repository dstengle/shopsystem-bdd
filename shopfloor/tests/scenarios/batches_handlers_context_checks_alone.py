"""Handlers of the broken tests of a context check run again alone, and of the context checks of a batch submitted again
after its base was merged into it (reviews r51-r54, i1847), over batches_handlers_context_checks' world and first in
their keys' chains.

"The test t1 succeeds alone" a test that fails, where the watched file is there, while the run holds the test beside it in
its own file, and passes run with only the tests that broke: the check's `tests` names that file, so a run again of the
whole file fails it too. "Does not succeed alone" one that fails in every run. The workspace of a batch `awaiting-merge`
holds its items' branches merged, before batches_handlers_base_merge records its review and merges its base."""
import sys

import batch_failures

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
C = next(m for m in list(sys.modules.values()) if (getattr(m, "__file__", None) or "").endswith(
    "/batches_handlers_context_checks.py"))     # loaded before this module: the glob is sorted
requested, parts, first, world = C.requested, C.parts, C.first, C.world
FLAKY = ("def test_%s(request):\n    open(%r, 'a').write('%s\\n')\n"
         "    beside = any('test_beside' in i.nodeid for i in request.session.items)\n"
         "    assert not (beside and __import__('pathlib').Path(__file__).parents[2].joinpath(%r).exists()), 'broke here'\n"
         "\n\ndef test_beside():\n    pass\n")


@first("GivenDoes", "succeed alone")
@first("GivenDoesNot", "succeed alone")
def succeeds_alone(step):
    """`the test t1 succeeds alone in the workspace w1`, or does not."""
    (k, name), (w, _) = parts(step)
    assert (k, w) == ("test", "worktree"), step.text
    world(step).setdefault("forms", {})[name] = FLAKY if step.template == "GivenDoes" else C.BREAKS


@first("GivenDoes", "break alone")
@first("GivenDoesNot", "break alone")
def none_breaks_alone(step):
    """`no test of the context check c2 breaks alone in the workspace w1`: each that breaks succeeds alone."""
    assert step.text.startswith("no test of "), step.text
    assert set(world(step)["breaks"]) == {n for n, f in world(step)["forms"].items() if f == FLAKY}, step.text


def merged(step, name):
    """T.AFTER_BATCH: the batch branch of a batch `awaiting-merge` holds the branch of each of its items."""
    if "context checks" not in step.context or step.context["given"]["batch"][name].get("status") != "awaiting-merge":
        return
    batch, tree = T.batch_name(step, name), T.outside(step) / "holding"
    T.git(step, "worktree", "add", "-q", str(tree), batch)
    for item, found in step.context["given"]["item"].items():
        if found["batch"] == name:
            T.git(step, "merge", "-q", "--no-ff", "-m", "the item's branch", "%s-%s" % (batch, B.ident(item)), cwd=tree)
    T.git(step, "worktree", "remove", "--force", str(tree))


T.AFTER_BATCH.insert(0, merged)     # before the review of the batch's head


def _kept(step):
    """The one test failure kept: the batch's, of the submit, of the test that broke."""
    C._done(step)
    found = [(f["batch"], f["batch operation"], f["test"]) for f in batch_failures.listed(step.repo)]
    assert found == [(world(step)["batch"], "submit", C._named_test(world(step)["breaks"][0]))], (step.text, found)


def keeps(step):
    """`the batches service keeps the test failure t3`."""
    return _kept(step) if parts(step)[-1][0] == "test failure" else False


for _verb in requested.KEEPS:
    first("ThenDoes", _verb)(keeps)


@first("ThenDoes", "has")
def has(step):
    """`the batch b1 has the test failure t3`, `the test failure t3 has the test t1`."""
    return _kept(step) if "test failure" in [k for k, _ in parts(step)] else False


@first("ThenDoes", "name")
def names_once_run_alone(step):
    """`the batches service names the test t1` (r52, r54): it ran again, once, before it refused the submit; the rest of
    the line is batches_handlers_context_checks'."""
    if [k for k, _ in parts(step)][-1:] == ["test"] and "forms" in world(step):
        assert C._ran(step).count(world(step)["breaks"][0]) == 2, (step.text, C._ran(step))
    return False
