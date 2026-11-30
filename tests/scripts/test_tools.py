import importlib.util
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile
import unittest
import venv

SCRIPT = pathlib.Path(__file__).resolve().parents[2] / "scripts" / "tools"
HAVE = all(importlib.util.find_spec(name) for name in ("coverage", "pytest_cov", "jedi", "pytest"))

STORE = '''_items = {}


def add(kind, slug):
    item = made(kind, slug)
    _items[item] = kind
    return item


def made(kind, slug):
    return "%s/%s" % (kind, slug)


def forgotten(item):
    if item in _items:
        return _items.pop(item)
    return None


class Shelf:
    def count(self):
        return len(_items)
'''
TESTS = '''from shelf import store
from shelf.store import add as put


def test_an_item_is_added():
    assert store.add("book", "dune") == "book/dune"


def test_an_item_is_put():
    assert put("book", "emma")


def test_the_shelf_counts():
    assert store.Shelf().count() >= 0
'''

class ToolsTest(unittest.TestCase):
    def setUp(self):
        self.tmp = pathlib.Path(tempfile.mkdtemp()).resolve()
        self.addCleanup(shutil.rmtree, self.tmp)
        (self.tmp / "shelf").mkdir()
        (self.tmp / "tests").mkdir()
        (self.tmp / "shelf" / "__init__.py").write_text("")
        (self.tmp / "shelf" / "store.py").write_text(STORE)
        (self.tmp / "shelf" / "use.py").write_text("from shelf.store import made\n\n\ndef label(kind, slug):\n    return made(kind, slug).upper()\n")
        (self.tmp / "tests" / "test_store.py").write_text(TESTS)
        (self.tmp / "pytest.ini").write_text("[pytest]\ntestpaths = tests\npythonpath = .\n")
        self.data = pathlib.Path(tempfile.mkdtemp()).resolve()
        self.addCleanup(shutil.rmtree, self.data)
        gf = self.data / "shopsystem-bdd" / "gf-3.12" / "bin" / "gf"
        gf.parent.mkdir(parents=True)
        gf.write_text("#!/bin/sh\necho 'Grammatical Framework (GF) version 3.12.0'\n")
        gf.chmod(0o755)
        rgl = self.data / "shopsystem-bdd" / "gf-rgl-20250812"
        rgl.mkdir()
        (rgl / "release").write_text("20250812\n")

    def run_script(self, *args):
        env = {k: v for k, v in os.environ.items() if k not in ("VIRTUAL_ENV", "PYTEST_ADDOPTS", "SHOPSYSTEM_GF")}
        env["XDG_DATA_HOME"] = str(self.data)  # GF and the RGL stand installed there, so install never downloads them
        return subprocess.run([sys.executable, str(SCRIPT), "--python", sys.executable, *args], cwd=self.tmp,
                              capture_output=True, text=True, env=env)

    def test_probe_gives_a_line_a_tool_and_the_interpreter(self):
        done = self.run_script("probe")
        lines = done.stdout.splitlines()
        grammar = lines.index("grammar:")
        self.assertEqual([line.split()[0] for line in lines[grammar + 1:]], ["gf", "pgf", "clingo", "gf-rgl"])
        lines = lines[:grammar]
        self.assertEqual(len(lines), 9)
        for line, name in zip(lines, ("coverage", "pytest-cov", "jedi", "ast-grep", "ruff", "vulture", "import-linter", "hypothesis")):
            self.assertRegex(line, r"^%s (\d[\w.]*|missing: .+)$" % name)
        self.assertEqual(lines[-1], "python: %s (--python)" % sys.executable)
        self.assertEqual(done.returncode, 1 if "missing" in done.stdout else 0)

    @unittest.skipIf(sys.prefix != sys.base_prefix, "this interpreter is a virtualenv")
    def test_install_refuses_an_interpreter_that_is_no_virtualenv(self):
        done = self.run_script("probe")
        if done.returncode == 0:
            self.skipTest("nothing is missing here")
        done = self.run_script("install")
        self.assertEqual(done.returncode, 1)
        self.assertIn("is not a virtualenv", done.stdout)
        self.assertRegex(done.stdout, r"(?m)^\S+ is missing\.\n  It is for: .+\.\n  Without it: .+\.\n  Tried: ")
        self.assertIn("gf 3.12 already installed", done.stdout)
        self.assertNotIn("downloaded", done.stdout)

    @unittest.skipUnless(HAVE, "coverage, pytest-cov and jedi are needed")
    def test_the_map_says_which_tests_execute_a_function(self):
        done = self.run_script("map")
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertIn("3 passed", done.stdout)
        done = self.run_script("tests-of", "shelf/store.py:made")
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertEqual(done.stdout.splitlines()[:2], ["tests/test_store.py::test_an_item_is_added",
                                                         "tests/test_store.py::test_an_item_is_put"])
        self.assertIn("2 of the 3 tests in the map executed shelf/store.py:made (map made at", done.stdout)
        done = self.run_script("tests-of", "shelf/store.py:11-11", "--by-file")
        self.assertEqual(done.stdout.splitlines()[0], "tests/test_store.py 2")
        done = self.run_script("tests-of", "shelf/store.py:Shelf.count")
        self.assertEqual(done.stdout.splitlines()[0], "tests/test_store.py::test_the_shelf_counts")
        done = self.run_script("tests-of", "shelf/store.py:forgotten")
        self.assertEqual(done.returncode, 0)
        self.assertIn("no test of the map executed shelf/store.py:forgotten (map made at", done.stdout)
        self.assertEqual(self.run_script("tests-of", "shelf/store.py:nothing").returncode, 1)

    @unittest.skipUnless(HAVE, "coverage, pytest-cov and jedi are needed")
    def test_untested_names_each_function_no_test_executed(self):
        self.run_script("map")
        done = self.run_script("untested", "shelf/store.py", "shelf/use.py")
        self.assertEqual(done.stdout.splitlines()[:2], ["shelf/store.py:14 forgotten", "shelf/use.py:4 label"])
        self.assertIn("2 functions no test executed", done.stdout)

    @unittest.skipUnless(HAVE, "coverage, pytest-cov and jedi are needed")
    def test_refs_follow_imports_and_aliases(self):
        done = self.run_script("refs", "shelf.store.add")
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertEqual(done.stdout.splitlines()[:3], ["tests/test_store.py:2", "tests/test_store.py:6", "tests/test_store.py:10"])
        self.assertIn("in 0 production and 1 test files; defined at shelf/store.py:4", done.stdout)
        done = self.run_script("refs", "made")
        self.assertIn("shelf/use.py:5", done.stdout)
        self.assertIn("in 2 production and 0 test files", done.stdout)
        done = self.run_script("refs", "nothing_by_this_name")
        self.assertEqual(done.returncode, 1)

    def test_check_heads_each_tool_and_names_a_missing_one(self):
        done = self.run_script("check", "shelf")
        for name in ("ruff", "vulture", "import-linter"):
            self.assertIn("== %s ==" % name, done.stdout)
        self.assertRegex(done.stdout, r"== import-linter ==\n(missing: |the project states no import contracts)")

    def test_check_with_no_paths_lints_only_the_branchs_kept_changes(self):
        """b490 f1: a file only main changed after the fork, or an uncommitted edit, is not the branch's change."""
        def git(*args):
            subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", *args], cwd=self.tmp, check=True,
                           capture_output=True)
        (self.tmp / "shelf" / "late.py").write_text("import os\n")
        git("init", "-b", "main")
        git("add", "-A")
        git("commit", "-m", "start")
        git("checkout", "-b", "feature")
        git("checkout", "main")
        (self.tmp / "shelf" / "late.py").write_text("import os\n\nos.sep\n")
        git("commit", "-am", "main changes a file")
        git("checkout", "feature")
        (self.tmp / "shelf" / "own.py").write_text("def own():\n    return 1\n")
        git("add", "-A")
        git("commit", "-m", "the branch's change")
        (self.tmp / "shelf" / "__init__.py").write_text("import sys\n")
        done = self.run_script("check")
        self.assertNotIn("late.py", done.stdout)
        self.assertNotIn("__init__.py", done.stdout)
        self.assertNotIn("nothing to check", done.stdout)
        self.assertNotIn("F401", done.stdout)


