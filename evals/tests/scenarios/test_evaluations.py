"""The step bindings of features/evaluations.feature: the evaluation the Givens describe is made as the attempts of two
arms and compared by measure_evaluation in this process (the operation evaluations.compare is withheld from the CLI);
the Thens read off what it returns.

Beside the attempts a scenario names, each arm is given enough of the same standard task that no verdict is
inconclusive without the rule the scenario is of: the baseline's all passed at $0.50 and 60 s, the variation's all
passed at $0.10 and 120 s, so quality holds, cost is better and duration worse (`SETTLED`). The attempts a scenario
names are the variation's.

An evaluation run (evaluations.run is withheld from the CLI too) is run.py's, in this process, over the home of
evaluation_world, whose stand-in shop program runs each batch as the Givens say (`behaviour`). The attempts the Givens
name are the evaluation's in its plan's order, the baseline's first; its figures are `NODE_RUN`'s."""
import pytest
from evaluation_world import World
from pytest_bdd import given, parsers, scenarios, then, when

import measure_evaluation

scenarios("evaluations.feature")

ENOUGH, SEED, MARGIN = 20, 7, 20
FIGURES = {"baseline": {"cost": 0.5, "seconds": 60.0}, "variation": {"cost": 0.1, "seconds": 120.0}}
SETTLED = {"quality": "holds", "cost": "better", "duration": "worse"}
KINDS = "variation|evaluation|baseline|standard task|arm|attempt|verdict|question|hidden check|batch|run log|node run" \
        "|cost|session|duration|token|toolchain"


@pytest.fixture
def world():
    return {"kinds": {}, "facts": [], "states": {}, "returned": [], "measures": {}, "batches": {}, "held": {}}


def linked(w, subject, kind, positive=True):
    """The things of `kind` a Given says `subject` has, holds, calls for or meets."""
    return [o for s, o, said in w["facts"] if s == subject and said == positive and w["kinds"].get(o) == kind]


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
                  passed=bool(linked(w, n, "hidden check")) if due else not few)
             for n, kind in w["kinds"].items() if kind == "attempt"]
    beside = [made(k, arm) for arm in FIGURES if arm == "baseline" or not few for k in range(1, ENOUGH + 1)]
    return {"s1": {"question_due": due}}, beside + named


def compared(tasks, attempts):
    return measure_evaluation.compared(tasks, attempts, MARGIN, SEED)


def standings(found):
    return {m: (found.get(m) or {}).get("verdict") for m in SETTLED}


@given(parsers.re(r"^an? (?P<kind>%s) (?P<name>\w+)$" % KINDS))
def a_thing(world, kind, name):
    world["kinds"][name] = kind


@given(parsers.re(r"^the (?P<kind>evaluation|standard task|arm|attempt|batch|run log|node run) (?P<s>\w+) "
                  r"(?P<verb>has|holds|calls for|meets|does not have) the (?P<other>[a-z ]+) (?P<o>\w+)$"))
def a_fact(world, kind, s, verb, other, o):
    assert world["kinds"][s] == kind and world["kinds"][o] == other
    world["facts"].append((s, o, verb != "does not have"))


@given(parsers.re(r"^the (?:standard task|attempt) (?P<s>\w+) (?:calls for no question|meets no hidden check)$"))
def no_fact(world, s):
    """Names no second thing, and is no fact: the absence of one."""
    assert s in world["kinds"]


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
    found = world["found"]
    assert [x["result"] for x in found["attempts"] if x["attempt"] == a] == [value], found


@then(parsers.re(r"^the evaluations service names the attempt (?P<a>\w+)$"))
def names(world, a):
    assert [x["attempt"] for x in world["found"]["named"]] == [a], world["found"]


IDENTS = ("greet.baseline.1", "greet.variation.1")     # the evaluation's attempts, in its plan's order
TOOLCHAIN = "langgraph"     # what the stand-in names of the toolchain it misses
NODE_RUN = {"operation": "implementers.build", "start": "2026-12-16T10:00:00.000+00:00", "outcome": "done",
            "reason": None, "cost": 0.37, "tokens": {"input": 100, "output": 20, "cache read": 5, "cache creation": 1},
            "permission denials": [], "session": "5f0c1e8e-3b6f-4c4a-9d3e-2a7b9c1d0e11", "duration": 12.5}
