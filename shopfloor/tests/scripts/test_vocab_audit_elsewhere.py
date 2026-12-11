"""`shop features vocab --check --root <folder>` on a context folder that is not the running plugin's (i1440): the
batch brief's audit command, the base checkout's script run on a task's worktree. Its spec, features and tests are
copied into a temporary folder and the audit run there completes, each handler file finding its sibling handlers
under the names `vocab.load_handlers` gives the copy's files, not the running plugin's (no KeyError)."""
import shutil
import subprocess
import sys

from plumbing import layout, plugin_home


def test_the_audit_runs_on_a_context_folder_elsewhere(tmp_path):
    here = layout.located(plugin_home.PLACE)
    copy = tmp_path / "elsewhere"
    ignored = shutil.ignore_patterns("__pycache__", ".pytest_cache")
    for folder in (here.spec, here.features, here.tests):
        shutil.copytree(folder, copy / here.relative(folder), ignore=ignored)
    if (here.folder / layout.FILE).is_file():
        shutil.copy2(here.folder / layout.FILE, copy / layout.FILE)
    done = subprocess.run([sys.executable, str(plugin_home.script("shop")), "features", "vocab", "--check",
                           "--root", str(copy)], capture_output=True, text=True, cwd=tmp_path, timeout=600)
    shown = done.stdout + done.stderr
    assert "KeyError" not in shown, shown[-3000:]
    assert done.returncode == 0 and "outcome: passed" in shown, shown[-3000:]