if __name__ == "__main__":
    unittest.main()


def test_a_virtualenvs_library_is_no_python_file_of_the_project(tmp_path, monkeypatch):
    """b388: a folder holding only a virtualenv is no Python project; a Python file of its own makes it one."""
    sys.path.insert(0, str(SCRIPT.parent))
    import tools_env
    site = tmp_path / "env" / "lib" / "python3" / "site-packages"
    site.mkdir(parents=True)
    (tmp_path / "env" / "pyvenv.cfg").write_text("home = /usr/bin\n")
    (site / "six.py").write_text("x = 1\n")
    monkeypatch.chdir(tmp_path)
    assert not tools_env.is_python_project()
    (tmp_path / "app.py").write_text("x = 1\n")
    assert tools_env.is_python_project()


def git(root, *args):
    subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", *args], cwd=root, check=True, capture_output=True)


def checkout_and_worktree(where):
    """A main checkout with a commit on `main`, and a linked worktree of it on a branch `task`."""
    main, tree = where / "main", where / "tree"
    main.mkdir()
    git(main, "init", "-q", "-b", "main")
    (main / "app.py").write_text("x = 1\n")
    git(main, "add", "-A")
    git(main, "commit", "-q", "-m", "start")
    git(main, "worktree", "add", "-q", "-b", "task", str(tree))
    return main, tree


