"""The step bindings of the scenarios of evaluations.run in features/evaluations.feature, imported whole by
test_evaluations: an evaluation run is run.py's, in this process, over the home of evaluation_world, whose stand-in
shop program runs each batch as the Givens say (`behaviour`, `made`). The attempts the Givens name are the
evaluation's in its plan's order, the baseline's first; its figures are `NODE_RUN`'s, an agent's budget the task's."""
from evaluation_world import World
from pytest_bdd import given, parsers, then, when

import report

IDENTS = ("greet.baseline.1", "greet.variation.1")     # the evaluation's attempts, in its plan's order
TOOLCHAIN = "langgraph"     # what the stand-in names of the toolchain it misses
BUDGET = 0.5        # the budget of an agent of the task greet (evaluation_world's TASK)
NODE_RUN = {"operation": "implementers.build", "start": "2026-12-16T10:00:00.000+00:00", "outcome": "done",
            "reason": None, "cost": 0.37, "tokens": {"input": 100, "output": 20, "cache read": 5, "cache creation": 1},
            "permission denials": [], "session": "5f0c1e8e-3b6f-4c4a-9d3e-2a7b9c1d0e11", "duration": 12.5}
KILLED = {**NODE_RUN, "outcome": "broken", "reason": "timed out", "cost": None, "tokens": None,
          "session": "7a1d2c3b-0000-4c4a-9d3e-2a7b9c1d0e12"}
ENDED = {**KILLED, "outcome": "done", "reason": None, "session": "8b2e3d4c-0000-4c4a-9d3e-2a7b9c1d0e13"}
QUESTION = {"operation": "implementers.build", "outcome": "refused", "reason": "open question",
            "content": {"question": "Which greeting is meant?"}, "request": {"item": "i1"}}
FIELDS = {"cost": "cost", "session": "session", "duration": "duration", "token": "tokens"}
HELD = {"cost": lambda end: end["cost"], "token": lambda end: end["output_tokens"],
        "session": lambda end: [a["session"] for a in end["agents"]], "duration": lambda end: end["seconds"],
        "budget": lambda end: end["cost"]}
TOLD = {"cost": 0.37, "token": 20, "session": [NODE_RUN["session"]], "duration": 12.5, "budget": BUDGET}
TIMEOUT, SLEEP = 1, 4       # the task's time limit where an attempt exceeds it, and how long its batch's run takes
LIMIT, AGENT_SLEEP = 60, 30     # the task's time limit else, and how long an agent past its time limit would run


def linked(w, subject, kind, positive=True):
    """The things of `kind` a Given says `subject` has, holds, calls for, exceeds or meets."""
    return [o for s, o, said in w["facts"] if s == subject and said == positive and w["kinds"].get(o) == kind]


def said_of(w, kind, other):
    """The facts of a thing of `kind` and a thing of `other`, as (subject, object)."""
    return [(s, o) for s, o, said in w["facts"] if said and w["kinds"].get(s) == kind and w["kinds"].get(o) == other]


def behaviour(w):
    """What the stand-in shop program does: refuse where a toolchain is missing, else fail the provider of each arm's
    first runs as the failed tries say, and log each node run a run log holds with only the figures a Given gives it,
    a killed agent's (with one that ended of itself and told no cost beside it), and the question an attempt has or its
    task calls for."""
    if "missing" in w["states"].values():
        return {"toolchain": "missing"}
    node_runs = [o for _, o in said_of(w, "run log", "node run")]
    logged = [{**NODE_RUN, **{FIELDS[k]: None for k in FIELDS if not linked(w, n, k)}} for n in node_runs]
    if any(w["states"].get(p) == "killed" for _, p in said_of(w, "attempt", "agent process")):
        logged += [KILLED, ENDED]
    if said_of(w, "attempt", "transcript"):
        logged.append(NODE_RUN)
    tries = [t for _, t in said_of(w, "attempt", "try") if w["states"].get(t) == "failed"]
    asks = said_of(w, "attempt", "question") or said_of(w, "standard task", "question")     # asked where one is due
    agent = AGENT_SLEEP if said_of(w, "agent process", "time limit") else 0 if w.get("starts") else None
    return {"node runs": logged, "provider failed": len(tries), "sleep": SLEEP if said_of(w, "attempt", "time limit")
            else 0, "runs": [QUESTION] if asks else [], "agent": agent}


def made(w, tmp_path):
    """The home the Givens describe."""
    due = bool(said_of(w, "standard task", "question"))
    late = said_of(w, "attempt", "time limit") or said_of(w, "agent process", "time limit")
    home = World(tmp_path, timeout=TIMEOUT if late else LIMIT, due=due,
                 spend_limit=1 if said_of(w, "attempt", "spend limit") else 10, meets="unmet" not in w)
    home.behave(behaviour(w))
    for t, _ in said_of(w, "transcript", "checkout"):      # one of the session of NODE_RUN, reading the home's task
        w["transcripts"][t] = home.transcript(NODE_RUN["session"], home.home / "tasks" / "greet" / "task.toml")
    return home


def ident_of(w, a):
    return IDENTS[[n for n, kind in w["kinds"].items() if kind == "attempt"].index(a)]


def end_of(w, a):
    return w["home"].kept()[ident_of(w, a)]


