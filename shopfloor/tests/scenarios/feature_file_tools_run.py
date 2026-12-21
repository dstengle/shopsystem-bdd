"""A run of the scenarios (scenarios r96-r99, i1791; with the guide, r105, i1462): the tests the Givens describe,
written into the scenario's repository (`prepare`), a test that breaks printing a line and raising an error, one that breaks at a step a scenario
of a feature whose step raises it, one whose verdict is `passed` an empty test, and an earlier test output kept by a
run of the same command whose breaking test printed another line; and the Thens of what `shop features test` printed
and of the one file it keeps in the scratch folder (`kept`). It is run by shop_run, not recorded for U17's check: that check
takes every erring run as a refusal, and a run whose test breaks is a failed check (`failed`), which keeps its output."""
import sys

import shop_run
from plumbing import layout

W = sys.modules["shop_feature_file_tools_world"]     # loaded by feature_file_tools_handlers before this module
ERROR = "the shelf is full"
PRINTED, EARLIER = "a line this run printed", "a line the run before this one printed"
MODULE = "test_shelf.py"
STEP = "the shelf is moved"
FEATURE = "Feature: shelf\n  Scenario: moving\n    Given a shelf\n    When %s\n    Then it stands\n" % STEP
STEPS = ('from pytest_bdd import given, scenario, then, when\n\n\n@scenario("%s", "moving")\ndef test_%s():\n    pass\n\n\n'
         '@given("a shelf")\n@then("it stands")\ndef fine():\n    pass\n\n\n'
         '@when("%s")\ndef moved():\n    print("%s")\n    raise ValueError("%s")\n')
BREAKS = 'def test_%s():\n    print("%s")\n    raise ValueError("%s")\n'
PASSES = "def test_%s():\n    pass\n"
GUIDE = "usage: shop features test "     # how the scenario guide begins (i1462)
PYTEST_GUIDE = ("[file_or_dir]", "--maxfail")     # what the pytest guide holds


def mine(step):
    return step.context.get("requested", (None,))[0] == "scenarios.run"


def _names(w, kind):
    return [n for n, k in w["kinds"].items() if k == kind]


def _write(step, w, printed):
    """The test module of the Givens' tests, each breaking one printing `printed`; the tests it holds, each read."""
    lay, texts = layout.located(step.repo), []
    at = {t: s for verb, t, s, _ in w["facts"] if verb == "break at"}
    broken = {t for verb, t, _, _ in w["facts"] if verb == "break"} - {("no", "test")}
    for t in _names(w, "test"):
        w["values"][t] = "%s::test_%s" % (MODULE, t)
        if t in at:
            feature = lay.feature("shelf")
            feature.parent.mkdir(parents=True, exist_ok=True)
            feature.write_text(FEATURE)
            w["values"][at[t]] = STEP
            texts.append(STEPS % (feature, t, STEP, printed, ERROR))
        elif t in broken:
            texts.append(BREAKS % (t, printed, ERROR))
        else:
            assert w["verdicts"][t] == "`passed`", (t, w["verdicts"])
            texts.append(PASSES % t)
    (step.repo / MODULE).write_text("\n\n".join(texts))


def prepare(step, w):
    """The repository the Givens describe, with the earlier test output one of them names."""
    if _names(w, "earlier test output"):
        _write(step, w, EARLIER)
        run(step)
        assert EARLIER in kept(step).read_text()
    _write(step, w, PRINTED)


def run(step):
    return shop_run.run("features", "test", *[code.strip("`") for code, _ in step.options or ()], cwd=step.repo)


def guided(step):
    """Whether the scenarios are run with the guide (r105, i1462)."""
    return mine(step) and "--help" in step.context["result"].args


def conforms(done):
    """The scenario guide form: at most ten lines, the folder a run takes, that pytest runs with the plugin's pytest
    plugin, that every other argument is pytest's, and how pytest's guide is asked for."""
    assert len(done.stdout.splitlines()) <= 10, done.stdout
    text = " ".join(done.stdout.split())
    for part in ("--root <folder>", "pytest runs the scenarios and the tests of the bounded context",
                 "the plugin's pytest plugin", "Every other argument is handed on to pytest", "only", "-- --help"):
        assert part in text, (part, done.stdout)


@W.own("ThenDoes", "conform", registry=False)     # the scenario guide's form, else the registry's handler
def then_conforms(step):
    if not guided(step):
        return sys.modules["vocab"].lookup("ThenDoes", "conform")(step)
    done = step.context["result"]
    assert "Traceback" not in done.stderr, done.stderr
    return conforms(done)


def failed(done):
    """The check failed, which is no refusal and no run that broke."""
    assert done.gave("failed"), (done.outcome, done.stdout, done.stderr)


def kept(step):
    """The one file the runs keep in the scratch folder."""
    scratch = layout.located(step.repo).scratch
    (found,) = [p for p in scratch.rglob("*") if p.is_file() and p.name != ".gitignore"]
    return found


def _passed(w):
    return "%d passed" % list(w["verdicts"].values()).count("`passed`")


def _shown(step, w, np):
    """What the output shows of a thing a Then names."""
    if np.startswith("the test output "):
        return str(kept(step))
    if np.startswith("the test error "):
        return "ValueError: %s" % ERROR
    if np.startswith("the number of tests whose verdict is `passed`"):
        return _passed(w)
    return w["values"][np.split()[-1]]


def then(step, w, done):
    """A Then of what the run printed or keeps."""
    if guided(step):     # the scenario guide is returned: no test run
        assert done.gave("returned") and done.stdout.startswith(GUIDE), (done.outcome, done.stdout[:300])
    elif step.term in ("write", "keep"):
        text = kept(step).read_text()
        assert _passed(w) in text and (PRINTED in text or not done.gave("failed")), text
    elif step.term == "has":     # the test t1 has the test error t2: under the test's name
        name, error = (_shown(step, w, np) for np in (step.subject, step.nps[0]))
        lines = done.stdout.splitlines()
        assert any(error in line for line in lines[lines.index(name) + 1:]), done.stdout
    else:
        assert _shown(step, w, step.nps[0]) in done.stdout, (step.text, done.stdout)


def then_not(step, w, done):
    """A Then of what the run neither printed nor keeps."""
    if guided(step):     # the pytest guide: its usage and an option of pytest's own
        assert not [part for part in PYTEST_GUIDE if part in done.stdout], done.stdout[:300]
    elif step.term in ("write", "keep"):     # the earlier test output
        text = kept(step).read_text()
        assert EARLIER not in text and PRINTED in text, text
    elif step.term == "name":
        assert _shown(step, w, step.nps[0]) not in done.stdout, done.stdout
        assert done.stdout.strip() == _passed(w), done.stdout     # how many passed, alone (r99)
    else:     # the test output is not returned: neither its text nor what a test printed
        assert PRINTED not in done.stdout and kept(step).read_text() not in done.stdout, done.stdout
