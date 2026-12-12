"""`shop features test` (i1341, batches r297): pytest run by the interpreter that runs `shop`, with the plugin's pytest
plugin loaded and the plugin's scripts on PYTHONPATH, every argument after `test` pytest's; its outcome is said by
pytest's exit and its own exit is 0 unless pytest itself broke (decision 0156)."""
import os
import subprocess
import sys

from plumbing import plugin_home

PROBE = '''import os, sys

def test_loaded():
    assert "work_items" in sys.modules
    assert %r in os.environ["PYTHONPATH"].split(os.pathsep)
'''


def _run(tmp_path, *args):
    env = {k: v for k, v in os.environ.items() if k not in ("PYTHONPATH", "PYTEST_ADDOPTS")}
    return subprocess.run([sys.executable, str(plugin_home.script("shop")), "features", "test", *args],
                          cwd=tmp_path, env=env, capture_output=True, text=True, timeout=120)


def test_the_scenarios_run_with_the_plugins_pytest_plugin(tmp_path):
    (tmp_path / "test_probe.py").write_text(PROBE % str(plugin_home.SCRIPTS), encoding="utf-8")
    done = _run(tmp_path, "-q", "-p", "no:cacheprovider", "test_probe.py", "-k", "loaded")
    assert done.returncode == 0, (done.stdout, done.stderr)
    assert "1 passed" in done.stdout, done.stdout
    assert done.stderr.splitlines()[-1] == "outcome: passed", done.stderr


def test_a_failing_run_is_a_failed_check_that_exits_0(tmp_path):
    (tmp_path / "test_probe.py").write_text("def test_fails():\n    assert False\n", encoding="utf-8")
    done = _run(tmp_path, "-q", "-p", "no:cacheprovider", "test_probe.py")
    assert done.returncode == 0, (done.stdout, done.stderr)
    assert "1 failed" in done.stdout, done.stdout
    assert done.stderr.splitlines()[-1] == "outcome: failed", done.stderr


def test_a_run_pytest_cannot_make_is_broken(tmp_path):
    done = _run(tmp_path, "-q", "-p", "no:cacheprovider", "--no-such-option")
    assert done.returncode == 1, (done.stdout, done.stderr)
    assert done.stderr.splitlines()[-1] == "outcome: broken", done.stderr


def test_a_root_given_first_is_the_folder_pytest_runs_in(tmp_path):
    """`--root <folder>` runs pytest there, so a relative test path is the folder's (batches r434, i1456)."""
    tree = tmp_path / "tree"
    tree.mkdir()
    (tree / "test_probe.py").write_text("def test_here():\n    pass\n", encoding="utf-8")
    done = _run(tmp_path, "--root", str(tree), "-q", "-p", "no:cacheprovider", "test_probe.py")
    assert done.returncode == 0, (done.stdout, done.stderr)
    assert "1 passed" in done.stdout, done.stdout


def test_a_root_that_names_no_folder_is_broken(tmp_path):
    done = _run(tmp_path, "--root", str(tmp_path / "none"), "-q")
    assert done.returncode == 1, (done.stdout, done.stderr)
    assert done.stderr.splitlines()[-1] == "outcome: broken", done.stderr
