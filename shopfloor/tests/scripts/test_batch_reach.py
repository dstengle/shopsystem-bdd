"""The tests a task's change reaches (b456, batch_reach), and the pytest plugin leaving the others out."""
import os
import subprocess
import sys
from pathlib import Path

import batch_git
import batch_reach
from plumbing import layout

FILES = {
    "spec/capabilities/batches.md": "", "spec/capabilities/review.md": "", "spec/capabilities/items.md": "",
    "features/review.feature": "", "tests/scenarios/test_batches.py": "", "tests/scenarios/test_review.py": "",
    "tests/scenarios/test_items.py": "", "scripts/batch_tasks.py": "", "scripts/spec_lf.py": "",
    "tests/scripts/test_batch_done.py": "", "tests/scripts/test_lf.py": "import spec_lf\n",
    "tests/scripts/test_other.py": "", "tests/scripts/helper_testing.py": "import batch_tasks\n",
    "tests/scripts/test_helped.py": "from helper_testing import x\n",
}


def repo(tmp_path):
    for rel, text in FILES.items():
        (tmp_path / rel).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / rel).write_text(text)
    for args in (("init", "-q", "-b", "main"), ("add", "-A"), ("-c", "user.name=t", "-c", "user.email=t@e",
                                                              "commit", "-q", "-m", "base")):
        batch_git.git(tmp_path, *args)
    return batch_git.git(tmp_path, "rev-parse", "HEAD").stdout.strip()


def change(tmp_path, *paths):
    for rel in paths:
        (tmp_path / rel).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / rel).write_text("changed\n")
    batch_git.git(tmp_path, "add", "-A")
    batch_git.git(tmp_path, "-c", "user.name=t", "-c", "user.email=t@e", "commit", "-q", "-m", "change")
    return batch_git.git(tmp_path, "rev-parse", "HEAD").stdout.strip()


def test_the_items_capability_and_a_touched_feature_are_reached(tmp_path):
    since = repo(tmp_path)
    head = change(tmp_path, "features/review.feature", "src/x.txt")
    left = batch_reach.unreached(batch_git.git, tmp_path, since, head, ["batches#r78"])
    assert "tests/scenarios/test_items.py" in left
    assert not {"tests/scenarios/test_batches.py", "tests/scenarios/test_review.py"} & set(left)


def test_a_touched_module_reaches_its_tests_and_a_helpers(tmp_path):
    since = repo(tmp_path)
    head = change(tmp_path, "scripts/batch_tasks.py")
    left = batch_reach.unreached(batch_git.git, tmp_path, since, head, [])
    assert {"tests/scripts/test_lf.py", "tests/scripts/test_other.py"} <= set(left)
    assert not {"tests/scripts/test_batch_done.py", "tests/scripts/test_helped.py"} & set(left)


def test_a_touched_conftest_reaches_everything(tmp_path):
    since = repo(tmp_path)
    head = change(tmp_path, "tests/scripts/conftest.py")
    assert batch_reach.unreached(batch_git.git, tmp_path, since, head, []) == []


def test_the_plugin_leaves_unreached_tests_out(tmp_path):
    (tmp_path / "test_breaks.py").write_text("def test_breaks():\n    assert False\n")
    (tmp_path / "pytest.ini").write_text("[pytest]\n")
    scripts = str(Path(batch_reach.__file__).parent)
    env = dict(os.environ, PYTHONPATH=scripts, **{batch_reach.ENV: "test_breaks.py"})
    run = [sys.executable, "-m", "pytest", "-q", "-p", "work_items", "-p", "no:cacheprovider", "-n0"]
    done = subprocess.run(run + ["."], cwd=tmp_path, env=env, capture_output=True, text=True)
    assert done.returncode == 0, done.stdout + done.stderr
    env.pop(batch_reach.ENV)
    assert subprocess.run(run + ["."], cwd=tmp_path, env=env, capture_output=True, text=True).returncode == 1


def test_a_module_of_a_package_is_reached_through_a_package(tmp_path):
    repo(tmp_path)
    tests = {"tests/scripts/test_dotted.py": "from plumbing.shop_files import git\n",
             "tests/scripts/test_from.py": "from plumbing import shop_files\n",
             "tests/scripts/test_attr.py": "x = other.shop_files\n"}
    for rel, text in tests.items():
        (tmp_path / rel).write_text(text)
    batch_git.git(tmp_path, "add", "-A")
    batch_git.git(tmp_path, "-c", "user.name=t", "-c", "user.email=t@e", "commit", "-q", "-m", "tests")
    since = batch_git.git(tmp_path, "rev-parse", "HEAD").stdout.strip()
    head = change(tmp_path, "scripts/plumbing/shop_files.py")
    left = batch_reach.unreached(batch_git.git, tmp_path, since, head, [])
    assert not {"tests/scripts/test_dotted.py", "tests/scripts/test_from.py"} & set(left)
    assert "tests/scripts/test_attr.py" in left


def test_a_scenario_handler_or_a_feature_reaches_the_bound_check(tmp_path):
    (tmp_path / "tests/scripts").mkdir(parents=True)
    (tmp_path / "tests/scripts/test_bound.py").write_text("")
    since = repo(tmp_path)
    for path in ("tests/scenarios/x_handlers.py", "features/x.feature"):
        head = change(tmp_path, path)
        left = batch_reach.unreached(batch_git.git, tmp_path, since, head, [])
        since = head
        assert "tests/scripts/test_bound.py" not in left, path
        assert "tests/scripts/test_other.py" in left, path
    head = change(tmp_path, "src/y.txt")
    assert "tests/scripts/test_bound.py" in batch_reach.unreached(batch_git.git, tmp_path, since, head, [])


def test_a_test_that_reads_a_touched_file_is_reached(tmp_path):
    """batches r463 (i1516): a test whose text names a file the change touches reads it, and is reached; a test that
    names only a longer name holding the file's is not."""
    lay = layout.located(tmp_path)
    lay.script_tests.mkdir(parents=True)
    (lay.script_tests / "test_guard.py").write_text("LIMIT = open('src/bounds.txt').read()\n")
    (lay.script_tests / "test_longer.py").write_text("NAME = 'src/old-bounds.txt.bak'\n")
    since = repo(tmp_path)
    head = change(tmp_path, "src/bounds.txt")
    left = batch_reach.unreached(batch_git.git, tmp_path, since, head, [])
    assert lay.relative(lay.script_tests / "test_guard.py") not in left
    assert lay.relative(lay.script_tests / "test_longer.py") in left
    assert batch_reach.reads("see `bounds.txt`.", "src/bounds.txt")
    assert not batch_reach.reads("my_bounds.txt", "src/bounds.txt")
