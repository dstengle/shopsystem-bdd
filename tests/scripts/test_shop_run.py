"""The one runner of the shop programs (tests/shop_run.py, b944): what it reads a run's outcome from, and that no test
module runs a shop program another way."""
import json
import pathlib
import subprocess
import sys

import pytest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import shop_run

HELD, ERRING = ("done", "returned", "passed"), ("refused", "failed", "broken")


def of(exit, stderr="", stdout="", args=("work",)):
    return shop_run.of(list(args), exit, stdout, stderr)


@pytest.mark.parametrize("word", ERRING)
def test_a_said_outcome_that_does_not_hold_is_read_whatever_the_exit(word):
    for exit in (0, 1):
        done = of(exit, "work: no\noutcome: %s\n" % word)
        assert (done.outcome, done.returncode, done.exit, done.stderr) == (word, 1, exit, "work: no\n")
        assert [w for w in HELD + ERRING if done.gave(w)] == [word]


@pytest.mark.parametrize("word", HELD)
def test_a_said_outcome_that_holds(word):
    done = of(0, "a notice\noutcome: %s\n" % word)
    assert (done.outcome, done.returncode, done.exit, done.stderr) == (word, 0, 0, "a notice\n")
    assert [w for w in HELD + ERRING if done.gave(w)] == [word]


@pytest.mark.parametrize("word", HELD)
def test_a_crash_after_an_outcome_is_broken(word):
    done = of(1, "outcome: %s\nTraceback (most recent call last):\n" % word)
    assert done.outcome == "broken" and done.returncode == 1 and done.gave("broken")
    assert done.stderr == "Traceback (most recent call last):\n"


def test_with_no_outcome_said_the_exit_is_read():
    done = of(0, "a notice\n")
    assert (done.outcome, done.returncode, done.stderr) == (None, 0, "a notice\n")
    assert [w for w in HELD + ERRING if done.gave(w)] == list(HELD)
    for exit in (1, 2, -9):
        done = of(exit, "work: no\n")
        assert (done.outcome, done.returncode, done.exit, done.stderr) == (None, 1, exit, "work: no\n")
        assert [w for w in HELD + ERRING if done.gave(w)] == list(ERRING)


def test_the_last_outcome_line_is_the_run_s_own():
    done = of(0, "outcome: refused\nits child's\noutcome: done\n")
    assert done.outcome == "done" and done.stderr == "outcome: refused\nits child's\n"
    assert of(0, "outcome: done\noutcome: failed").outcome == "failed"


@pytest.mark.parametrize("text", ["outcome: fine\n", "the outcome: refused\n", "outcome: refused it\n", " outcome: done\n",
                                  "outcome: \ndone\n"])
def test_another_line_is_no_outcome(text):
    done = of(0, text)
    assert done.outcome is None and done.stderr == text and done.returncode == 0


def test_an_outcome_on_stdout_is_no_outcome():
    assert of(0, stdout="outcome: refused\n").outcome is None


def test_no_stderr_kept_is_read_by_the_exit():
    assert of(1, None).returncode == 1 and of(0, None).outcome is None


@pytest.mark.parametrize("exit", [0, 1])
def test_under_json_the_envelope_s_outcome_is_read(exit):
    envelope = json.dumps({"outcome": "refused", "content": None, "errors": [{"reason": "no", "names": []}],
                           "notices": []})
    done = of(exit, "work: no\n", envelope, ("work", "--json"))
    assert done.outcome == "refused" and done.returncode == 1 and done.stdout == envelope
    assert of(0, "", envelope).outcome is None
    assert of(0, "", '{"outcome": "refused"}', ("work", "--json")).outcome is None
    assert of(0, "", "not json", ("work", "--json")).outcome is None
    assert of(0, "outcome: failed\n", envelope, ("work", "--json")).outcome == "failed"


def test_no_such_outcome_is_asked_for():
    with pytest.raises(ValueError):
        of(0).gave("fine")


@pytest.fixture
def program(tmp_path):
    """A program that says the outcome its first argument names and exits 0, as a shop program is to."""
    path = tmp_path / "program"
    path.write_text("import os, sys\nprint(os.getcwd(), *sys.argv[2:])\n"
                    "sys.stderr.write('heard\\noutcome: %s\\n' % sys.argv[1])\n")
    return path


def test_run_gives_what_the_program_did(program, tmp_path):
    done = shop_run.run(program, "refused", tmp_path, cwd=tmp_path, timeout=60)
    assert (done.outcome, done.returncode, done.exit) == ("refused", 1, 0)
    assert (done.stdout, done.stderr) == ("%s %s\n" % (tmp_path, tmp_path), "heard\n")
    assert done.args == [sys.executable, str(program), "refused", str(tmp_path)]


def test_run_checks_the_outcome_and_not_the_exit(program):
    assert shop_run.run(program, "passed", check=True, python=[sys.executable, "-S"]).gave("passed")
    with pytest.raises(subprocess.CalledProcessError):
        shop_run.run(program, "failed", check=True)


def test_two_started_at_the_same_time(program):
    started = [shop_run.start(program, word) for word in ("done", "broken")]
    assert [shop_run.ran(p, timeout=60).returncode for p in started] == [0, 1]


def test_a_shop_program_is_run_by_its_name():
    assert shop_run.argv("work", ["idea", "a"], "py") == ["py", str(shop_run.SCRIPTS / "work"), "idea", "a"]
    done = shop_run.run("shop", "nothing")
    assert done.gave("refused") and shop_run.usage_error(done)
    assert not shop_run.usage_error(of(1, "work: refused\n")) and not shop_run.usage_error(of(0, "usage: work\n"))
