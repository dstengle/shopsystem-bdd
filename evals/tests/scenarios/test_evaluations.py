"""The step bindings of features/evaluations.feature: the evaluation the Givens describe is made as the attempts of two
arms and compared by measure_evaluation in this process (the operation evaluations.compare is withheld from the CLI);
the Thens read off what it returns.

Beside the attempts a scenario names, each arm is given enough of the same standard task that no verdict is
inconclusive without the rule the scenario is of: the baseline's all passed at $0.50 and 60 s, the variation's all
passed at $0.10 and 120 s, so quality holds, cost is better and duration worse (`SETTLED`). The attempts a scenario
names are the variation's.

An evaluation run (evaluations.run is withheld from the CLI too) is run.py's, in this process: its steps are
evaluation_runs', and those of an agent it starts (evaluations.start, withheld too) evaluation_agents'."""
import pytest
from evaluation_agents import *  # noqa: F403 (the steps of evaluations.start)
from evaluation_nodes import *  # noqa: F403 (the steps of an arm's node settings)
from evaluation_reviews import *  # noqa: F403 (the steps of a review task, and reviewed)
from evaluation_reviews import reviewed
from evaluation_runs import *  # noqa: F403 (the steps of evaluations.run, and linked)
from evaluation_runs import linked, run_result
from pytest_bdd import given, parsers, scenarios, then, when

import measure_evaluation

scenarios("evaluations.feature")

ENOUGH, SEED, MARGIN = 20, 7, 20
FIGURES = {"baseline": {"cost": 0.5, "seconds": 60.0}, "variation": {"cost": 0.1, "seconds": 120.0}}
SETTLED = {"quality": "holds", "cost": "better", "duration": "worse"}
KINDS = "variation|evaluation|baseline|standard task|arm|attempt|verdict|question|hidden check|batch|run log|node run" \
        "|cost|session|duration|token|toolchain|agent process|budget|spend limit|time limit|plan|difference|try" \
        "|transcript|checkout|graph node|reply|agent model|agent effort|acceptance|prepared change|planted finding" \
        "|review finding|recall|precision|evaluation file|key|plugin|node setting"
SUBJECTS = "evaluation|standard task|arm|attempt|batch|run log|node run|agent process|plan|transcript" \
           "|prepared change|hidden check|variation|baseline|evaluation file"


@pytest.fixture
def world():
    return {"kinds": {}, "facts": [], "states": {}, "returned": [], "measures": {}, "batches": {}, "held": {},
            "transcripts": {}}


def made(ident, arm, **more):
    return {"task": "s1", "arm": arm, "attempt": ident, "state": "finished", "passed": True, "asked": False,
            **FIGURES[arm], **more}


def evaluation(w):
    """(the standard tasks, the attempts) the Givens describe. Where a question is due, a named attempt meets its
    hidden check when a Given says so; where none is, it meets it whatever it asked, so that its question alone fails
    it. Where a Given names an arm, its attempts are the named alone and not passed, so that with one more its quality
    is worse."""
    due = bool(linked(w, "s1", "question"))
    few = any(kind == "arm" for kind in w["kinds"].values())
    named = [made(n, "variation", state=w["states"].get(n, "finished"), asked=bool(linked(w, n, "question")),
                  question=next(iter(linked(w, n, "question")), None),
                  passed=bool(linked(w, n, "hidden check")) if due else not few, **reviewed(w, "variation"))
             for n, kind in w["kinds"].items() if kind == "attempt"]
    beside = [made(k, arm, **reviewed(w, arm)) for arm in FIGURES if arm == "baseline" or not few
              for k in range(1, ENOUGH + 1)]
    return {"s1": {"question_due": due, "unit": w.get("unit", "graph")}}, beside + named


def compared(tasks, attempts):
    return measure_evaluation.compared(tasks, attempts, MARGIN, SEED)


def standings(found):
    return {m: (found.get(m) or {}).get("verdict") for m in SETTLED}


@given(parsers.re(r"^an? (?P<kind>%s) (?P<name>\w+)$" % KINDS))
def a_thing(world, kind, name):
    world["kinds"][name] = kind


@given(parsers.re(r"^the (?P<kind>%s) (?P<s>\w+) (?P<verb>has|holds|calls for|meets|exceeds|escapes|does not have) "
                  r"the (?P<other>[a-z ]+) (?P<o>\w+)$" % SUBJECTS))
