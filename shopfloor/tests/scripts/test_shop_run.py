"""The one runner of the shop programs (tests/shop_run.py, b944): what it reads a run's outcome from, and that no test
module runs a shop program another way."""
import ast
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


# --- that no test runs a shop program another way ---

TESTS = pathlib.Path(__file__).resolve().parents[1]
STARTS = {"subprocess": {"run", "Popen", "call", "check_call", "check_output", "getoutput", "getstatusoutput"},
          "os": {"system", "popen"}}
OTHERS = {"git", "gh", "tar", "dpkg-deb", "ps"}     # the programs a test names that are no shop program
HOOK = "a hook answers its host in the host's protocol, by its exit"
# Each "<module>::<function>" that means to run a process the runner does not, by words that name no other program.
MEANT = {
    "shop_run.py::run": "the runner",
    "shop_run.py::start": "the runner",
    "scripts/test_shop.py::run": "compares `shop` with the command it runs, exit for exit",
    "scripts/test_old_names.py::run": "compares an old name with `shop`, exit for exit, without the mark of `shop`",
    "scripts/test_said_outcome.py::run": "asserts the line the runner takes out of stderr, and the exit",
    "scripts/test_said_outcome.py::merged": "both streams as one, read by the line",
    "scripts/test_said_outcome.py::test_no_outcome_is_said_when_the_output_is_not_given": "a script of respond's own",
    "scripts/docs_tutorial.py::run": "a git command of the page; its shop commands go through the runner",
    "scripts/docs_tutorial.py::merge": "git",
    "scripts/test_cpu_budget.py::test_the_reference_itself_is_about_one_reference": "the reference workload",
    "scripts/test_cpu_budget.py::twice": "the reference workload",
    "scripts/test_batch_reach.py::test_the_plugin_leaves_unreached_tests_out": "pytest",
    "scripts/test_batch_ahead.py::test_only_the_state_of_all_together_is_left_once_each_item_was_readied":
        "counts the processes batch_ahead starts, each passed on as it is; it starts none of its own",
    "scripts/test_spec_page_first_data.py::started":
        "notes the logs of git the pages read, each run passed on as it is; it starts none of its own",
    "scripts/test_context_ports.py::replying": "stands in for an agent's run and passes git on as it is; it starts none of its own",
    "scripts/test_work_items_unreached.py::run": "pytest",
    "scripts/test_features_test.py::_run": "asserts the outcome line shop features test says last on stderr, and the exit",
    "scripts/test_worlds_response.py::scenario": "pytest",
    "scripts/test_conversation_names.py::hook": HOOK,
    "scripts/test_conversation_prompt.py::hook": HOOK,
    "scripts/test_conversation_display.py::hook": HOOK,
    "scripts/test_conversation_display.py::test_the_hook_is_silent_when_nothing_changes": HOOK,
    "scripts/test_directive.py::hook": HOOK,
    "scripts/test_directive.py::test_the_hook_exits_0_when_its_modules_are_missing": HOOK,
    "scripts/test_hooks.py::run": HOOK,
    "scripts/test_hooks.py::test_the_conversation_hook_exits_0_when_its_modules_are_missing": HOOK,
    "scripts/test_hooks.py::test_the_requests_hook_exits_0_when_its_modules_are_missing": HOOK,
    "scripts/test_tutorial_steps.py::hook": HOOK,
    "scenarios/migration_tools_handlers.py::hook": HOOK,
    "scenarios/graph_runner_world.py::run": "a program langgraph_source wrote, not a shop program",
    "scripts/test_graph_library.py::test_a_graph_runs_on_the_folder_s_library_and_what_it_starts_is_given_none_of_it":
        "a graph the test wrote, not a shop program",
    "scripts/test_claude_cli_contract.py::claude":"the installed claude, its auth status",
    "scripts/test_claude_cli_contract.py::prompt": "the installed claude, given a prompt",
    "scripts/test_langgraph_lookups.py::test_the_guard_denies_a_writing_call_and_runs_a_reading_one": "sed, through the guard",
    "scripts/test_tools_pkg.py::test_gf_is_unpacked_and_run_with_its_libraries": "the wrapper of a stand-in gf",
    "front_end_testing.py::_npm": "npm, on the front end's packages",
}


