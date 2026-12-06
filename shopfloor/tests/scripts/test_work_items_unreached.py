"""scripts/work_items.py under $SHOPSYSTEM_UNREACHED (b1194): the set of unreached test files is read and resolved once
per pytest session, not once for every path pytest_ignore_collect is given, and the files it names are still left out
of collection, a run that then collects nothing passing. The module of this checkout, loaded by its path: under
`-p work_items` the module already imported may be another checkout's."""
import importlib.util
import os
import pathlib
import subprocess
import sys
import types

import pytest
from plumbing import plugin_home


def _own():
    spec = importlib.util.spec_from_file_location("work_items_here", plugin_home.SCRIPTS.joinpath("work_items.py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


work_items = _own()

NAMED = ["test_a.py", "test_b.py", "sub/test_c.py"]


def config_at(folder):
    """A pytest config as far as pytest_ignore_collect reads it: where pytest started, and a stash."""
    return types.SimpleNamespace(invocation_params=types.SimpleNamespace(dir=folder), stash=pytest.Stash())


def test_the_unreached_set_is_resolved_once_per_session(tmp_path, monkeypatch):
    monkeypatch.setenv(work_items.UNREACHED, "\n".join(NAMED))
    config = config_at(tmp_path)
    paths = [tmp_path / ("test_%d.py" % n) for n in range(40)]
    resolved = []
    real = pathlib.Path.resolve

    def counted(self, *args, **kwargs):
        resolved.append(self)
        return real(self, *args, **kwargs)

    monkeypatch.setattr(pathlib.Path, "resolve", counted)
    assert all(work_items.pytest_ignore_collect(path, config) is None for path in paths)
    # each path given resolved once, the set (its entries and where pytest started) once
    assert len(resolved) <= len(paths) + len(NAMED) + 1, len(resolved)


def test_the_set_is_read_once_so_a_later_change_of_the_variable_is_not_read(tmp_path, monkeypatch):
    monkeypatch.setenv(work_items.UNREACHED, "test_a.py")
    config = config_at(tmp_path)
    assert work_items.pytest_ignore_collect(tmp_path / "test_a.py", config) is True
    monkeypatch.setenv(work_items.UNREACHED, "test_b.py")
    assert work_items.pytest_ignore_collect(tmp_path / "test_b.py", config) is None
    assert work_items.pytest_ignore_collect(tmp_path / "test_a.py", config) is True
    assert work_items.pytest_ignore_collect(tmp_path / "test_b.py", config_at(tmp_path)) is True


def test_without_the_variable_nothing_is_left_out(tmp_path, monkeypatch):
    monkeypatch.delenv(work_items.UNREACHED, raising=False)
    assert work_items.pytest_ignore_collect(tmp_path / "test_a.py", config_at(tmp_path)) is None


def run(folder, unreached):
    env = dict(os.environ, PYTHONPATH=str(plugin_home.SCRIPTS))
    for name in ("PYTEST_PLUGINS", "PYTEST_ADDOPTS", work_items.UNREACHED):
        env.pop(name, None)
    if unreached is not None:
        env[work_items.UNREACHED] = unreached
    command = [sys.executable, "-m", "pytest", "-q", "-p", "work_items", "-p", "no:cacheprovider", "-n0", "."]
    return subprocess.run(command, cwd=folder, env=env, capture_output=True, text=True)


def test_the_named_files_are_left_out_and_the_others_run(tmp_path):
    (tmp_path / "pytest.ini").write_text("[pytest]\n")
    (tmp_path / "test_breaks.py").write_text("def test_breaks():\n    assert False\n")
    (tmp_path / "sub").mkdir()
    (tmp_path / "sub" / "test_breaks_too.py").write_text("def test_breaks_too():\n    assert False\n")
    (tmp_path / "test_holds.py").write_text("def test_holds():\n    assert True\n")
    done = run(tmp_path, "test_breaks.py\nsub/test_breaks_too.py\n")
    assert done.returncode == 0 and "1 passed" in done.stdout, done.stdout + done.stderr
    assert run(tmp_path, None).returncode == 1


def test_a_run_that_collects_nothing_passes(tmp_path):
    (tmp_path / "pytest.ini").write_text("[pytest]\n")
    (tmp_path / "test_breaks.py").write_text("def test_breaks():\n    assert False\n")
    done = run(tmp_path, "test_breaks.py")
    assert done.returncode == 0, done.stdout + done.stderr
