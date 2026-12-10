"""A batch whose broken scenarios succeed alone when run again (b1188, reviews r23), first in their keys' chains: over
batches_handlers_reach's tests of the fixture's `review` capability (beside a
passing `tests/scenarios/test_work_queue.py`), "the scenario s1 succeeds alone in the workspace w1" a test `test_s1`
of `tests/scenarios/test_review.py` that fails while the run collects the work-queue test (the whole suite) and passes
when run with only the tests that broke; "does not succeed alone" a test that passes in every run, so never breaks,
or of a scenario that breaks (reviews r29, i1367) one that fails in every run.
`work batch review` runs as batches_handlers_more's; the Thens that its output names the test of each scenario that
succeeds alone, and not that of one that does not. `[batch] tests` names no path, as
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
TESTS = "[batch]\ntests = 'python3 -m pytest -q -p work_items -p no:cacheprovider'\n"   # the ids after it alone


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
    _reach().make_tests(step)
    step.context["delivery"] = TESTS
    text = "".join(form % n for n, form in alone.items())
    layout.located(step.repo).scenario_test(_reach().CAPABILITY).write_text(text)


@first("ThenDoes", "name")
@first("ThenDoesNot", "name")
def names_alone(step):
    """`the batches service names the scenario s2`: the review went on and its output names the scenario's test; of a
    scenario that breaks alone too, the review refused and its refusal names the test (r29)."""
    k, name = parts(step)[-1]
    if k != "scenario" or name not in step.context.get("alone", {}):
        return False
    done = step.context["result"]
    refused = step.context["alone"][name] == BROKEN
    assert (done.returncode != 0) == refused, (step.text, done.stdout, done.stderr)
    lay = layout.located(step.repo)
    test = "%s::test_%s" % (lay.relative(lay.scenario_test(_reach().CAPABILITY)), name)
    named = test in (done.stdout + done.stderr)
    assert named == (step.template == "ThenDoes"), (step.text, done.stdout)