def _starts(node):
    """Whether a node reads a function that starts a process."""
    if not (isinstance(node, ast.Attribute) and isinstance(node.value, (ast.Name, ast.Attribute))):
        return False
    owner = node.value.id if isinstance(node.value, ast.Name) else node.value.attr
    return node.attr in STARTS.get(owner, ())


def _names_another(words):
    """Whether the words of a run, as a module writes them, name a program that is no shop program: one of OTHERS, or
    Python running a module or a text (`-m`, `-c`)."""
    if not isinstance(words, ast.List) or not words.elts:
        return False
    first, *rest = words.elts
    if isinstance(first, ast.Constant):
        return first.value in OTHERS
    for word in rest:
        if not (isinstance(word, ast.Constant) and str(word.value).startswith("-")):
            return False
        if word.value in ("-m", "-c"):
            return True
    return False


class _Runs(ast.NodeVisitor):
    """The functions of a module (`found`) that start a process by words that name no other program, or read what
    starts one in a way that hides its words."""

    def __init__(self):
        self.found, self.inside = set(), ""

    def visit_FunctionDef(self, node):
        outer, self.inside = self.inside, node.name
        self.generic_visit(node)
        self.inside = outer

    def visit_Call(self, node):
        if not _starts(node.func):
            return self.generic_visit(node)
        if not (node.args and _names_another(node.args[0])):
            self.found.add(self.inside)
        for part in [*node.args, *node.keywords]:
            self.visit(part)

    def visit_Attribute(self, node):
        if _starts(node):
            self.found.add(self.inside)
        self.generic_visit(node)

    def visit_Import(self, node):
        if any(name.name in STARTS and name.asname for name in node.names):
            self.found.add(self.inside)

    def visit_ImportFrom(self, node):
        if {name.name for name in node.names} & STARTS.get(node.module, set()):
            self.found.add(self.inside)


def other_runs(text):
    runs = _Runs()
    runs.visit(ast.parse(text))
    return runs.found


@pytest.mark.parametrize("text", [
    'subprocess.run([sys.executable, str(SCRIPTS / "work"), "idea"])', "subprocess.Popen(words)", "subprocess.run()",
    'subprocess.run([sys.executable, "-B", str(WORK)])', 'subprocess.check_output(["shop", "spec", "check"])',
    'subprocess.run(["sh", "-c", "scripts/work idea"])', 'other.subprocess.call(words)', 'os.system("scripts/work idea")',
    "partial(subprocess.run, text=True)", 'subprocess.run(["git", subprocess.run(words)])',
    "from subprocess import run", "import subprocess as s"])
def test_a_run_that_may_be_a_shop_program_s_is_found(text):
    assert other_runs("def helper():\n    " + text) == {"helper"}


@pytest.mark.parametrize("text", [
    'subprocess.run(["git", "status"])', 'subprocess.run([sys.executable, "-I", "-m", "pytest", *args])',
    'shop_run.run("work", "idea")', "subprocess.CompletedProcess([], 0)", "from subprocess import PIPE",
    "import subprocess"])
def test_another_program_s_run_is_not_found(text):
    assert other_runs("def helper():\n    " + text) == set()


def test_every_shop_program_is_run_by_the_runner():
    found = set()
    for path in sorted(TESTS.rglob("*.py")):
        text = path.read_text(encoding="utf-8")
        if "fixtures" not in path.parts and ("subprocess" in text or "os." in text):
            found |= {"%s::%s" % (path.relative_to(TESTS).as_posix(), name) for name in other_runs(text)}
    assert sorted(found - set(MEANT)) == [], "run by shop_run.run, or named in MEANT"
    assert sorted(set(MEANT) - found) == [], "in MEANT and run no more"
