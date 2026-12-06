"""`work batch review` runs a failed whole run's tests again alone once, and goes on when they pass (b1188,
batch_rerun.alone, reviews r23)."""
import subprocess
from types import SimpleNamespace

import batch_rerun
import pytest

FAILED = "FAILED tests/x.py::test_a - boom\nFAILED tests/x.py::test_b\n"


@pytest.fixture
def repo(tmp_path):
    subprocess.run(["git", "init", "-q", "-b", "main", str(tmp_path)], check=True, capture_output=True)
    return tmp_path


def runner(code, calls):
    def run(args):
        calls.append(list(args))
        return "pytest", SimpleNamespace(returncode=code, stdout="", stderr="")
    return run


def done(code, out):
    return SimpleNamespace(returncode=code, stdout=out, stderr="")


def test_failed_tests_that_pass_alone_are_named_and_forgotten(repo):
    batch_rerun.keep(repo, "batch-1", ["tests/x.py::test_a", "tests/x.py::test_b"])
    calls = []
    assert batch_rerun.alone(repo, "batch-1", runner(0, calls), done(1, FAILED)) == [
        "tests/x.py::test_a", "tests/x.py::test_b"]
    assert calls == [["tests/x.py::test_a", "tests/x.py::test_b"]]
    assert batch_rerun.kept(repo, "batch-1") == []


def test_failed_tests_that_fail_alone_again_stay_kept(repo):
    batch_rerun.keep(repo, "batch-1", ["tests/x.py::test_a", "tests/x.py::test_b"])
    calls = []
    assert batch_rerun.alone(repo, "batch-1", runner(1, calls), done(1, FAILED)) == []
    assert calls == [["tests/x.py::test_a", "tests/x.py::test_b"]]
    assert batch_rerun.kept(repo, "batch-1") == ["tests/x.py::test_a", "tests/x.py::test_b"]


def test_a_passing_run_or_one_failing_naming_no_test_is_not_run_again(repo):
    calls = []
    assert batch_rerun.alone(repo, "batch-1", runner(0, calls), done(0, "9 passed\n")) == []
    assert batch_rerun.alone(repo, "batch-1", runner(0, calls), done(4, "usage error\n")) == []
    assert calls == []


def test_kept_ids_failing_focused_are_refused_not_run_alone_again(repo, monkeypatch):
    """A resubmit's focused run of kept ids that fail is no whole run: its ids are not run again alone and the review
    is refused (review-1 f1)."""
    import batch_tasks
    from plumbing.shop_files import Refused
    batch_rerun.keep(repo, "batch-1", ["tests/x.py::test_a", "tests/x.py::test_b"])
    calls, answers = [], [(1, FAILED), (0, "2 passed\n"), (0, "9 passed\n")]
    def run_tests(root, tree, strict, workspace, unreached, extra=None, args=()):
        calls.append(list(args))
        code, out = answers.pop(0)
        return "pytest", done(code, out)
    monkeypatch.setattr(batch_tasks, "run_tests", run_tests)
    with pytest.raises(Refused):
        batch_tasks.tests_pass(repo, repo, "work batch review", key="batch-1", alone=True)
    assert calls == [["tests/x.py::test_a", "tests/x.py::test_b"]]
    assert batch_rerun.kept(repo, "batch-1") == ["tests/x.py::test_a", "tests/x.py::test_b"]
