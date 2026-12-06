"""outcome_read and what reads a shop command's outcome by it (b943, decision 0156): the review brief, a chore's check,
a task's tests, the generator's caller and the tutorial's hook. An unread refused, failed or broken outcome holds
nothing, whatever the exit; one a check reads itself (`2>&1 | grep -qx "outcome: refused"`) is not left unread."""
import ast
import importlib.machinery
import importlib.util
import json
import pathlib
import shlex
import subprocess
import sys
from types import SimpleNamespace

import backlog_chore
import batch_brief
import batch_generator
import batch_rerun
import batch_tasks
import features_generate
import outcome_read
import pytest
from plumbing import domain_envelope, plugin_home
from plumbing.shop_files import Refused

SCRIPTS = pathlib.Path(outcome_read.__file__).resolve().parent
SAYS = "import sys\nsys.stdout.write(%r)\nsys.stderr.write('outcome: %s\\n')\nsys.exit(%d)\n"


def done(code, stderr="", stdout=""):
    return SimpleNamespace(returncode=code, stdout=stdout, stderr=stderr)


def says(where, word, code=0, out="", name="says.py"):
    """A program at `where` that says the outcome `word` and exits `code`, as a command line."""
    (where / name).write_text(SAYS % (out, word, code))
    return "%s %s" % (shlex.quote(sys.executable), shlex.quote(str(where / name)))


def test_the_words_are_the_envelopes():
    assert set(outcome_read.WORDS) == set(domain_envelope.OUTCOMES)
    assert set(outcome_read.ERRING) == set(domain_envelope.ERRING)


def test_the_outcomes_are_the_whole_lines_of_stderr_in_order():
    text = "a notice\noutcome: refused\nthe outcome: failed\noutcome: ran\noutcome: passed \n"
    assert outcome_read.of(text) == ["refused", "passed"]
    assert outcome_read.of("outcome: broken") == ["broken"] and outcome_read.of("") == outcome_read.of(None) == []


@pytest.mark.parametrize("word", domain_envelope.OUTCOMES)
def test_a_run_holds_at_exit_0_with_no_erring_outcome_left_unread(word):
    assert outcome_read.holds(done(0, "outcome: %s\n" % word)) is (word not in domain_envelope.ERRING)
    assert not outcome_read.holds(done(1, "outcome: %s\n" % word))


def test_a_run_that_says_no_outcome_holds_by_its_exit():
    assert outcome_read.holds(done(0)) and not outcome_read.holds(done(3))
    assert not outcome_read.holds(done(0, "outcome: refused\noutcome: passed\n")), "the first is left unread"
    assert outcome_read.holds(done(0, "", "outcome: refused\n")), "only stderr is read: a check may print what it read"


def test_the_outcome_said_is_the_erring_one_else_the_last_of_an_exit_0():
    assert outcome_read.said(done(0, "outcome: done\noutcome: passed\n")) == "passed"
    assert outcome_read.said(done(0, "outcome: failed\noutcome: passed\n")) == "failed"
    assert outcome_read.said(done(1, "outcome: failed\n")) == "failed"
    assert outcome_read.said(done(1, "outcome: passed\n")) is None, "another program's failure, not a pass"
    assert outcome_read.said(done(1)) is None


def test_why_a_run_does_not_hold():
    assert outcome_read.why(done(4)) == "exit 4"
    assert outcome_read.why(done(0, "outcome: refused\n")) == "outcome refused"
    assert outcome_read.why(done(1, "outcome: refused\n")) == "exit 1, outcome refused"


def test_only_the_standard_library_is_imported():
    tree = ast.parse((SCRIPTS / "outcome_read.py").read_text())
    names = [a.name for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names]
    names += [n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom)]
    assert {n.split(".")[0] for n in names} <= set(sys.stdlib_module_names), names


# the review brief

def runs_of(monkeypatch, tmp_path, commands):
    """`## Runs` of the checks `commands`, run in tmp_path/head and, at the base, tmp_path/base."""
    for name in ("head", "base", "batch-1-base"):
        (tmp_path / name).mkdir(exist_ok=True)
    monkeypatch.setattr(batch_brief, "delivery", lambda root: {"review": {"checks": commands}})
    monkeypatch.setattr(batch_brief.batch_findings, "scratch", lambda root, name, k: tmp_path / "scratch")
    monkeypatch.setattr(batch_brief, "tree_path", lambda root, name: tmp_path / name)
    monkeypatch.setattr(batch_brief, "top_of", lambda root, path: path)
    monkeypatch.setattr(batch_brief, "remove_tree", lambda root, tree: None)
    monkeypatch.setattr(batch_brief, "git", lambda *args: None)
    return batch_brief._runs(tmp_path, tmp_path / "head", SimpleNamespace(name="batch-1", forked_from="abc"))