def test_check_in_a_worktree_finds_the_tools_of_the_main_checkouts_virtualenv(tmp_path):
    """b941: run by an interpreter with no tools, with no virtualenv active; the tools stand in at the main checkout."""
    main, tree = checkout_and_worktree(tmp_path.resolve())
    stand_in = main / ".venv" / "bin" / "python"
    stand_in.parent.mkdir(parents=True)
    stand_in.write_text("""#!%s
import json, sys
if sys.argv[1] == "-c":
    print(json.dumps(dict({name: "1.0" for name in sys.argv[3:]}, virtualenv=True)))
""" % sys.executable)
    stand_in.chmod(0o755)
    (tree / "app.py").write_text("x = 2\n")
    git(tree, "commit", "-q", "-am", "a change")
    venv.create(tmp_path / "bare", symlinks=True)
    env = {k: v for k, v in os.environ.items() if k != "VIRTUAL_ENV"}
    done = subprocess.run([str(tmp_path / "bare" / "bin" / "python"), str(SCRIPT), "check", "--base", "main"], cwd=tree,
                          capture_output=True, text=True, env=env)
    assert "missing" not in done.stdout and done.stdout.count("clean") == 2, done.stdout + done.stderr
    assert done.returncode == 0, done.stdout + done.stderr


def test_the_main_checkout_is_looked_in_from_a_linked_worktree_alone(tmp_path, monkeypatch):
    """b941: a subfolder of the main checkout, a worktree of a bare repository, a folder outside git and a git that is
    not there answer with the interpreter running the script."""
    sys.path.insert(0, str(SCRIPT.parent))
    import tools_env
    monkeypatch.delenv("VIRTUAL_ENV", raising=False)
    main, tree = checkout_and_worktree(tmp_path.resolve())
    outside, bare = tmp_path / "outside", tmp_path / "bare" / ".git"
    for folder in (main, tmp_path / "bare"):
        (folder / ".venv" / "bin").mkdir(parents=True)
        (folder / ".venv" / "bin" / "python").write_text("")
    (main / "sub").mkdir()
    outside.mkdir()
    git(tmp_path, "clone", "-q", "--bare", str(main), str(bare))
    git(bare, "worktree", "add", "-q", str(tmp_path / "of-bare"), "main")
    assert tools_env.project_python(str(tree)) == (str(main / ".venv/bin/python"), "the main checkout's virtualenv")
    for root in (main / "sub", tmp_path / "of-bare", bare, outside):
        assert tools_env.project_python(str(root))[0] == sys.executable, root
    monkeypatch.setenv("PATH", str(outside))
    assert tools_env.project_python(str(tree))[0] == sys.executable
