"""features/evaluations.feature (i1480): the evaluation the Givens describe made as the attempts of two arms, compared by
measure_evaluation in this process (its operation is withheld from the CLI), and the Thens read off what it returns.

Beside the attempts a scenario names, each arm is given enough of the same standard task that no verdict is inconclusive
without the rule the scenario is of: the baseline's all passed at $0.50 and 60 s, the variation's all passed at $0.10
and 120 s, so quality holds, cost is better and duration worse (`SETTLED`). A handler takes a step only in a scenario
of the evaluations capability (`mine`) and passes on every other."""
import re
import sys

from vocab import handler

W = sys.modules["shop_work_queue_world"]
ENOUGH, SEED, MARGIN = 20, 7, 20
FIGURES = {"baseline": {"cost": 0.5, "seconds": 60.0}, "variation": {"cost": 0.1, "seconds": 120.0}}
SETTLED = {"quality": "holds", "cost": "better", "duration": "worse"}
OWNED = re.compile(r"^the (quality|cost|duration) \w+ has the verdict (\w+)$")


def mine(step):
    return sys.modules["vocab"].vocab4.requested.capability(step.request.node) == "evaluations"


def world(step):
    return step.context.setdefault("evaluations", {"kinds": {}, "facts": [], "states": {}})


def linked(w, subject, kind, positive=True):
    """The things of `kind` a Given says `subject` has, holds or calls for."""
    return [o for s, o, said in w["facts"] if s == subject and said == positive and w["kinds"].get(o) == kind]


@W.local("GivenK")
@W.local("GivenDoes")
@W.local("GivenDoesNot")
def given(step):
    if not mine(step):
        return False
    w = world(step)
    if step.template == "GivenK":
        w["kinds"][step.names[0]] = step.kind
    else:       # `the standard task s1 calls for no question` names no second thing, and is no fact
        w["facts"] += [(step.names[0], o, step.template == "GivenDoes") for o in step.names[1:]]
    return None


@W.local("GivenK_A", "attempt")
def state(step):
    if not mine(step):
        return False
    world(step)["states"][step.names[0]] = step.values[0].strip("`")
    return None


def made(ident, arm, **more):
    return {"task": "s1", "arm": arm, "attempt": ident, "state": "finished", "passed": True, "asked": False,
            **FIGURES[arm], **more}


def evaluation(w):
    """(the standard tasks, the attempts) the Givens describe. Where a question is due, a named attempt meets its
    hidden check when a Given says so; where none is, it meets it whatever it asked, so that its question alone fails it.
    An arm's few attempts are not passed, so that with one more its quality is worse."""
    due = bool(linked(w, "s1", "question"))
    few = [a for a, kind in w["kinds"].items() if kind == "arm"]        # the arm whose attempts are the named alone
    named = [made(n, "variation", state=w["states"].get(n, "finished"), asked=bool(linked(w, n, "question")),
                  passed=bool(linked(w, n, "hidden check")) if due else not few) for n, kind in w["kinds"].items() if kind == "attempt"]
    beside = [made(k, arm) for arm in FIGURES if arm == "baseline" or not few for k in range(1, ENOUGH + 1)]
    return {"s1": {"question_due": due}}, beside + named


def compared(tasks, attempts):
    # imported here, since `features vocab --check` loads this file beside the base's scripts
    import measure_evaluation
    return measure_evaluation.compared(tasks, attempts, MARGIN, SEED)


def standings(found):
    return {m: (found.get(m) or {}).get("verdict") for m in SETTLED}


@W.local("WhenRequests")
def compares(step):
    if not mine(step):
        return False
    w = world(step)
    w["other"] = compared({"s1": {"question_due": False}},      # of another evaluation, compared before this one
                          [made(k, arm) for arm in FIGURES for k in range(1, ENOUGH + 1)])
    w["tasks"], w["attempts"] = evaluation(w)
    w["found"] = compared(w["tasks"], w["attempts"])
    return None


@W.local("ThenReturns")
def returns(step):
    """The measurement service returns the verdict v2: the verdict of the measure a later step says has it."""
    if not mine(step):
        return False
    w = world(step)
    said = [s.name for s in sys.modules["vocab"].vocab4.requested.scenario(step.request.node).steps]
    owner = next(m.group(1) for m in map(OWNED.match, said) if m and m.group(2) == step.names[0])
    assert standings(w["found"])[owner] == SETTLED[owner], w["found"]
    return None


# a return re-keyed for the CLI's handlers (requested.THENS) is tried as a print, then as a write
W.local("ThenPrints")(returns)


@W.local("ThenDoes")
@W.local("ThenDoesNot")
def does(step):
    """The evaluation e1 has the quality q1; the quality q1 has the verdict v2; the service sets the standing of a verdict
    or the result of an attempt, or names an attempt."""
    if not mine(step):
        return False
    w, positive = world(step), step.template == "ThenDoes"
    found, value = w["found"], step.values[0].strip("`") if step.values else None
    owned = OWNED.match(step.text)
    if step.term == "set" and "the standing of the verdict" in step.text:
        if not positive:        # the verdict of an evaluation that was not compared
            assert standings(w["other"]) == SETTLED, w["other"]
            return None
        assert w["kinds"][step.names[0]] == "verdict" and set(standings(found).values()) == {value}, found
        fifth = compared(w["tasks"], [*w["attempts"], made("fifth", "variation", passed=False)])
        assert value not in standings(fifth).values(), fifth        # of five attempts each settles another standing
    elif step.term == "set" and "the result of the attempt" in step.text and positive:
        assert [a["result"] for a in found["attempts"] if a["attempt"] == step.names[0]] == [value], found
    elif step.term == "name" and positive:
        assert [a["attempt"] for a in found["named"]] == step.names, found
    elif owned and positive:
        assert standings(found)[owned.group(1)] == SETTLED[owned.group(1)], found
    elif step.term in ("has", "have") and step.names[0] == "e1" and positive:
        assert found.get(step.nps[-1].split()[1]), found
    else:
        return False
    return None


@handler("WhenRequests", "measurement.compare arms")
def untaken(step):
    """The service's key of its request, which `features vocab --check` reads: what is left when the local above takes no
    step."""
    raise AssertionError("no handler of this scenario's feature took the step: %s" % step.text)