def test_the_brief_gives_the_outcome_of_a_check_that_says_one(monkeypatch, tmp_path):
    (tmp_path / "head").mkdir()
    (tmp_path / "batch-1-base").mkdir()
    says(tmp_path / "head", "failed", 0, "found it\n")
    says(tmp_path / "batch-1-base", "passed")
    text = runs_of(monkeypatch, tmp_path, ["%s says.py" % sys.executable])
    assert "Outcome: failed (base: passed)\n\n    found it\n    outcome: failed" in text, text
    assert "Exit code" not in text
    cache = tmp_path / "scratch" / "base-runs.json"
    assert json.loads(cache.read_text()) == {"%s says.py" % sys.executable: "passed"}


def test_the_brief_tells_a_check_refused_from_one_failed(monkeypatch, tmp_path):
    (tmp_path / "head").mkdir()
    (tmp_path / "batch-1-base").mkdir()
    says(tmp_path / "head", "refused", 1)
    says(tmp_path / "batch-1-base", "refused", 1)
    assert "Outcome: refused (base: refused)" in runs_of(monkeypatch, tmp_path, ["%s says.py" % sys.executable])


def test_the_brief_gives_the_exit_of_a_check_that_says_none(monkeypatch, tmp_path):
    text = runs_of(monkeypatch, tmp_path, ["%s -c 'import sys; sys.exit(3)'" % sys.executable])
    assert "Exit code: 3 (base: 3)" in text, text


def test_a_base_run_of_the_other_kind_is_given_with_its_kind(monkeypatch, tmp_path):
    """A base-runs.json an older plugin wrote keeps the exit; a command may say an outcome only at one end."""
    (tmp_path / "head").mkdir()
    says(tmp_path / "head", "failed", 1)
    speaks, silent = "%s says.py" % sys.executable, "%s -c pass" % sys.executable
    (tmp_path / "scratch").mkdir()
    (tmp_path / "scratch" / "base-runs.json").write_text(json.dumps({speaks: 0, silent: "failed"}))
    text = runs_of(monkeypatch, tmp_path, [speaks, silent])
    assert "Outcome: failed (base: exit 0)" in text and "Exit code: 0 (base: outcome failed)" in text, text


# a chore's check

def chore(check):
    return backlog_chore.Chore(("f",), check)


def test_a_chores_check_does_not_hold_while_an_erring_outcome_is_unread(tmp_path, monkeypatch):
    refused, passed = says(tmp_path, "refused"), says(tmp_path, "passed", name="passed.py")
    assert backlog_chore.run(chore(passed), tmp_path)[0] == 0
    assert backlog_chore.run(chore(refused), tmp_path)[0] != 0
    assert backlog_chore.run(chore("%s && echo b | grep b" % refused), tmp_path)[0] != 0
    assert backlog_chore.run(chore('%s 2>&1 | grep -qx "outcome: refused"' % refused), tmp_path)[0] == 0
    assert backlog_chore.run(chore('%s 2>&1 | grep -qx "outcome: passed"' % refused), tmp_path)[0] != 0
    monkeypatch.setattr(backlog_chore, "read", lambda _item: chore(refused))
    monkeypatch.setattr(backlog_chore, "name", lambda _item, _held: "the chore of b1")
    with pytest.raises(Refused, match=r"the chore of b1 fails in .* \(outcome refused\):\noutcome: refused"):
        backlog_chore.passes(None, tmp_path, "work batch done")


# a task's tests

def test_a_tasks_tests_do_not_pass_while_an_erring_outcome_is_unread(tmp_path, monkeypatch):
    subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
    for word, passes in (("passed", True), ("failed", False)):
        command = says(tmp_path, word)
        monkeypatch.setattr(batch_tasks, "delivery", lambda root, c=command: {"batch": {"tests": c}})
        for key in (None, "batch-1-t1"):
            if passes:
                batch_tasks.tests_pass(tmp_path, tmp_path, "work batch done", key=key)
            else:
                with pytest.raises(Refused, match=r"\(outcome failed\)"):
                    batch_tasks.tests_pass(tmp_path, tmp_path, "work batch done", key=key)


