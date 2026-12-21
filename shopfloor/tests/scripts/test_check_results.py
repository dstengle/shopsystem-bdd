"""check_results (b1198): the results a commit keeps, taken for that commit in a worktree with no uncommitted change alone;
a feature that differs never kept; the verdicts of a submit's whole test run, in one process and in xdist workers, told
with the tests it left out; and the check that takes them, run once the submit's tests have ended."""
import threading
import time
from types import SimpleNamespace

import batch_brief
import batch_check_runs
import batch_tasks
import check_results
import pytest
import shop_run
import toolchain
from backlog_testing import git
from plumbing import layout

FEATURE = "work-queue"
TESTS = ("import pytest\n\n\ndef test_a():\n    pass\n\n\nclass TestB:\n    def test_b(self):\n        pass\n\n    %s\n"
         "    def test_c(self):\n        pass\n")
SKIPPED = "@pytest.mark.skip"
LEFT_OUT = "@pytest.mark.slow"


def commit(repo):
    git(repo, "add", "-A")
    git(repo, "commit", "-q", "--allow-empty", "-m", "c")
    return check_results.head(repo)


def test_the_head_is_none_while_a_change_is_uncommitted_or_with_no_commit(backlog_repo, tmp_path_factory):
    assert commit(backlog_repo) == git(backlog_repo, "rev-parse", "HEAD").strip()
    (backlog_repo / "new.txt").write_text("untracked\n")
    assert check_results.head(backlog_repo) is None
    bare = tmp_path_factory.mktemp("none")
    assert check_results.head(bare) is None
    git(bare, "init", "-q")
    assert check_results.head(bare) is None


def test_only_the_last_commits_kept_stay(backlog_repo):
    for n in range(check_results.COMMITS + 3):
        check_results.keep_tests(backlog_repo, "c%02d" % n, ["t"], [])
    assert len(list(check_results.folder(backlog_repo, "c00").parents[1].iterdir())) == check_results.COMMITS


def test_an_entry_is_passed_when_every_test_of_it_was(backlog_repo):
    check_results.keep_tests(backlog_repo, "c", ["t.py::test_a[1]", "t.py::test_ab", "u.py::C::test_x"], ["u.py::test_y"])
    entries = ["t.py", "t.py::test_a", "t.py::test_ab", "u.py", "u.py::C", "u.py::test_y", "u.py::C::test_z", "v.py"]
    assert check_results.passed(backlog_repo, "c", entries) == ["t.py", "t.py::test_a", "t.py::test_ab", "u.py::C"]
    assert check_results.passed(backlog_repo, "d", entries) == check_results.passed(backlog_repo, None, entries) == []


def audit(repo):
    return shop_run.run("features", "generate", "--check", FEATURE, cwd=repo)


def test_a_feature_that_differs_is_not_kept_and_one_mended_in_a_file_git_ignores_is_audited(ready_repo):
    toolchain.require()
    lay = layout.located(ready_repo)
    assert shop_run.run("features", "generate", FEATURE, cwd=ready_repo).returncode == 0
    feature = lay.feature(FEATURE)
    right = feature.read_text()
    feature.write_text(right + "# edited\n")
    (ready_repo / ".gitignore").write_text("%s\n" % lay.relative(feature))
    git(ready_repo, "rm", "-q", "--cached", "--ignore-unmatch", lay.relative(feature))
    commit(ready_repo)
    for _ in range(2):
        assert audit(ready_repo).stdout.startswith("differs: ")
    feature.write_text(right)       # at the same commit: git sees no change of a file it ignores
    assert "held at commit" not in audit(ready_repo).stdout
    assert "held at commit" in audit(ready_repo).stdout
    feature.write_text(right + "# edited\n")
    assert audit(ready_repo).stdout.startswith("differs: ")


@pytest.mark.parametrize("workers", ["", " -n 2 --dist loadgroup"])
@pytest.mark.parametrize("mark", [SKIPPED, LEFT_OUT])
def test_a_submit_s_run_tells_what_did_not_pass(backlog_repo, workers, mark, monkeypatch):
    monkeypatch.delenv("PYTEST_XDIST_WORKER", raising=False)
    monkeypatch.delenv("PYTHONPATH", raising=False)     # the plugin of these scripts, not of a `shop` that runs the suite
    lay = layout.located(backlog_repo)
    lay.delivery.parent.mkdir(exist_ok=True)
    lay.delivery.write_text("[batch]\ntests = 'python3 -m pytest -q -p work_items -p no:cacheprovider --confcutdir . -m "
                            "\"not slow\"%s'\n" % workers)
    lay.tests.mkdir()
    test = lay.tests / "test_x.py"
    test.write_text(TESTS % mark)
    head, rel = commit(backlog_repo), lay.relative(test)
    entries = [rel, rel + "::test_a", rel + "::TestB", rel + "::TestB::test_b"]
    batch_tasks.tests_pass(backlog_repo, backlog_repo, "work batch done", of=("batch-1", "finish"))
    assert check_results.passed(backlog_repo, head, entries) == []
    batch_tasks.tests_pass(backlog_repo, backlog_repo, "work batch review", of=("batch-1", "submit"))
    assert check_results.passed(backlog_repo, head, entries) == [rel + "::test_a", rel + "::TestB::test_b"]


def beside(tmp_path, monkeypatch, holds):
    """The order in which the block and the checks, one of them the decisions', ran beside each other."""
    order, started = [], threading.Event()
    monkeypatch.setattr(batch_check_runs, "_path", lambda root, batch: tmp_path / "kept.json")
    monkeypatch.setattr(batch_check_runs, "git", lambda *args: SimpleNamespace(stdout="c\n"))
    monkeypatch.setattr(batch_brief.batch_command, "read_check", lambda words, *places: (words, {}))

    def ran(words, place, env):
        order.append(" ".join(words))
        started.set()
        return SimpleNamespace(returncode=0, stdout="", stderr="")
    monkeypatch.setattr(batch_brief.batch_command, "run", ran)

    def runs(root, tree, batch, after=None):
        return [], batch_brief._all(["x/spec decisions --check", "x/features generate --check"], tree, after=after) and {}
    try:
        with batch_check_runs.beside(tmp_path, tmp_path, None, runs):
            assert started.wait(10)
            time.sleep(0.1)
            order.append("tests ended")
            if not holds:
                raise batch_check_runs.Refused("a test failed")
    except batch_check_runs.Refused:
        assert not holds
    return order


def test_the_decisions_check_waits_for_the_tests_beside_it(tmp_path, monkeypatch):
    assert beside(tmp_path, monkeypatch, True) == [
        "x/features generate --check", "tests ended", "x/spec decisions --check"]


def test_the_decisions_check_is_not_run_when_the_tests_did_not_hold(tmp_path, monkeypatch):
    assert beside(tmp_path, monkeypatch, False) == ["x/features generate --check", "tests ended"]