FIELDS = {"cost": "cost", "session": "session", "duration": "duration", "token": "tokens"}
HELD = {"cost": lambda end: end["cost"], "token": lambda end: end["output_tokens"],
        "session": lambda end: [a["session"] for a in end["agents"]], "duration": lambda end: end["seconds"]}
TOLD = {"cost": 0.37, "token": 20, "session": [NODE_RUN["session"]], "duration": 12.5}


def behaviour(w):
    """What the stand-in shop program does: refuse where a toolchain is missing, else log each node run a run log
    holds, with only the figures a Given gives it."""
    if "missing" in w["states"].values():
        return {"toolchain": "missing"}
    node_runs = [n for n, kind in w["kinds"].items() if kind == "node run" and any(
        o == n and w["kinds"].get(s) == "run log" for s, o, said in w["facts"] if said)]
    return {"node runs": [{**NODE_RUN, **{FIELDS[k]: None for k in FIELDS if not linked(w, n, k)}}
                          for n in node_runs]}


def ident_of(w, a):
    return IDENTS[[n for n, kind in w["kinds"].items() if kind == "attempt"].index(a)]


@given(parsers.re(r"^the presence of the toolchain (?P<t>\w+) is `(?P<value>[a-z]+)`$"))
def a_presence(world, t, value):
    assert world["kinds"][t] == "toolchain"
    world["states"][t] = value


@when(parsers.re(r"^the person runs the evaluation (?P<e>\w+)$"))
def runs_evaluation(world, e, tmp_path, monkeypatch, capsys):
    assert world["kinds"][e] == "evaluation"
    home = World(tmp_path)
    home.behave(behaviour(world))
    world["home"] = home
    world["code"], world["out"], world["err"] = home.run(monkeypatch, capsys)


@then(parsers.re(r"^the shop program runs the batch (?P<b>\w+)$"))
def runs_batch(world, b):
    ran = world["home"].requests("work", "batch", "run")
    assert world["code"] == 0 and len(ran) > len(world["batches"]), (world["out"], world["err"], ran)
    world["batches"][b] = None     # which of them, the attempt that has it says


@then(parsers.re(r"^the attempt (?P<a>\w+) has the batch (?P<b>\w+)$"))
def has_batch(world, a, b):
    end = world["home"].kept()[ident_of(world, a)]
    ran = {(c["argv"][3], c["cwd"]) for c in world["home"].requests("work", "batch", "run")}
    assert world["batches"][b] is None and end["batch"] not in world["batches"].values(), world["batches"]
    assert [cwd for batch, cwd in ran if batch == end["batch"]], (end, ran)
    world["batches"][b] = end["batch"]


@then(parsers.re(r"^the attempt (?P<a>\w+) holds the (?P<kind>cost|token|session|duration) (?P<x>\w+)$"))
def holds(world, a, kind, x):
    assert world["kinds"][x] == kind and world["code"] == 0, (world["out"], world["err"])
    end = world["home"].kept()[ident_of(world, a)]
    assert HELD[kind](end) == TOLD[kind], end
    world["held"][x] = ident_of(world, a)


@then(parsers.re(r"^the evaluations service keeps the (?P<kind>cost|token|session|duration) (?P<x>\w+)$"))
def keeps(world, kind, x):
    [end] = [e for e in world["home"].recorded() if "%s.%s.%d" % (e["task"], e["arm"], e["attempt"]) == world["held"][x]]
    assert HELD[kind](end) == TOLD[kind], end


@then("the evaluations service refuses this request")
def refuses(world):
    assert world["code"] == 1 and "outcome: refused" in world["out"], (world["out"], world["err"])


@then(parsers.re(r"^the evaluations service names the toolchain (?P<t>\w+)$"))
def names_toolchain(world, t):
    assert world["kinds"][t] == "toolchain" and world["home"].requests("work", "batch", "run")
    assert TOOLCHAIN in world["err"].partition("refused: ")[2], world["err"]
