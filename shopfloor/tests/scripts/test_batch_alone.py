"""batch_alone (reviews r51-r54, i1847): a context check's own command run again with only the tests that broke, whatever
paths it names, in one process and in xdist workers, and the environment a test's own pytest is started in; and
batch_watched's refusal of a check of which one broken test succeeds alone and another does not."""
import sys

import backlog_testing  # noqa: F401  (the scripts directory on the path)
import batch_alone
import batch_command
import batch_rerun
import batch_watched
import pytest

TESTS = """import os

import pytest


@pytest.mark.xdist_group("g")
@pytest.mark.parametrize("v", ["a b", "c"])
def test_beside_none(request, v):
    print("ran", request.node.name)
    assert not any("test_beside[" in i.nodeid for i in request.session.items)


@pytest.mark.parametrize("v", [1])
def test_beside(v):
    assert "SHOPSYSTEM_ALONE" not in os.environ


def test_env():
    assert (os.environ.get("SHOPSYSTEM_ALONE"), os.environ.get("PYTEST_ADDOPTS")) == (None, "-q"), "env"
    assert os.environ.get("SHOPSYSTEM_FIXED"), "broke"
"""


def run(folder, ids=None, *more, **given):
    """The run of the folder's test file, named by its path; with `ids`, of them alone."""
    words = [sys.executable, "-m", "pytest", "-p", "no:cacheprovider", "--confcutdir", ".", *more, "checks/test_a.py"]
    env = {**batch_command.environment({"PYTEST_ADDOPTS": "-q"}), **given}
    for name in ("PYTEST_XDIST_WORKER", "PYTEST_XDIST_WORKER_COUNT", "PYTEST_PLUGINS"):
        env.pop(name, None)
    return batch_command.run(words, folder, env if ids is None else batch_alone.environment(env, ids))


@pytest.fixture
def folder(tmp_path):
    """A context folder below its pytest root, which holds a settings file of pytest's own."""
    (tmp_path / "pytest.ini").write_text("[pytest]\nmarkers =\n    xdist_group: a group\n")
    (tmp_path / "ctx" / "checks").mkdir(parents=True)
    (tmp_path / "ctx" / "checks" / "test_a.py").write_text(TESTS)
    return tmp_path / "ctx"


@pytest.mark.parametrize("more", ((), ("-n", "2", "--dist", "loadgroup")))
def test_only_the_tests_that_broke_run_again_though_the_command_names_their_file(folder, more):
    whole = run(folder, None, *more)
    ids = batch_rerun.failed(whole.stdout)
    beside = ["test_beside_none[a b]", "test_beside_none[c]"]
    assert {i.rpartition("::")[2] for i in ids} == {*beside, "test_env"}, whole.stdout
    alone = run(folder, [i for i in ids if not i.endswith("test_env")], *more)
    assert alone.returncode == 0 and "2 passed" in alone.stdout, alone.stdout + alone.stderr


def test_a_test_run_alone_starts_a_pytest_of_its_own_in_the_environment_given(folder):
    ids = [i for i in batch_rerun.failed(run(folder).stdout) if i.endswith("test_env")]
    alone = run(folder, ids, SHOPSYSTEM_FIXED="1")
    assert alone.returncode == 0 and "1 passed" in alone.stdout, alone.stdout + alone.stderr


def test_a_check_of_which_one_test_fails_alone_too_is_refused_naming_that_test_alone(folder, monkeypatch):
    whole = run(folder)
    again = run(folder, batch_rerun.failed(whole.stdout))
    monkeypatch.setattr(batch_watched, "checks", lambda *_: [("two", folder, {"watches": ["a"], "tests": "t"})])
    monkeypatch.setattr(batch_watched, "_changed", lambda *_: ["a"])
    monkeypatch.setattr(batch_watched, "_run", lambda *_: ("t", whole, again, "ctx/"))
    batch = type("Batch", (), {"name": "batch-1", "base": "main"})
    (found,), alone = batch_watched._broken(folder, folder, batch, "review")
    (group,), names = batch_watched.groups(found[2]), found[3]
    assert [n.rpartition("::")[2] for n in names] == ["test_env"] and group["test"] == names and alone == []
    assert len(group["failure"]) == 1 and "broke" in group["failure"][0]
    assert "succeeded alone: " in found[1] and "test_beside_none[c]" in found[1].split("succeeded alone: ")[1]
