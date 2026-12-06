"""batch_serial (b1195, batches r236, r237): a test run that selects at most ten tests runs with no pytest-xdist
worker; a done run counts what it selects with one `--collect-only` run only when it reaches ten test files or fewer
and `[batch] tests` runs pytest."""
import subprocess

import batch_serial
from plumbing import layout


def _tree(tmp_path, files, tests=None):
    lay = layout.default(tmp_path)
    for k in range(files):
        lay.script_tests.mkdir(parents=True, exist_ok=True)
        (lay.script_tests / ("test_%d.py" % k)).write_text("def test_it():\n    pass\n")
    lay.delivery.parent.mkdir(parents=True, exist_ok=True)
    lay.delivery.write_text("[batch]\ntests = %r\n" % (tests or "python3 -m pytest -q -p work_items"))
    return lay


def _collect(said, code=0):
    calls = []

    def collect(args):
        calls.append(args)
        return "pytest", subprocess.CompletedProcess(args, code, said, "")
    return collect, calls


def test_a_laid_run_of_ten_ids_is_serial_and_of_eleven_parallel():
    assert batch_serial.laid(["batches#r%d" % k for k in range(10)]) == batch_serial.SERIAL
    assert batch_serial.laid(["batches#r%d" % k for k in range(11)]) == batch_serial.PARALLEL
    assert batch_serial.env(batch_serial.SERIAL) == {"PYTEST_XDIST_AUTO_NUM_WORKERS": "0"}
    assert batch_serial.env(batch_serial.PARALLEL) == {}


def test_the_count_a_collect_only_run_says():
    assert batch_serial.counted("a\n\n10 tests collected in 0.2s\n") == 10
    assert batch_serial.counted("1/20 tests collected (19 deselected) in 0.1s\n") == 1
    assert batch_serial.counted("1 test collected in 0.1s\n") == 1
    assert batch_serial.counted("no tests collected (2 deselected) in 0.1s\n") == 0
    assert batch_serial.counted("ERROR collecting\n") is None


def test_a_done_of_ten_tests_is_serial_and_of_eleven_parallel(tmp_path):
    lay = _tree(tmp_path, 3)
    collect, calls = _collect("10 tests collected in 0.1s\n")
    assert batch_serial.done(tmp_path, tmp_path, [], collect, "") == batch_serial.SERIAL
    assert calls == [["--collect-only"]]
    collect, _ = _collect("11 tests collected in 0.1s\n")
    assert batch_serial.done(tmp_path, tmp_path, [], collect, "") == batch_serial.PARALLEL
    collect, _ = _collect("", code=2)
    assert batch_serial.done(tmp_path, tmp_path, [], collect, "") == batch_serial.PARALLEL
    assert lay.script_tests.is_dir()


def test_more_than_ten_reached_files_are_parallel_without_a_count(tmp_path):
    lay = _tree(tmp_path, 12)
    collect, calls = _collect("1 test collected\n")
    assert batch_serial.done(tmp_path, tmp_path, [], collect, "") == batch_serial.PARALLEL
    unreached = [lay.relative(p) for p in sorted(lay.script_tests.glob("test_*.py"))[:2]]
    assert batch_serial.done(tmp_path, tmp_path, unreached, collect, "") == batch_serial.SERIAL
    assert calls == [["--collect-only"]]


def test_a_command_that_is_not_pytest_is_never_counted(tmp_path):
    _tree(tmp_path, 1, tests="python3 -c pass")
    collect, calls = _collect("1 test collected\n")
    assert batch_serial.done(tmp_path, tmp_path, [], collect, "") == batch_serial.PARALLEL
    assert calls == []
