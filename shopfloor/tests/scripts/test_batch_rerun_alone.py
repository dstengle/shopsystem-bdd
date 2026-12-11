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
    def run_tests(*_, args=(), **__):
        calls.append(list(args))
        code, out = answers.pop(0)
        return "pytest", done(code, out)
    monkeypatch.setattr(batch_tasks, "run_tests", run_tests)
    with pytest.raises(Refused):
        batch_tasks.tests_pass(repo, repo, "work batch review", key="batch-1", alone=True)
    assert calls == [["tests/x.py::test_a", "tests/x.py::test_b"]]
    assert batch_rerun.kept(repo, "batch-1") == ["tests/x.py::test_a", "tests/x.py::test_b"]


def test_a_run_alone_that_fails_names_each_broken_alone_its_failure_and_each_that_succeeded_alone():
    """reviews r30: of the whole run's test_a and test_b, test_a fails alone too: it is named with its failure in the
    run alone, test_b as succeeded alone."""
    again = done(1, "___ test_a ___\nE   assert False, 'alone too'\n=== short test summary info ===\n"
                    "FAILED tests/x.py::test_a - alone too\n")
    names, said = batch_rerun.breaking_alone(done(1, FAILED), again)
    assert names == ["scenario:tests/x.py::test_a", "failure:E   assert False, 'alone too'",
                     "alone:tests/x.py::test_b"]
    assert said == ("\n\nsucceeded alone: tests/x.py::test_b\n\nfailure of tests/x.py::test_a:\n"
                    "E   assert False, 'alone too'")


def test_a_run_alone_that_runs_none_names_each_with_its_failure_in_the_whole_run():
    """reviews r33 (i1421): a run alone that names no failed test and does not hold ran none of them; each is named
    with its failure in the whole run, none as succeeded alone."""
    names, said = batch_rerun.breaking_alone(done(1, FAILED), done(4, "usage error\n"))
    assert names == ["scenario:tests/x.py::test_a", "scenario:tests/x.py::test_b",
                     "failure:FAILED tests/x.py::test_a - boom", "failure:FAILED tests/x.py::test_b"]
    assert said.startswith("\n\nnot run alone: tests/x.py::test_a, tests/x.py::test_b\n\nfailure of tests/x.py::test_a:")
    assert "succeeded alone" not in said


def test_a_parallel_runs_ids_are_run_alone_by_the_id_collected(repo):
    """reviews r31, r32 (i1421): xdist by group prints `<id>@<group>`; the run alone is given the id collected, and
    a failure is read off its section under that id."""
    out = ("___ test_a ___\nE   assert False, 'grouped'\n=== short test summary info ===\n"
           "FAILED tests/x.py::test_a@live_logic - grouped\nFAILED tests/x.py::test_b[p@q]\n")
    assert batch_rerun.failed(out) == ["tests/x.py::test_a", "tests/x.py::test_b[p@q]"]
    assert batch_rerun.failure(out, "tests/x.py::test_a") == "E   assert False, 'grouped'"
    calls = []
    assert batch_rerun.alone(repo, "batch-1", runner(0, calls), done(1, out)) == [
        "tests/x.py::test_a", "tests/x.py::test_b[p@q]"]
    assert calls == [["tests/x.py::test_a", "tests/x.py::test_b[p@q]"]]


def test_tried_alone_gives_the_run_alone_that_failed(repo):
    calls = []
    assert batch_rerun.tried_alone(repo, "batch-1", runner(1, calls), done(1, FAILED))[1].returncode == 1
    assert batch_rerun.tried_alone(repo, "batch-1", runner(0, calls), done(1, FAILED))[1] is None
