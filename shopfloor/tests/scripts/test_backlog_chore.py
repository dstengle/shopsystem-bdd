"""`work chore` (b316): an item's `## Chore` written and replaced, a path under spec/, features/ or .shop/ or outside
the repository refused, the paths a chore covers, and its check run."""
import backlog_chore
import backlog_items
from backlog_testing import SCRIPTS, git, state, work, write_item


def test_chore_written_then_replaced_and_committed(ready_repo):
    write_item(ready_repo, "b1", status="shaped")
    done = work(ready_repo, "chore", "b1", "--file", "scripts/a.py", "--file", "docs/", "--check", "true")
    assert done.returncode == 0, done.stderr
    item = backlog_items.find(ready_repo, "b1")
    assert backlog_chore.read(item) == backlog_chore.Chore(("scripts/a.py", "docs/"), "true")
    assert git(ready_repo, "show", "--name-only", "--format=", "HEAD").split() == [".shop/backlog/b1.md"]
    assert work(ready_repo, "chore", "b1", "--file", "README.md", "--check", "false").returncode == 0
    assert backlog_chore.read(backlog_items.find(ready_repo, "b1")) == backlog_chore.Chore(("README.md",), "false")


def test_owned_or_outside_paths_refused(ready_repo):
    write_item(ready_repo, "b1", status="shaped")
    before = state(ready_repo)
    for path in ("spec/index.md", "features/x.feature", ".shop/backlog/b2.md", "../elsewhere", "/etc/passwd"):
        done = work(ready_repo, "chore", "b1", "--file", path, "--check", "true")
        assert done.returncode == 1 and path in done.stderr, (path, done.stderr)
    assert state(ready_repo) == before


def test_in_batch_item_refused(ready_repo):
    write_item(ready_repo, "b1", status="in-batch")
    before = state(ready_repo)
    done = work(ready_repo, "chore", "b1", "--file", "scripts/a.py", "--check", "true")
    assert done.returncode == 1 and "in-batch" in done.stderr, done.stderr
    assert state(ready_repo) == before


def test_covers_files_and_directories():
    chore = backlog_chore.Chore(("scripts/a.py", "docs/"), "true")
    assert backlog_chore.outside(chore, ["scripts/a.py", "docs/x/y.md", "scripts/b.py", "docsx.md"]) == [
        "scripts/b.py", "docsx.md"]


def test_check_run_in_the_tree(tmp_path):
    (tmp_path / "f").write_text("x")
    assert backlog_chore.run(backlog_chore.Chore(("f",), "test -f f"), tmp_path)[0] == 0
    assert backlog_chore.run(backlog_chore.Chore(("f",), "test -f g"), tmp_path)[0] == 1


def test_check_finds_the_plugin_scripts_with_the_trees_python(tmp_path, monkeypatch):
    monkeypatch.delenv("PYTHONPATH", raising=False)
    check = "python3 -c 'import sys, work_items; print(sys.executable)'"
    code, out = backlog_chore.run(backlog_chore.Chore(("f",), check), tmp_path)
    assert code == 0, out
    venv = tmp_path / ".venv" / "bin"
    venv.mkdir(parents=True)
    (venv / "python").write_text("#!/bin/sh\necho venv-python \"$@\"\n")
    (venv / "python").chmod(0o755)
    code, out = backlog_chore.run(backlog_chore.Chore(("f",), check), tmp_path)
    assert code == 0 and out.startswith("venv-python -c"), out


def test_check_falls_back_to_the_checkout_venv(tmp_path):
    root, tree = tmp_path / "root", tmp_path / "tree"
    tree.mkdir()
    venv = root / ".venv" / "bin"
    venv.mkdir(parents=True)
    (venv / "python").write_text("#!/bin/sh\necho checkout-venv-python \"$@\"\n")
    (venv / "python").chmod(0o755)
    chore = backlog_chore.Chore(("f",), "python3 -c 'print(1)'")
    code, out = backlog_chore.run(chore, tree, root=root)
    assert code == 0 and out.startswith("checkout-venv-python -c"), out


def test_check_names_the_checkout_venv_after_a_variable(tmp_path, monkeypatch):
    """b940: a leading variable and a `.venv` path the tree does not hold, the rest of the line left to the shell."""
    monkeypatch.delenv("PYTHONPATH", raising=False)
    root, tree = tmp_path / "root", tmp_path / "tree"
    tree.mkdir()
    venv = root / "venv" / "bin"
    venv.mkdir(parents=True)
    (venv / "python").write_text("#!/bin/sh\necho \"$SHELF\" \"$PYTHONPATH\" \"$@\"\n")
    (venv / "python").chmod(0o755)
    for program in ("python3", "venv/bin/python"):
        chore = backlog_chore.Chore(("f",), "SHELF='top shelf' PYTHONPATH=lib %s -m x | cat" % program)
        code, out = backlog_chore.run(chore, tree, root=root)
        assert code == 0 and out == "top shelf lib:%s -m x" % SCRIPTS, out
    code, out = backlog_chore.run(backlog_chore.Chore(("f",), ".venv/bin/python -c pass"), tree, root=root)
    assert code != 0 and ".venv/bin/python" in out and "Traceback" not in out, out
