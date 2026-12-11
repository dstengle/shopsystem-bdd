"""shop tools check and size take the context folder as `--root` (i1424): an implementer whose grants forbid cd runs
`shop tools check --base <c> --root <worktree>` and `shop tools size --limit 300 --root <worktree>` from any folder,
and each reads that context folder, running git and the analysis tools from it."""
import os
import subprocess
import sys

import pytest
import shop_run
from plumbing import layout, plugin_home

SCRIPT = plugin_home.script("tools")


def git(folder, *args):
    subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", *args], cwd=folder, check=True,
                   capture_output=True)


@pytest.fixture
def places(tmp_path):
    """(a context folder in a repository of its own, with one commit and a change after it; a folder outside it)."""
    repo, elsewhere = tmp_path.resolve() / "repo", tmp_path.resolve() / "elsewhere"
    elsewhere.mkdir()
    index = layout.default(repo).index
    index.parent.mkdir(parents=True)
    index.write_text("# index\n")
    (repo / "app.py").write_text("x = 1\n")
    git(repo, "init", "-q", "-b", "main")
    git(repo, "add", "-A")
    git(repo, "commit", "-q", "-m", "start")
    (repo / "app.py").write_text("import os\nx = 2\n" + "y = 3\n" * 4)
    (repo / "long.py").write_text("z = 1\n" * 5)
    git(repo, "add", "-A")
    git(repo, "commit", "-q", "-m", "a change")
    return repo, elsewhere


def env():
    return {k: v for k, v in os.environ.items() if k != "VIRTUAL_ENV"}


def test_check_reads_the_context_folder_root_names(places):
    repo, elsewhere = places
    done = shop_run.run(SCRIPT, "check", "--base", "HEAD~1", "--root", str(repo), "--python", sys.executable,
                        cwd=elsewhere, env=env())
    out = done.stdout + done.stderr
    assert "== layout ==" in done.stdout and "== ruff ==" in done.stdout, out
    if "missing:" not in done.stdout:     # ruff present: it ran over the changed files of the repository
        assert "F401" in done.stdout and "app.py" in done.stdout, out
    assert "no analysis tools are known" not in out, out
    assert "not a git repository" not in out, out


def test_check_with_root_before_the_command(places):
    repo, elsewhere = places
    done = shop_run.run(SCRIPT, "--root", str(repo), "check", "--base", "HEAD~1", "--python", sys.executable,
                        cwd=elsewhere, env=env())
    assert "== ruff ==" in done.stdout and "no analysis tools are known" not in done.stdout + done.stderr, \
        done.stdout + done.stderr


def test_check_of_paths_given_reads_them_from_the_current_folder(places):
    repo, elsewhere = places
    done = shop_run.run(SCRIPT, "check", os.path.relpath(repo / "app.py", elsewhere), "--root", str(repo),
                        "--python", sys.executable, cwd=elsewhere, env=env())
    out = done.stdout + done.stderr
    assert "== ruff ==" in done.stdout and "No such file" not in out and "E902" not in out, out


def test_size_lists_the_tracked_files_of_the_context_folder_root_names(places):
    repo, elsewhere = places
    done = shop_run.run(SCRIPT, "size", "--limit", "5", "--root", str(repo), cwd=elsewhere, env=env())
    assert done.stdout.split("\n")[0] == "app.py 6", done.stdout + done.stderr
    assert "long.py" not in done.stdout and done.returncode == 1, done.stdout + done.stderr
    clean = shop_run.run(SCRIPT, "size", "--limit", "300", "--root", str(repo), cwd=elsewhere, env=env())
    assert clean.stdout == "" and clean.returncode == 0, clean.stdout + clean.stderr


def test_the_default_root_is_the_context_folder_of_the_current_one(places):
    repo, _elsewhere = places
    done = shop_run.run(SCRIPT, "size", "--limit", "5", cwd=repo, env=env())
    assert done.stdout.split("\n")[0] == "app.py 6", done.stdout + done.stderr