def test_a_rerun_reads_the_outcome(tmp_path):
    subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
    batch_rerun.keep(tmp_path, "k", ["t.py::a"])
    calls = []

    def run(args):
        calls.append(list(args))
        return "tests", done(0, "outcome: failed\n", "FAILED t.py::a\n")
    batch_rerun.tests(tmp_path, "k", run)
    assert calls == [["t.py::a"]] and batch_rerun.kept(tmp_path, "k") == ["t.py::a"]


# the generator's caller

def generator(tmp_path, body):
    scripts = tmp_path / "scripts"
    scripts.mkdir(parents=True)
    (scripts / "features_generate.py").write_text("")
    (scripts / "features").write_text("import sys\n" + body)
    return tmp_path


def test_a_generator_that_says_refused_is_refused_with_its_reason_whatever_its_exit(tmp_path):
    for code in (0, 1):
        tree = generator(tmp_path / str(code), "sys.stderr.write('features: no such group\\noutcome: refused\\n')\n"
                         "sys.exit(%d)\n" % code)
        with pytest.raises(features_generate.GenerateError, match="^features: no such group$"):
            batch_generator.generate(tree, tree / "a.md")
        assert batch_generator.generate_all(tree, [tree / "a.md"]) == {tree / "a.md": None}


def test_a_generator_that_says_done_gives_its_stdout(tmp_path):
    tree = generator(tmp_path, "sys.stdout.write('# a\\n')\nsys.stderr.write('outcome: done\\n')\n")
    assert batch_generator.generate(tree, tree / "a.md") == "# a\n"


# the tutorial's hook

@pytest.fixture
def hook():
    loader = importlib.machinery.SourceFileLoader("tutorial_hook", str(SCRIPTS / "tutorial_hook"))
    module = importlib.util.module_from_spec(importlib.util.spec_from_loader("tutorial_hook", loader))
    loader.exec_module(module)
    return module


def ran(monkeypatch, code, out, err):
    monkeypatch.setattr(subprocess, "run", lambda *a, **k: subprocess.CompletedProcess(a, code, out, err))


CHECK = {"run": "shop work show b1", "outcome": "returned", "expect": ["status: ready"], "means": "b1 is ready"}


@pytest.mark.parametrize("code, word, passed", [(0, "returned", True), (0, "refused", False), (0, "done", False),
                                                (1, "returned", False)])
def test_a_tutorial_step_passes_by_the_outcome_it_expects(monkeypatch, hook, tmp_path, code, word, passed):
    ran(monkeypatch, code, "status: ready\n", "outcome: %s\n" % word)
    assert hook.run(CHECK, tmp_path)[0] is passed


def test_a_tutorial_step_of_git_passes_by_its_exit(monkeypatch, hook, tmp_path):
    check = {"run": "git ls-files", "expect": ["a"], "means": "a is kept"}
    ran(monkeypatch, 0, "a\n", "")
    assert hook.run(check, tmp_path)[0]
    ran(monkeypatch, 1, "a\n", "")
    assert not hook.run(check, tmp_path)[0]


def test_the_tutorial_prints_the_outcome_expected(monkeypatch, hook, tmp_path, capsys):
    hook.write_state(tmp_path, 0)
    ran(monkeypatch, 0, "status: shaped\n", "outcome: returned\n")
    for check, said in ((CHECK, "--- expected, outcome returned:\nstatus: ready"),
                        ({"run": "git x", "expect": ["y"], "means": "y"}, "--- expected, exiting 0:\ny")):
        assert hook.check(tmp_path, [{"heading": "1", "check": check}], "page") == 0     # it says so; exit 0 (b3)
        out = capsys.readouterr().out
        assert said in out and "is not done yet" in out and hook.read_state(tmp_path) == 0


def test_each_tutorial_step_that_runs_shop_names_its_outcome():
    steps = json.loads((plugin_home.DOCS / "tutorial-steps.json").read_text(encoding="utf-8"))["steps"]
    for step in steps:
        shop = step["check"]["run"].startswith("shop ")
        assert (step["check"].get("outcome") in ("done", "returned", "passed")) is shop, step["check"]