def judged(w):
    """{ident: the attempt as the evaluation judges it, its state and result}."""
    plan, ends, _ = report.held(w["home"].folder)
    return {"%s.%s.%d" % (a["task"], a["arm"], a["attempt"]): a for a in report.compared(plan, ends)["attempts"]}


@given(parsers.re(r"^the (?P<what>presence|ending|provider) of the (?P<kind>toolchain|agent process|try) (?P<t>\w+) "
                  r"is `(?P<value>[a-z]+)`$"))
def a_value(world, what, kind, t, value):
    assert world["kinds"][t] == kind
    world["states"][t] = value


@given(parsers.re(r"^no try of the attempt (?P<a>\w+) whose provider is `answered` exists$"))
def no_answered_try(world, a):
    assert world["kinds"][a] == "attempt" and all(world["states"].get(t) == "failed"
                                                 for t in linked(world, a, "try"))


@when(parsers.re(r"^the person runs the evaluation (?P<e>\w+)$"))
def runs_evaluation(world, e, tmp_path, monkeypatch, capsys):
    assert world["kinds"][e] == "evaluation"
    evaluation_run(world, tmp_path, monkeypatch, capsys)


def evaluation_run(world, tmp_path, monkeypatch, capsys):
    """The evaluation the Givens describe, run."""
    home = world["home"] = made(world, tmp_path)
    if said_of(world, "plan", "difference"):       # a first run begins the plan, and the task is changed since
        assert home.run(monkeypatch, capsys)[0] == 0
        home.changed("tasks/greet/task.toml", "easy", "hard")
    world["code"], world["out"], world["err"] = home.run(monkeypatch, capsys)


@then(parsers.re(r"^the shop program runs the batch (?P<b>\w+)$"))
def runs_batch(world, b):
    ran = world["home"].requests("work", "batch", "run")
    assert world["code"] == 0 and len(ran) > len(world["batches"]), (world["out"], world["err"], ran)
    world["batches"][b] = None     # which of them, the attempt that has it says


@then(parsers.re(r"^the attempt (?P<a>\w+) has the batch (?P<b>\w+)$"))
def has_batch(world, a, b):
    """The batch of the attempt's last try, which followed one try for each of its failed ones."""
    end, arm = end_of(world, a), ident_of(world, a).split(".")[1]
    mine = [c for c in world["home"].requests("work", "batch", "run") if c["arm"] == arm]
    failed = [t for t in linked(world, a, "try") if world["states"].get(t) == "failed"]
    assert world["batches"][b] is None and end["batch"] not in world["batches"].values(), world["batches"]
    assert len(mine) == len(failed) + 1 and mine[-1]["argv"][3] == end["batch"], (end, mine)
    world["batches"][b] = end["batch"]


@then(parsers.re(r"^the attempt (?P<a>\w+) holds the (?P<kind>cost|token|session|duration|budget) (?P<x>\w+)$"))
def holds(world, a, kind, x):
    assert world["kinds"][x] == kind and world["code"] == 0, (world["out"], world["err"])
    assert HELD[kind](end_of(world, a)) == TOLD[kind], end_of(world, a)
    world["held"][x] = ident_of(world, a)


@then(parsers.re(r"^the evaluations service keeps the (?P<kind>cost|token|session|duration|budget|checkout|time limit) "
                  r"(?P<x>\w+)$"))
def keeps(world, kind, x):
    """What the attempt holding `x` holds, else what an agent process holding it holds (`held` its check of the
    attempt's end)."""
    ident, check = world["held"][x] if isinstance(world["held"][x], tuple) else (world["held"][x], None)
    [end] = [e for e in world["home"].recorded() if "%s.%s.%d" % (e["task"], e["arm"], e["attempt"]) == ident]
    assert check(end) if check else HELD[kind](end) == TOLD[kind], end


@then("the evaluations service refuses this request")
def refuses(world):
    assert world["code"] == 1 and "outcome: refused" in world["out"], (world["out"], world["err"])


@then(parsers.re(r"^the evaluations service names the toolchain (?P<t>\w+)$"))
def names_toolchain(world, t):
    assert world["kinds"][t] == "toolchain" and world["home"].requests("work", "batch", "run")
    assert TOOLCHAIN in world["err"].partition("refused: ")[2], world["err"]


@then(parsers.re(r"^the evaluations service names the difference (?P<d>\w+)$"))
def names_difference(world, d):
    assert world["kinds"][d] == "difference"
    assert "the standard task greet" in world["err"].partition("refused: ")[2], world["err"]


@then(parsers.re(r"^the evaluations service names the transcript (?P<t>\w+)$"))
def names_transcript(world, t):
    [a] = [s for s, o in said_of(world, "attempt", "transcript") if o == t]
    assert str(world["transcripts"][t]) in (end_of(world, a)["reason"] or ""), end_of(world, a)


@then(parsers.re(r"^the evaluations service sets the state of the attempt (?P<a>\w+) to `(?P<value>[a-z ]+)`$"))
def sets_state(world, a, value):
    assert world["code"] == 0, (world["out"], world["err"])
    assert judged(world)[ident_of(world, a)]["state"] == value, judged(world)[ident_of(world, a)]


def run_result(world, a):
    """The result the evaluation run sets of the attempt `a`."""
    assert world["code"] == 0, (world["out"], world["err"])
    return judged(world)[ident_of(world, a)]["result"]


__all__ = [n for n in dir() if n.startswith("pytestbdd_")] + ["linked", "run_result"]
