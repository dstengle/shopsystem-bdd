"""batch_broken (b696, batches r149): the task a batch's refused submit is to be fixed by, the task whose item's
scenario a failed test of the kept whole-suite run is, else none (b703); in whose own workspace a failed test fails,
run there alone (i1560, r460); and whether a fix of it exists (b713)."""
import subprocess
from types import SimpleNamespace

import batch_broken
import batch_rerun
import batch_tasks
import pytest
from batch_plan import Batch, Task
from plumbing.shop_files import Refused

FEATURE = """Feature: work queue

  @g4 @r5
  Scenario: Shelving a note
    Given a note n1

  @g5 @r6
  Scenario: The item's own line, 2nd
    Given a note n1
"""


def batch():
    tasks = [Task("t%d" % k, "b%d" % k, "done", "batch-1-b%d" % k) for k in (1, 2)]
    return Batch("batch-1", "batch/x/batch-1", "building", "main", "abc", "batch-1", None, tasks)


def test_a_scenario_is_its_test_function():
    assert batch_broken.test_name("The item's own line, 2nd") == "test_the_items_own_line_2nd"
    assert batch_broken.scenarios(FEATURE, "r6") == ["The item's own line, 2nd"]
    assert batch_broken.scenarios(FEATURE, "r7") == []


def picked(monkeypatch, failed, scenarios=None):
    b = batch()
    monkeypatch.setattr(batch_broken, "failed", lambda root, batch: failed)
    monkeypatch.setattr(batch_broken, "_ids", lambda root, task: ["work-queue#r%d" % (4 + int(task.task[1]))])
    monkeypatch.setattr(batch_broken, "_scenario_tests", lambda root, batch, ids: (scenarios or {}).get(ids[0], set()))
    found = batch_broken.task_of("root", b, b.tasks)
    return found.task if found else None


def test_the_task_of_the_item_whose_scenario_broke(monkeypatch):
    test = "tests/scenarios/test_work_queue.py::test_the_items_own_line_2nd"
    scenarios = {"work-queue#r6": {("tests/scenarios/test_work_queue.py", "test_the_items_own_line_2nd")}}
    assert picked(monkeypatch, [test + "[x]"], scenarios) == "t2"


def test_else_none_though_a_change_reaches_the_test_and_none_with_nothing_kept(monkeypatch):
    """i1560: a test in the file of an item's own capability, which its task's change reaches, is none of the item's
    scenarios, so it picks no task: whose change breaks it is told by running it (`try_alone`)."""
    assert picked(monkeypatch, ["tests/scenarios/test_work_queue.py::test_y"]) is None
    assert picked(monkeypatch, ["tests/scripts/test_x.py::test_y"]) is None
    assert picked(monkeypatch, []) is None


def test_an_item_s_scenarios_are_read_on_its_task_s_branch(monkeypatch, tmp_path):
    """The batch's branch, put back by a refused submit, holds no item's scenarios; the task's own does."""
    asked = []
    monkeypatch.setattr(batch_broken, "failed", lambda root, batch: ["a.py::test_x"])
    monkeypatch.setattr(batch_broken, "_ids", lambda root, task: [])
    monkeypatch.setattr(batch_broken, "_scenario_tests", lambda root, branch, ids: asked.append(branch) or set())
    b = batch()
    assert batch_broken.tasks_of(tmp_path, b, b.tasks) == [] and asked == ["batch-1-b1", "batch-1-b2"]


ONE, TWO = "tests/test_one.py::test_one", "tests/test_two.py::test_two"


@pytest.fixture
def tried(monkeypatch, tmp_path):
    """Each task's workspace as `tmp_path/<task>`, its tests run by `runs`: {task: {ids run: what pytest said}}, else
    the tests pass; gives the runs made."""
    _git(tmp_path, "init", "-q", "-b", "main")
    made, runs = [], {}

    def run(_root, tree, strict, workspace, args):
        made.append((tree.name, tuple(args)))
        said = runs.get(tree.name, {}).get(tuple(args))
        assert workspace == tree and strict is False
        return "pytest", subprocess.CompletedProcess(args, 1 if said else 0, said or "", "")
    monkeypatch.setattr(batch_tasks, "tree_of", lambda root, _b, task: tmp_path / task.task)
    monkeypatch.setattr(batch_tasks, "run_tests", run)
    monkeypatch.setattr(batch_broken, "tree_for", lambda *_: False)
    return SimpleNamespace(root=tmp_path, made=made, runs=runs)


def test_the_failed_tests_are_run_alone_in_each_task_s_workspace(tried):
    b = batch()
    tried.runs["t2"] = {(ONE, TWO): "FAILED %s - assert 0\nERROR tests/test_two.py\n" % ONE}
    batch_broken.try_alone(tried.root, b, b.tasks, [ONE, TWO], "x")
    assert tried.made == [("t1", (ONE, TWO)), ("t2", (ONE, TWO))]       # those alone, never the whole suite
    assert batch_broken.alone(tried.root, b) == {"t2": [ONE, TWO]}      # a file that breaks as it is collected too
    tried.runs.clear()
    batch_broken.try_alone(tried.root, b, b.tasks, [ONE, TWO], "x")
    assert batch_broken.alone(tried.root, b) == {}


def test_a_test_a_branch_does_not_hold_hides_no_other_s_failure(tried):
    b = batch()
    missing = "ERROR: not found: %s\n" % TWO
    tried.runs["t1"] = {(ONE, TWO): missing, (TWO,): missing, (ONE,): "FAILED %s - assert 0\n" % ONE}
    batch_broken.try_alone(tried.root, b, b.tasks, [ONE, TWO], "x")
    assert batch_broken.alone(tried.root, b) == {"t1": [ONE]}


def test_a_workspace_made_for_the_run_is_removed_and_one_that_cannot_be_made_tells_nothing(tried, monkeypatch):
    removed = []

    def made(_root, tree, *_):
        if tree.name == "t1":
            raise Refused("in the way")
        return True
    monkeypatch.setattr(batch_broken, "tree_for", made)
    monkeypatch.setattr(batch_broken, "remove_tree", lambda _root, tree: removed.append(tree.name))
    b = batch()
    tried.runs["t2"] = {(ONE,): "FAILED %s\n" % ONE}
    batch_broken.try_alone(tried.root, b, b.tasks, [ONE], "x")
    assert removed == ["t2"] and tried.made == [("t2", (ONE,))] and batch_broken.alone(tried.root, b) == {"t2": [ONE]}


def _git(repo, *args):
    subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True)


def test_a_commit_on_a_task_branch_since_the_submit_is_a_fix(tmp_path):
    """A fix (b713): with the failed run kept, a task branch that moved past its head at the submit."""
    _git(tmp_path, "init", "-q", "-b", "main")
    _git(tmp_path, "-c", "user.name=t", "-c", "user.email=t@x", "commit", "-q", "--allow-empty", "-m", "base")
    b = batch()
    for task in b.tasks:
        _git(tmp_path, "branch", task.branch)
    batch_broken.submitted(tmp_path, b, b.tasks)
    assert not batch_broken.fixed(tmp_path, b, b.tasks)        # no failed run kept
    batch_rerun.keep(tmp_path, b.name, ["tests/scripts/test_x.py::test_y"])
    assert not batch_broken.fixed(tmp_path, b, b.tasks)        # no commit since the submit
    _git(tmp_path, "checkout", "-q", "batch-1-b2")
    _git(tmp_path, "-c", "user.name=t", "-c", "user.email=t@x", "commit", "-q", "--allow-empty", "-m", "fix")
    assert batch_broken.fixed(tmp_path, b, b.tasks)
