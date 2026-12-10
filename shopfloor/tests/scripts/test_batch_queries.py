"""batch_queries' `uncited` (batches r342, i1361): a kept change citing no item is the task's own only on its branch's
first-parent line, so the task whose branch merged another task's holding one is not told to amend it too; and `work
batch review` keeps the batch's refused submits in a row with their reason, forgetting them once the submit is done
(batch_refusals' `submitting`, r340)."""
import batch_plan
import batch_queries
import batch_refusals
from backlog_testing import git, work
from batch_testing import commit_on
from test_batch_tasks import build, resumed, started, toolchain, tree  # noqa: F401  (the fixture)


def test_a_merged_uncited_commit_is_only_its_own_tasks(started, batch_outside):  # noqa: F811
    resumed(started)
    build(started, "t1", "b1", ["r5"])
    build(started, "t2", "b2", ["r6"])
    sha = commit_on(started, "batch-1-b2", "src/x.txt", "x\n", "no trailer")      # the later task's own
    git(tree(started, "t1"), "merge", "-q", "--no-ff", "-X", "ours", "batch-1-b2", "-m", "merge b2\n\nItem: b1")
    batch = batch_plan.find(started, "batch-1")
    found = batch_queries.uncited(started, batch, batch.tasks)
    assert [(t.task, kept.split()[0]) for t, kept in found] == [("t2", sha[:len(found[0][1].split()[0])])]


def test_a_refused_submit_is_kept_with_its_reason_and_forgotten_once_done(started, batch_outside):  # noqa: F811
    resumed(started)
    build(started, "t1", "b1", ["r5"])
    assert work(started, "batch", "done", "batch-1", "t1").returncode == 0
    key = batch_refusals.submit_key("batch-1")
    for n in (1, 2):
        done = work(started, "batch", "review", "batch-1")
        assert done.returncode == 1
        found = batch_refusals.kept(started, key)
        assert found["count"] == n and "is running, not done" in found["reason"], found
    build(started, "t2", "b2", ["r6"])
    assert work(started, "batch", "done", "batch-1", "t2").returncode == 0
    done = work(started, "batch", "review", "batch-1")
    assert done.returncode == 0, done.stderr
    assert batch_refusals.kept(started, key) == {"reason": None, "count": 0}
