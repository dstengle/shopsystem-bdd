"""A batch whose broken scenarios succeed alone when run again (b1188, reviews r23), first in their keys' chains: over
batches_handlers_reach's tests of the fixture's `review` capability (beside a
passing `tests/scenarios/test_work_queue.py`), "the scenario s1 succeeds alone in the workspace w1" a test `test_s1`
of `tests/scenarios/test_review.py` that fails while the run collects the work-queue test (the whole suite) and passes
when run with only the tests that broke; "does not succeed alone" a test that passes in every run, so never breaks,
or of a scenario that breaks (reviews r30, i1418) one that fails in every run; "does not break alone" too (r33,
i1421) a test the run collects only when it names no test, so its run alone runs none. A test run of the batch whose
parallelism is `parallel` (r31, r32) runs the tests in two xdist workers by group, each test in the group
`live_logic`, so the run prints each failed id as `<id>@live_logic`.
`work batch review` runs as batches_handlers_more's; the Thens that its output names the test of each scenario that
succeeds alone, and not that of one that does not, and of a refusal for a scenario that breaks alone too, its failure. `[batch] tests` names no path, as
`work`'s default does not, so that the ids run alone are all the run collects."""
import sys

from plumbing import layout

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
four, parts = F.four, F.parts
BOTH = ("backlog", "batches")
FLAKY = ("def test_%s(request):\n    assert not any('test_work_queue' in i.nodeid for i in request.session.items), "
         "'broke in the whole suite'\n")
STEADY = "def test_%s():\n    pass\n"
BROKEN = "def test_%s():\n    assert False, 'broke alone too'\n"
NOT_RUN = ("if not any('::' in a for a in __import__('sys').argv):\n    def test_%s():\n"
           "        assert False, 'broke in the whole suite'\n")
SAID = {BROKEN: "broke alone too", NOT_RUN: "broke in the whole suite"}    # the failure each names
TESTS = "[batch]\ntests = 'python3 -m pytest -q -p work_items -p no:cacheprovider'\n"   # the ids after it alone
# --confcutdir: else each xdist worker collects every folder above the repository, all of /tmp (i1735)
PARALLEL = ("[batch]\ntests = 'python3 -m pytest -q -p work_items -p no:cacheprovider --confcutdir . -n 2 "
            "--dist loadgroup'\n")
GROUP = "@__import__('pytest').mark.xdist_group('live_logic')\n"


def first(template, term):
    """`four`, the handler put first in its key's chain."""
    def mark(fn):
        four(template, term, *BOTH)(fn)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


def _reach():
    return next(m for m in list(sys.modules.values())
                if getattr(m, "__file__", None) and m.__file__.endswith("/batches_handlers_reach.py"))


@four("GivenDoes", "succeed alone", *BOTH)
@four("GivenDoesNot", "succeed alone", *BOTH)
def succeeds_alone(step):
    """The scenario's test in `test_review.py`: one that breaks in the whole suite and passes alone, or a steady one."""
    (k, name), (w, _) = parts(step)
    assert (k, w) == ("scenario", "worktree"), step.text
    alone = step.context.setdefault("alone", {})
    broken = name in step.context.get("unreached", {})
    alone[name] = FLAKY if step.template == "GivenDoes" else BROKEN if broken else STEADY
    _write(step)


@four("GivenDoes", "break alone", *BOTH)
@four("GivenDoesNot", "break alone", *BOTH)
def breaks_alone(step):
    """The scenario's test: one that fails in every run, or (r33) one its run alone does not collect."""
    (k, name), (w, _) = parts(step)
    assert (k, w) == ("scenario", "worktree"), step.text
    step.context.setdefault("alone", {})[name] = BROKEN if step.template == "GivenDoes" else NOT_RUN
    _write(step)


def _write(step):
    """The scenarios' tests in `test_review.py`, each in the group `live_logic` in a parallel test run."""
    _reach().make_tests(step)
    parallel = step.context.get("parallel")
    step.context["delivery"] = _reach().delivery(step, PARALLEL if parallel else TESTS)
    text = "".join((GROUP if parallel and form != NOT_RUN else "") + form % n
                   for n, form in step.context["alone"].items())
    layout.located(step.repo).scenario_test(_reach().CAPABILITY).write_text(text)


@four("GivenDoes", "has", *BOTH)
def batch_has_run(step):
    """The batch has the test run: the run `work batch review` makes of the batch's tests."""
    if [k for k, _ in parts(step)] != ["batch", "test run"]:
        return False


@four("GivenK_A", "test run", *BOTH)
def run_parallelism(step):
    """`the parallelism of the test run t1 is `parallel``: the review's run in xdist workers, by group (r31, r32)."""
    if step.values[0].strip("`") != "parallel":
        return False
    step.context["parallel"] = True


@first("ThenDoes", "name")
@first("ThenDoesNot", "name")
def names_alone(step):
    """`the batches service names the scenario s2`: the review went on and its output names the scenario's test; while
    a scenario breaks alone too, the review refused and its refusal names the test of each that broke alone too and of
    each that succeeded alone (r30)."""
    k, name = parts(step)[-1]
    if k != "scenario" or name not in step.context.get("alone", {}):
        return False
    done = step.context["result"]
    assert (done.returncode != 0) == _breaks(step), (step.text, done.stdout, done.stderr)
    named = _test(step, name) in (done.stdout + done.stderr)
    assert named == (step.template == "ThenDoes"), (step.text, done.stdout, done.stderr)


def _breaks(step):
    return bool(set(SAID) & set(step.context.get("alone", {}).values()))


def _test(step, name):
    lay = layout.located(step.repo)
    return "%s::test_%s" % (lay.relative(lay.scenario_test(_reach().CAPABILITY)), name)


@first("ThenDoes", "name")
def names_failure(step):
    """`the batches service names the failure f1`: the refused review names a failure after its scenarios (r30), of
    the run alone, else, of a test its run alone ran not, of the whole run (r33)."""
    if parts(step)[-1][0] != "failure" or not _breaks(step):
        return False
    said = step.context["result"].stdout + step.context["result"].stderr
    texts = [SAID[f] for f in step.context["alone"].values() if f in SAID]
    assert "failure of " in said and any(t in said.split("failure of ", 1)[1] for t in texts), (step.text, said)


@first("ThenDoes", "has")
def scenario_has_failure(step):
    """`the scenario s1 has the failure f1`: the failure named is that of the scenario's test run alone, its last
    lines (r30), else, of a test its run alone ran not, that of the whole run (r33)."""
    (k1, n1), (k2, _) = parts(step)
    form = step.context.get("alone", {}).get(n1)
    if (k1, k2) != ("scenario", "failure") or form not in SAID:
        return False
    said = step.context["result"].stdout + step.context["result"].stderr
    header = "failure of %s:\n" % _test(step, n1)
    assert header in said and SAID[form] in said.split(header, 1)[1].split("\n\nfailure of ")[0], (
        step.text, said)
