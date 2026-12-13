"""b592: the tests switch off the warming that `work batch merged` starts (b588). `batch_warm.start` does nothing while
`$SHOPSYSTEM_NO_WARM` is set, which tests/scripts/conftest.py and tests/scenarios/conftest.py set for every test, so a
test that runs `work batch merged` leaves no warming compiling and prefetching into the cache; test_batch_opening
unsets it."""
import os
import subprocess
import sys

import batch_warm
from backlog_testing import work
from test_batch_close import merge, reviewed  # noqa: F401  (the fixture)
from test_batch_review import both_done  # noqa: F401  (the fixture)
from test_batch_tasks import started  # noqa: F401  (the fixture)


def _warmings(root):
    """The running processes of batch_warm.py warming `root`, as `ps` lists them on Linux and macOS alike."""
    listed = subprocess.run(["ps", "-A", "-ww", "-o", "pid=,args="], capture_output=True, check=True).stdout
    found = []
    for line in listed.decode(errors="replace").splitlines():
        pid, *words = line.split()
        if any(w.endswith("batch_warm.py") for w in words) and str(root) in words:
            found.append(int(pid))
    return found


def test_a_running_warming_is_found(tmp_path):
    """A stand-in with a warming's words, which waits for its stdin: the tests below that find none can find one."""
    with subprocess.Popen([sys.executable, "-c", "input()", "batch_warm.py", str(tmp_path)],
                          stdin=subprocess.PIPE) as process:
        assert _warmings(tmp_path) == [process.pid]
        process.communicate(b"\n")
    assert _warmings(tmp_path) == []


def test_the_conftest_switches_the_warming_off():
    assert os.environ.get("SHOPSYSTEM_NO_WARM")


def test_start_does_nothing_while_switched_off(tmp_path):
    assert batch_warm.start(tmp_path) is None
    assert _warmings(tmp_path) == []


def test_start_warms_once_switched_on(tmp_path, monkeypatch):
    monkeypatch.delenv("SHOPSYSTEM_NO_WARM")
    missing = tmp_path / "missing"          # a warming of nothing, which fails at once
    process = batch_warm.start(missing)
    assert process is not None
    process.wait(timeout=60)


def test_merged_leaves_no_warming(reviewed, batch_outside):  # noqa: F811
    merge(reviewed, batch_outside)
    done = work(reviewed, "batch", "merged", "batch-1")
    assert done.returncode == 0, done.stderr
    assert _warmings(reviewed) == []
