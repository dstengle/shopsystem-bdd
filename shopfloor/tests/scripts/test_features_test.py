"""`shop features test` (i1341, batches r297): pytest run by the interpreter that runs `shop`, with the plugin's pytest
plugin loaded and the plugin's scripts on PYTHONPATH, every argument after `test` pytest's, its exit pytest's."""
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


def test_a_failing_run_exits_as_pytest_does(tmp_path):
    (tmp_path / "test_probe.py").write_text("def test_fails():\n    assert False\n", encoding="utf-8")
    done = _run(tmp_path, "-q", "-p", "no:cacheprovider", "test_probe.py")
    assert done.returncode == 1, (done.stdout, done.stderr)
