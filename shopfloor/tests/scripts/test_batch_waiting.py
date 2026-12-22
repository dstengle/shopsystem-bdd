"""batch_waiting (batches r559, r560, r569, i1834, i1842): what a reopened task waits for, read off its branch's head, and which are
ready once a task is finished or its item parked: one that waits for two amended items only once both are finished, and none whose branch
a later commit moved on, that was still being built when the amendment came, or that is done."""
import batch_waiting
from backlog_testing import git, item_text
from batch_plan import Batch, Task
from batch_testing import commit_on
from plumbing import layout


def batch_of(root, items):
    """A building batch of one task an item, i1 and i2 running and each other done, in a repository of its own."""
    git(root, "init", "-q", "-b", "main")
    for key, value in (("user.name", "T"), ("user.email", "t@example.com"), ("commit.gpgsign", "false")):
        git(root, "config", key, value)
    backlog = layout.located(root).backlog
    backlog.mkdir(parents=True)
    for item in items:
        (backlog / ("%s.md" % item)).write_text(item_text(item, title="Item %s" % item, status="in-batch"))
    git(root, "add", "-A")
    git(root, "commit", "-q", "-m", "the backlog")
    forked = git(root, "rev-parse", "HEAD").strip()
    tasks = [Task("t%d" % k, i, "running", "batch-1-%s" % i) for k, i in enumerate(items, 1)]
    for task in tasks:
        git(root, "branch", task.branch, forked)
        commit_on(root, task.branch, "src/%s.txt" % task.item, "built\n", "built\n\nItem: %s" % task.item)
    return Batch("batch-1", "batch/x/batch-1", "building", "main", forked, "batch-1", None, tasks)


def amended(root, task, item, waits=True):
    commit_on(root, task.branch, "lines/%s.txt" % item, "amended\n", "amended\n\nApplied: abc\nItem: %s\nItem: %s%s" % (
        task.item, item, "\n%s: %s" % (batch_waiting.TRAILER, item) if waits else ""))


def test_a_task_waiting_for_two_items_is_ready_once_both_are_finished(tmp_path):
    batch = batch_of(tmp_path, ["i1", "i2", "i3"])
    first, second, third = batch.tasks
    amended(tmp_path, third, "i1")
    amended(tmp_path, third, "i2")
    assert batch_waiting.waits_for(tmp_path, batch, third) == ["i2", "i1"]
    first.status = "done"
    assert batch_waiting.ready(tmp_path, batch, "i1") == []
    second.status = "done"
    assert batch_waiting.ready(tmp_path, batch, "i2") == [third]
    third.status = "done"
    assert batch_waiting.ready(tmp_path, batch, "i2") == []


def test_a_task_waiting_for_a_parked_item_is_ready_once_no_other_it_waits_for_is_being_built(tmp_path):
    batch = batch_of(tmp_path, ["i1", "i2", "i3"])
    _, second, third = batch.tasks
    amended(tmp_path, third, "i1")
    amended(tmp_path, third, "i2")
    parked = layout.located(tmp_path).backlog / "i1.md"
    parked.write_text(item_text("i1", title="Item i1", status="needs-input"))
    assert batch_waiting.ready(tmp_path, batch, "i1") == []
    second.status = "done"
    assert batch_waiting.ready(tmp_path, batch, "i1") == [third]


def test_a_task_an_agent_has_waits_for_nothing(tmp_path):
    batch = batch_of(tmp_path, ["i1", "i2", "i3"])
    first, second, third = batch.tasks
    first.status = "done"
    amended(tmp_path, second, "i1", waits=False)     # still being built when i1 was amended
    amended(tmp_path, third, "i1")
    assert batch_waiting.ready(tmp_path, batch, "i1") == [third]
    commit_on(tmp_path, third.branch, "src/i3.txt", "repaired\n", "repaired\n\nItem: i3")
    assert batch_waiting.ready(tmp_path, batch, "i1") == []
