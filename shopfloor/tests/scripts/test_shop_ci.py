"""shop-ci (b1166, decision 0181): `shop-ci <shop arguments>` runs the shop beside it with those arguments, its
stdout and stderr passed through unchanged, and exits by the outcome shop said: the last whole `outcome: <word>`
line on its stderr, else the `--json` envelope's outcome on its stdout; 0 on done, returned or passed, 1 on refused
or failed, 2 on broken, on no outcome said and when shop could not be run. Each case runs a copy of shop-ci beside a
stand-in shop that prints what the case gives it; one runs the plugin's own shop."""
import json
import os
import shutil

import pytest
import shop_run
from plumbing import plugin_home

SHOP_CI = plugin_home.script("shop-ci")


def stand_in(tmp_path, stdout="", stderr="", exit_code=0):
    """A folder holding a copy of shop-ci beside a stand-in shop that prints `stdout` and `stderr`, keeps the
    arguments it was given in the file `argv` beside it and exits `exit_code`; the path of the copy."""
    copy = tmp_path / "shop-ci"
    shutil.copy(SHOP_CI, copy)
    (tmp_path / "shop").write_text(
        "import sys\nsys.stdout.write(%r)\nsys.stderr.write(%r)\nopen(%r, 'w').write(repr(sys.argv[1:]))\n"
        "sys.exit(%d)\n" % (stdout, stderr, str(tmp_path / "argv"), exit_code), encoding="utf-8")
    return copy


def run(program, *args):
    """shop-ci run through the runner: its own exit is `exit`, the outcome it passed on `outcome`."""
    return shop_run.run(program, *args)


@pytest.mark.parametrize("word, code", [("done", 0), ("returned", 0), ("passed", 0), ("refused", 1),
                                        ("failed", 1), ("broken", 2)])
def test_each_outcome_gives_its_exit(tmp_path, word, code):
    done = run(stand_in(tmp_path, "said\n", "a finding\noutcome: %s\n" % word), "spec", "check")
    assert done.exit == code
    assert done.outcome == word
    assert done.stdout == "said\n"
    assert (tmp_path / "argv").read_text(encoding="utf-8") == "['spec', 'check']"
    assert done.stderr == "a finding\n"


def test_the_last_whole_outcome_line_is_the_one_read(tmp_path):
    said = "outcome: passed\nnot outcome: done\noutcome: failed\nthe end\n"
    assert run(stand_in(tmp_path, "", said), "work", "show").exit == 1


def test_no_outcome_said_exits_2(tmp_path):
    assert run(stand_in(tmp_path, "a hook's answer\n", ""), "work", "hook", "--hook").exit == 2


def test_an_outcome_word_of_no_mapping_exits_2(tmp_path):
    assert run(stand_in(tmp_path, "", "outcome: unheard\n"), "work", "show").exit == 2


def test_the_envelope_is_read_when_stderr_says_none(tmp_path):
    envelope = json.dumps({"outcome": "refused", "content": "", "errors": [], "notices": []}) + "\n"
    assert run(stand_in(tmp_path, envelope, ""), "work", "show", "--json").exit == 1


def test_a_crash_with_no_outcome_exits_2(tmp_path):
    assert run(stand_in(tmp_path, "", "Traceback\n", 1), "spec", "check").exit == 2


def test_shop_that_cannot_be_run_exits_2(tmp_path):
    copy = tmp_path / "shop-ci"
    shutil.copy(SHOP_CI, copy)
    done = run(copy, "spec", "check")
    assert done.exit == 2
    assert "shop-ci" in done.stderr


def test_shop_ci_is_executable():
    assert os.access(SHOP_CI, os.X_OK)


def test_the_plugins_shop_refusal_exits_1(tmp_path):
    done = run("shop-ci", "work", "show", "b999999", "--root", tmp_path)
    assert done.exit == 1
    assert done.outcome == "refused"