def a_fact(world, kind, s, verb, other, o):
    assert world["kinds"][s] == kind and world["kinds"][o] == other
    world["facts"].append((s, o, verb != "does not have"))


@given(parsers.re(r"^the (?:standard task|attempt) (?P<s>\w+) (?P<absent>calls for no question|meets no hidden check"
                  r"|has no try|has no question|exceeds no spend limit)$"))
def no_fact(world, s, absent):
    """Names no second thing, and is no fact: the absence of one. An attempt of a run that meets no hidden check is
    given a check it fails (`unmet`)."""
    assert s in world["kinds"]
    if absent == "meets no hidden check":
        world["unmet"] = True


@given(parsers.re(r"^the state of the attempt (?P<a>\w+) is `(?P<state>[a-z ]+)`$"))
def a_state(world, a, state):
    world["states"][a] = state


@when(parsers.re(r"^the person compares the variation (?P<v>\w+) with the baseline (?P<b>\w+)$"))
def compares(world, v, b):
    assert (world["kinds"][v], world["kinds"][b]) == ("variation", "baseline")
    world["other"] = compared({"s1": {"question_due": False}},      # of another evaluation, compared before this one
                              [made(k, arm) for arm in FIGURES for k in range(1, ENOUGH + 1)])
    world["tasks"], world["attempts"] = evaluation(world)
    world["found"] = compared(world["tasks"], world["attempts"])


@then(parsers.re(r"^the evaluation (?P<e>\w+) has the (?P<measure>quality|cost|duration) (?P<x>\w+)$"))
def has_measure(world, e, measure, x):
    assert world["kinds"][e] == "evaluation" and world["found"].get(measure), world["found"]
    world["measures"][x] = measure


@then(parsers.re(r"^the evaluations service returns the verdict (?P<v>\w+)$"))
def returns(world, v):
    world["returned"].append(v)
    assert len(world["returned"]) <= len(SETTLED) and all(standings(world["found"]).values()), world["found"]


@then(parsers.re(r"^the (?P<measure>quality|cost|duration) (?P<x>\w+) has the verdict (?P<v>\w+)$"))
def has_verdict(world, measure, x, v):
    assert world["measures"][x] == measure and v in world["returned"]
    assert standings(world["found"])[measure] == SETTLED[measure], world["found"]


@then(parsers.re(r"^the evaluations service (?P<said>sets|does not set) the standing of the verdict (?P<v>\w+) "
                 r"to `(?P<value>[a-z ]+)`$"))
def sets_standing(world, said, v, value):
    assert world["kinds"][v] == "verdict"
    if said == "does not set":        # the verdict of an evaluation that was not compared
        assert ("e1", v, False) in world["facts"] and standings(world["other"]) == SETTLED, world["other"]
        return
    assert ("e1", v, True) in world["facts"] and set(standings(world["found"]).values()) == {value}, world["found"]
    fifth = compared(world["tasks"], [*world["attempts"], made("fifth", "variation", passed=False)])
    assert value not in standings(fifth).values(), fifth        # of five attempts each settles another standing


@then(parsers.re(r"^the evaluations service sets the result of the attempt (?P<a>\w+) to `(?P<value>[a-z ]+)`$"))
def sets_result(world, a, value):
    if "home" in world:       # of an evaluation run
        assert run_result(world, a) == value
        return
    found = world["found"]
    assert [x["result"] for x in found["attempts"] if x["attempt"] == a] == [value], found


@then(parsers.re(r"^the evaluations service names the attempt (?P<a>\w+)$"))
def names(world, a):
    assert [x["attempt"] for x in world["found"]["named"]] == [a], world["found"]


@then(parsers.re(r"^the evaluations service names the question (?P<q>\w+)$"))
def names_question(world, q):
    """The question named is the one its attempt asked, the text it holds, and named for the person to confirm."""
    assert world["kinds"][q] == "question"
    assert [x["question"] for x in world["found"].get("questions", [])] == [q], world["found"]


@then(parsers.re(r"^the evaluations service returns the result of the attempt (?P<a>\w+)$"))
def returns_result(world, a):
    """Beside its question, the result of the attempt that asked it: its check's answer, given to the person."""
    found = world["found"]
    result = [x["result"] for x in found["attempts"] if x["attempt"] == a]
    assert result and result[0] is not None, found
    assert [(x["attempt"], x["result"]) for x in found.get("questions", [])] == [(a, result[0])], found
