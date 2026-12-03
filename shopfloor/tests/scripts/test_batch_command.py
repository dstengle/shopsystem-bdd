"""The command a batch runs in a worktree that holds no virtual environment (batch_command, b940): the interpreter's
places, a leading variable, a leading path under a virtual environment, a program that is not found, and the tests of
a task run so."""
import json
import os
import sys

import batch_command
import batch_tasks
import pytest
from batch_git import SCRIPTS

SAYS = "#!/bin/sh\necho %s \"$@\"\n"


def held(place, venv=".venv", name="python"):
    """A program `name` of the virtual environment `venv` of `place`, which prints its own path and arguments."""
    path = place / venv / "bin" / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(SAYS % path)
    path.chmod(0o755)
    return path


@pytest.fixture
def places(tmp_path):
    found = [tmp_path / n for n in ("tree", "workspace", "root")]
    for place in found:
        place.mkdir()
    return found


def test_the_interpreter_is_the_trees_then_the_workspaces_then_the_roots(places):
    assert batch_command.interpreter(*places, None) is None
    for place in reversed(places):
        for venv in ("venv", ".venv"):      # each found before what was made so far
            assert batch_command.interpreter(*places) != (path := held(place, venv))
            assert batch_command.interpreter(None, *places) == path


def test_a_leading_python_is_the_interpreter(places):
    assert batch_command.read(["python3", "-c", "pass"], *places)[0] == ["python3", "-c", "pass"]
    python = str(held(places[2], "venv"))
    for word in ("python3", "python"):
        assert batch_command.read([word, "-m", "python3"], *places)[0] == [python, "-m", "python3"]
    assert batch_command.read(["tox", "python3"], *places)[0] == ["tox", "python3"]


def test_leading_variables_go_into_the_environment(places, monkeypatch):
    monkeypatch.setenv("SHELF", "inherited")
    python = str(held(places[2]))
    words, env = batch_command.read(["SHELF=top=a b", "EMPTY=", "python3", "X=1"], *places)
    assert words == [python, "X=1"]
    assert env["SHELF"] == "top=a b" and env["EMPTY"] == "" and "X" not in env


@pytest.mark.parametrize("given,kept", [("PYTHONPATH=lib:src", "lib:src" + os.pathsep), ("PYTHONPATH=", "")])
def test_pythonpath_keeps_the_plugins_scripts_after_the_value_given(places, monkeypatch, given, kept):
    monkeypatch.setenv("PYTHONPATH", "inherited")
    assert batch_command.read([given, "python3"], *places)[1]["PYTHONPATH"] == kept + str(SCRIPTS)
    assert batch_command.read(["python3"], *places)[1]["PYTHONPATH"] == "inherited" + os.pathsep + str(SCRIPTS)


@pytest.mark.parametrize("word", [".venv/bin/pytest", "./.venv/bin/pytest", "venv/bin/python"])
def test_a_path_under_a_virtual_environment_is_the_first_places_that_holds_it(places, word):
    path = word.removeprefix("./")
    venv, _, name = path.split("/")
    assert batch_command.program(word, *places) == word
    for place in (places[2], places[1]):
        assert batch_command.program(word, *places) != (found := str(held(place, venv, name)))
        assert batch_command.program(word, *places) == found
    held(places[0], venv, name)
    assert batch_command.program(word, *places) == word     # the tree's own, run in it


@pytest.mark.parametrize("word", ["bin/python", "../.venv/bin/python", "/opt/.venv/bin/python", ".venv", "src/.venv/x"])
def test_another_path_is_left_as_it_is(places, word):
    for place in places[1:]:
        held(place)
        (place / "bin").mkdir()
        (place / "bin" / "python").write_text("")
    assert batch_command.program(word, *places) == word


