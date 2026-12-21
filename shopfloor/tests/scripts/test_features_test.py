"""`shop features test` (i1341, batches r297): pytest run by the interpreter that runs `shop`, with the plugin's pytest
plugin loaded and the plugin's scripts on PYTHONPATH, every argument after `test` pytest's; its outcome is said by
pytest's exit and its own exit is 0 unless pytest itself broke (decision 0156). Its answer is how many tests passed,
each that broke with its error, and the file that keeps the output (i1791)."""
import os
import subprocess
import sys

from plumbing import layout, plugin_home

PROBE = '''import os, sys

def test_loaded():
    assert "work_items" in sys.modules
    assert %r in os.environ["PYTHONPATH"].split(os.pathsep)
'''


def _run(tmp_path, *args, before=()):
    env = {k: v for k, v in os.environ.items() if k not in ("PYTHONPATH", "PYTEST_ADDOPTS")}
    return subprocess.run([sys.executable, str(plugin_home.script("shop")), "features", *before, "test", *args],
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


BREAKS = '''import pytest

def test_a():
    print("noise")
    raise ValueError("no a")

@pytest.fixture
def undone():
    yield
    raise ValueError("no undoing")

def test_b(undone):
    pass

def test_c():
    pass

@pytest.mark.xfail
def test_d():
    assert False
'''


def _answer(tmp_path, *args):
    done = _run(tmp_path, "-p", "no:cacheprovider", *args)
    return done, done.stdout.splitlines()


def test_each_test_that_breaks_is_named_once_with_its_error_and_the_output_kept(tmp_path):
    """One that breaks after it passed is no test that passed, nor is an expected failure (r96, i1791); alike under
    xdist, whose workers report to the controller."""
    (tmp_path / "test_probe.py").write_text(BREAKS, encoding="utf-8")
    kept = layout.located(tmp_path).scratch / "features-test" / "output.txt"
    for more in ((), ("-n", "2")):
        done, lines = _answer(tmp_path, *more, "test_probe.py")
        assert sorted(lines[:4]) == ["  error: ValueError: no a", "  error: ValueError: no undoing",
                                     "test_probe.py::test_a", "test_probe.py::test_b"], done.stdout
        assert lines[4:] == ["2 failed, 1 passed", "output: %s" % kept], done.stdout
        assert "noise" in kept.read_text(encoding="utf-8")
        assert sorted(p.name for p in kept.parent.iterdir()) == [".gitignore", "output.txt"]


def test_a_file_that_cannot_be_collected_is_named_with_its_error(tmp_path):
    (tmp_path / "test_probe.py").write_text("import no_such_module\n", encoding="utf-8")
    done, lines = _answer(tmp_path)
    assert lines[0] == "test_probe.py" and "No module named 'no_such_module'" in done.stdout, done.stdout
    assert "Traceback" not in done.stdout and lines[-2] == "1 failed, 0 passed", done.stdout


def test_a_run_that_reads_no_test_answers_with_what_pytest_printed(tmp_path):
    (tmp_path / "test_probe.py").write_text("def test_here():\n    pass\n", encoding="utf-8")
    done, _ = _answer(tmp_path, "--no-such-option")
    assert "unrecognized arguments: --no-such-option" in done.stdout, done.stdout
    done, _ = _answer(tmp_path, "-q", "--collect-only")
    assert "test_probe.py::test_here" in done.stdout, done.stdout


def test_a_root_given_first_is_the_folder_pytest_runs_in(tmp_path):
    """`--root <folder>` runs pytest there, so a relative test path is the folder's (batches r434, i1456)."""
    tree = tmp_path / "tree"
    tree.mkdir()
    (tree / "test_probe.py").write_text("def test_here():\n    pass\n", encoding="utf-8")
    done = _run(tmp_path, "--root", str(tree), "-q", "-p", "no:cacheprovider", "test_probe.py")
    assert done.returncode == 0, (done.stdout, done.stderr)
    assert "1 passed" in done.stdout, done.stdout


def test_a_layout_file_out_of_its_form_is_refused_by_name(tmp_path):
    """The scratch folder is the layout's: one that cannot be read refuses the run, no crash (decisions 0156, 0178)."""
    (tmp_path / "test_probe.py").write_text("def test_here():\n    pass\n", encoding="utf-8")
    for name in ("context.toml", "shop.toml"):
        malformed = tmp_path / name
        malformed.write_text("not toml [\n", encoding="utf-8")
        done = _run(tmp_path, "-q", "-p", "no:cacheprovider", "test_probe.py")
        assert done.returncode == 0, (name, done.stdout, done.stderr)
        assert done.stderr.splitlines()[-1] == "outcome: refused", (name, done.stderr)
        assert name in done.stderr and "Traceback" not in done.stderr, (name, done.stderr)
        assert done.stdout == "", (name, done.stdout)
        malformed.unlink()


def test_help_is_the_commands_own_guide_and_pytests_only_after_a_double_dash(tmp_path):
    """The guide wherever `--help` stands before `--`, an option of `features` before `test` too (r105, i1462)."""
    guide = _run(tmp_path, "--help")
    assert guide.returncode == 0 and guide.stderr.splitlines()[-1] == "outcome: returned", guide.stderr
    assert guide.stdout.startswith("usage: shop features test ") and len(guide.stdout.splitlines()) <= 10, guide.stdout
    assert "--maxfail" not in guide.stdout and not list(tmp_path.iterdir()), guide.stdout     # pytest is not run
    for args in (("-h",), ("--root", str(tmp_path), "-q", "--help"), ("--help", "--", "--help")):
        assert _run(tmp_path, *args).stdout == guide.stdout, args
    assert _run(tmp_path, "--help", before=("--root", str(tmp_path))).stdout == guide.stdout
    for args in (("--", "--help"), ("--root", str(tmp_path), "--", "-h")):
        done = _run(tmp_path, *args)
        assert done.returncode == 0, (args, done.stderr)
        assert "[file_or_dir]" in done.stdout and "--maxfail" in done.stdout, (args, done.stdout[:300])


def test_a_root_that_names_no_folder_is_broken(tmp_path):
    done = _run(tmp_path, "--root", str(tmp_path / "none"), "-q")
    assert done.returncode == 1, (done.stdout, done.stderr)
    assert done.stderr.splitlines()[-1] == "outcome: broken", done.stderr
