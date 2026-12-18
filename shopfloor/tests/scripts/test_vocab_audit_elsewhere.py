"""`shop features vocab --check --root <folder>` on a context folder that is not the running plugin's (i1440): the
batch brief's audit command, the base checkout's script run on a task's worktree. Its spec and tests, every handler
file among them, and a few of its features are copied into a temporary folder and the audit run there completes, each
handler file finding its sibling handlers under the names `vocab.load_handlers` gives the copy's files, not the running
plugin's (no KeyError). The handler files are loaded whatever features there are; that every feature's every step has
its handler is test_bound's (i1735)."""
import shutil

import shop_run
from plumbing import layout, plugin_home

EVERY = 8     # one feature in so many, by name, is copied


def test_the_audit_runs_on_a_context_folder_elsewhere(tmp_path):
    here = layout.located(plugin_home.PLACE)
    copy = tmp_path / "elsewhere"
    ignored = shutil.ignore_patterns("__pycache__", ".pytest_cache")
    for folder in (here.spec, here.tests):
        shutil.copytree(folder, copy / here.relative(folder), ignore=ignored)
    (copy / here.relative(here.features)).mkdir(parents=True)
    features = sorted(here.features.glob("*.feature"))[::EVERY]
    assert len(features) > 1
    for path in features:
        shutil.copy2(path, copy / here.relative(path))
    if (here.folder / layout.FILE).is_file():
        shutil.copy2(here.folder / layout.FILE, copy / layout.FILE)
    done = shop_run.run("shop", "features", "vocab", "--check", "--root", copy, cwd=tmp_path, timeout=600)
    shown = done.stdout + done.stderr
    assert "KeyError" not in shown, shown[-3000:]
    assert done.returncode == 0 and done.outcome == "passed", shown[-3000:]