def test_a_check_that_runs_the_plugins_own_script_keeps_its_python(places, monkeypatch):
    """b940: the plugin's scripts run under the `python3` on PATH; a script of the context's own does not."""
    python = str(held(places[2]))
    own = ["python3", str(SCRIPTS / "shop"), "spec", "check"]
    assert batch_command.read_check(own, *places)[0] == own
    assert batch_command.read_check(["X=1", *own], *places)[0] == own
    assert batch_command.read(own, *places)[0][0] == python
    for check in (["python3", "scripts/shop"], ["python3", "-m", "pytest"], ["python3"]):
        assert batch_command.read_check(check, *places)[0] == [python, *check[1:]]
    monkeypatch.setattr(batch_command, "SCRIPTS", places[2] / "scripts")       # the plugin's own repository
    assert batch_command.read_check(["python3", "scripts/shop"], *places)[0] == ["python3", "scripts/shop"]


def settings(root, tests):
    (root / ".shop").mkdir(exist_ok=True)
    (root / ".shop" / "delivery.toml").write_text("[batch]\ntests = %s\n" % json.dumps(tests))


def run(places, tests, **more):
    settings(places[2], tests)
    tree, workspace, root = places
    return batch_tasks.run_tests(root, tree, workspace=workspace, **more)


def test_the_tests_run_with_the_variable_and_the_interpreter(places):
    path = held(places[2])
    path.write_text('#!/bin/sh\necho "$SHELF" "$@"\n')
    command, done = run(places, "SHELF='top shelf' python3 -m x", args=["id"])
    assert done.returncode == 0 and done.stdout == "top shelf -m x id\n"
    assert command == "SHELF='top shelf' %s -m x id" % path


def test_a_run_started_for_the_batch_keeps_its_own_variables(places):
    settings_word = batch_tasks.spec_unbuilt.NONSTRICT
    check = "%s=elsewhere %s -c 'import os; print(os.environ.get(\"%s\"))'" % (settings_word, sys.executable, settings_word)
    assert run(places, check, strict=True)[1].stdout == "None\n"
    assert run(places, check, strict=False)[1].stdout == "%s\n" % places[0]


@pytest.mark.parametrize("tests", [".venv/bin/python -m pytest", "X=1 .venv/bin/python", "no-such-program -q"])
def test_a_program_that_is_not_found_fails_the_tests_with_its_name(places, tests):
    settings(places[2], tests)
    name = next(w for w in tests.split() if "=" not in w)
    with pytest.raises(batch_tasks.Refused) as why:
        batch_tasks.tests_pass(places[2], places[0], "work batch done")
    assert "failed in %s" % places[0] in str(why.value)
    assert str(why.value).splitlines()[-1].startswith("%s: " % name), str(why.value)


@pytest.mark.parametrize("tests", ["", "X=1"])
def test_a_command_that_names_no_program_fails_the_tests(places, tests):
    done = run(places, tests, args=["an-id"])[1]
    assert done.returncode != 0 and "names no program" in done.stderr


@pytest.mark.parametrize("line,read", [
    ("python3 -c pass | cat", "{python} -c pass | cat"),
    ("  python  -c pass", "{python}  -c pass"),
    ("X=1 Y='a b' python3 -c pass", "X=1 Y='a b' {python} -c pass"),
    ("X=$HOME/x python3 -c pass && python3", "X=$HOME/x {python} -c pass && python3"),
    ("PYTHONPATH=lib python3 -c pass", "PYTHONPATH=lib:{scripts} {python} -c pass"),
    ("PYTHONPATH= python3 -c pass", "PYTHONPATH={scripts} {python} -c pass"),
    (".venv/bin/python -c pass; true", "{python} -c pass; true"),
    ("X=$(echo 1) python3", "X=$(echo 1) python3"),
    ("X=1; python3", "X=1; python3"),
    ("cd src && python3", "cd src && python3"),
    ("(python3 -c pass)", "(python3 -c pass)"),
    ("", "")])
def test_a_shells_line_has_its_leading_words_read(places, line, read):
    python = held(places[2])
    assert batch_command.shell(line, *places) == read.format(python=python, scripts=SCRIPTS)
