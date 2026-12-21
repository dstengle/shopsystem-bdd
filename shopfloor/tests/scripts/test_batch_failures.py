"""The test failures a batch keeps (b1196, batch_failures): the first line of an error read of pytest's output, the
later pass of each told by real runs of the pytest plugin, whole or in xdist workers, what a pass adds to the file, and
each bounded context of a repository its own."""
import subprocess
from types import SimpleNamespace

import batch_failures
import batch_tasks
import pytest
from plumbing import layout
from plumbing.shop_files import Refused

TEST = "tests/test_x.py::test_a"
OF = ("batch-1", "finish")


def git(repo, *args):
    return subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@ex.com", *args], cwd=repo, check=True,
                          capture_output=True, text=True).stdout.strip()


def commit(repo):
    git(repo, "commit", "-q", "--allow-empty", "-m", "c")
    return git(repo, "rev-parse", "HEAD")


@pytest.fixture
def repo(tmp_path):
    git(tmp_path, "init", "-q", "-b", "main")
    commit(tmp_path)
    return tmp_path


def broke(out="FAILED %s - boom\n" % TEST):
    return SimpleNamespace(returncode=1, stdout=out, stderr="")


def passes(repo, args=(TEST,), out="1 passed\n", code=0):
    """A run of `args` that holds, told by no plugin."""
    batch_failures.watched(repo, repo, lambda args, env: ("pytest", SimpleNamespace(
        returncode=code, stdout=out, stderr="")))(list(args))


def later(repo):
    return [row["later pass"] for row in batch_failures.listed(repo)]


def test_the_error_line_is_the_first_of_the_test_s_own_section():
    out = ("___ test_b ___\nE   ValueError: other\n___ test_a ___\n\n>   assert x\nE   AssertionError: mine\nE   more\n"
           "=== short test summary info ===\nFAILED %s - Asser...\n" % TEST)
    assert batch_failures.error_line(out, TEST) == "AssertionError: mine"


def test_two_sections_of_one_name_are_told_apart_by_the_summary():
    out = ("___ test_a ___\nE   one\n___ test_a ___\nE   two\n=== short test summary info ===\n"
           "FAILED tests/test_w.py::test_a - one\nFAILED %s@group - two\n" % TEST)
    assert batch_failures.error_line(out, TEST) == "two"


def test_a_test_with_no_section_and_no_message_gives_its_summary_line():
    assert batch_failures.error_line("FAILED %s\n" % TEST, TEST) == "FAILED %s" % TEST


def test_a_pass_on_another_commit_then_on_its_own_and_never_back(repo):
    first = git(repo, "rev-parse", "HEAD")
    batch_failures.keep(repo, repo, OF, broke())
    commit(repo)
    passes(repo)
    assert later(repo) == ["another commit"]
    git(repo, "checkout", "-q", first)
    passes(repo)
    assert later(repo) == ["same commit"]
    size = batch_failures.path(repo).stat().st_size
    passes(repo)
    commit(repo)
    passes(repo)
    assert later(repo) == ["same commit"] and batch_failures.path(repo).stat().st_size == size


def test_a_failure_after_a_pass_has_no_later_pass(repo):
    batch_failures.keep(repo, repo, OF, broke())
    passes(repo)
    batch_failures.keep(repo, repo, ("batch-2", "submit"), broke())
    assert later(repo) == ["same commit", "no commit"]


def test_a_run_that_does_not_hold_or_of_other_tests_tells_no_pass(repo):
    batch_failures.keep(repo, repo, OF, broke())
    passes(repo, out="FAILED %s - boom\n" % TEST, code=1)
    passes(repo, args=["tests/test_x.py::test_other"])
    passes(repo, args=[])
    assert later(repo) == ["no commit"]


def test_a_run_of_no_batch_or_one_naming_no_test_keeps_nothing(repo):
    batch_failures.keep(repo, repo, None, broke())
    batch_failures.keep(repo, repo, OF, broke("usage error\n"))
    assert batch_failures.listed(repo) == [] and batch_failures.said([]) == "no test failure is kept"


def test_a_context_reads_its_own_failures_and_passes_over_a_line_that_does_not_read(repo):
    one, two = repo / "one", repo / "two"
    one.mkdir()
    two.mkdir()
    batch_failures.keep(one, one, OF, broke())
    with open(batch_failures.path(one), "a", encoding="utf-8") as out:
        out.write("not json\n[]\n")
    assert len(batch_failures.listed(one)) == 1 and batch_failures.listed(two) == []


@pytest.mark.parametrize("workers", ["", " -n 2 --dist loadgroup"])
def test_a_whole_run_tells_which_tests_passed(repo, workers, monkeypatch):
    """A whole run that fails for another test still tells the pass of a kept failure, in one process or in workers."""
    monkeypatch.delenv("PYTEST_XDIST_WORKER", raising=False)
    monkeypatch.delenv("PYTHONPATH", raising=False)     # the plugin of these scripts, not of a `shop` that runs the suite
    lay = layout.default(repo)
    lay.shop.mkdir()
    lay.delivery.write_text("[batch]\ntests = 'python3 -m pytest -q -p work_items -p no:cacheprovider --confcutdir .%s'\n"
                            % workers)
    lay.tests.mkdir()
    test = lay.tests / "test_x.py"
    group = "import pytest\n\n\n@pytest.mark.xdist_group('g')\ndef test_a():\n    assert %s, 'boom'\n"
    test.write_text(group % "False")
    with pytest.raises(Refused):
        batch_tasks.tests_pass(repo, repo, "work batch done", of=OF)
    test.write_text(group % "True" + "\n\ndef test_b():\n    assert False, 'bang'\n")
    commit(repo)
    with pytest.raises(Refused):
        batch_tasks.tests_pass(repo, repo, "work batch done", of=OF)
    assert [(r["test"], r["error line"], r["later pass"]) for r in batch_failures.listed(repo)] == [
        (TEST, "AssertionError: boom", "another commit"),
        ("tests/test_x.py::test_b", "AssertionError: bang", "no commit")]
