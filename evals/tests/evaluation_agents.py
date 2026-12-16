"""The step bindings of the scenarios of evaluations.start in features/evaluations.feature, imported whole by
test_evaluations: the stand-in shop program of evaluation_world starts one agent in each attempt's batch run, by the
name `claude`, which evals' wrapper (agent_call) answers first on the attempt's PATH; behind it stands evaluation_world's
agent program, which keeps how it was started (`World.agents`). An agent process is the one of the attempt that has it:
how it was started, and what the attempt's end keeps of it (`processes`)."""
import os
from pathlib import Path

from evaluation_runs import BUDGET, LIMIT, end_of, evaluation_run, ident_of, said_of
from pytest_bdd import parsers, then, when


def attempt_of(w, p):
    [a] = [s for s, o in said_of(w, "attempt", "agent process") if o == p]
    return a


def started(w, p):
    """(how the agent program was started, what the attempt's end keeps of it) of the agent process `p`."""
    end = end_of(w, attempt_of(w, p))
    [kept] = end["processes"]
    [call] = [c for c in w["home"].agents() if kept["session"] in c["argv"]]
    return call, kept


def after(argv, option):
    """The values given to `option`, each time it is given."""
    return [argv[i + 1] for i, a in enumerate(argv[:-1]) if a == option]


def denied(argv):
    """The folders the agent is denied reading: `Read(/<folder>/**)` after --disallowedTools."""
    at = argv.index("--disallowedTools")
    return [Path(a[len("Read("):-len("/**)")]) for a in argv[at + 1:] if a.startswith("Read(")]


def kept_process(ident, check):
    """A check of the agent process the end of the attempt `ident` keeps, for `keeps`."""
    return ident, lambda end: len(end["processes"]) == 1 and check(end["processes"][0])


@when(parsers.re(r"^the shop program starts the agent process (?P<p>\w+)$"))
def starts(world, p, tmp_path, monkeypatch, capsys):
    assert world["kinds"][p] == "agent process" and attempt_of(world, p)
    world["starts"] = p
    evaluation_run(world, tmp_path, monkeypatch, capsys)
    assert world["code"] == 0, (world["out"], world["err"])


@then(parsers.re(r"^the agent process (?P<p>\w+) holds the (?P<kind>budget|session|checkout|time limit) (?P<x>\w+)$"))
def holds_of_agent(world, p, kind, x):
    """The agent program was started by evals' wrapper, which took its settings from what it passed on, with what
    the attempt gives: its budget in place of the shop program's, its session, no folder of its checkout denied, and
    its time limit, within which it ended."""
    assert world["kinds"][x] == kind
    call, kept = started(world, p)
    ident = ident_of(world, attempt_of(world, p))
    assert call["settings"] == [], call
    if kind == "budget":
        assert [float(b) for b in after(call["argv"], "--max-budget-usd")] == [BUDGET], call
        world["held"][x] = kept_process(ident, lambda k: k["budget"] == BUDGET)
    elif kind == "session":
        [session] = after(call["argv"], "--session-id")
        assert session == kept["session"], (call, kept)
        world["held"][x] = kept_process(ident, lambda k: k["session"] == session)
    elif kind == "checkout":
        checkout, folders = Path(call["cwd"]), denied(call["argv"])
        assert checkout == Path(kept["checkout"]) and world["home"].home in folders, (call, kept)
        assert not any(checkout == d or d in checkout.parents for d in folders), (call, folders)
        world["held"][x] = kept_process(ident, lambda k: Path(k["checkout"]) == checkout)
    else:
        assert kept["time limit"] == LIMIT and kept["ending"] == "ended" and kept["seconds"] < LIMIT, kept
        world["held"][x] = kept_process(ident, lambda k: k["time limit"] == LIMIT)


@then(parsers.re(r"^the evaluations service sets the ending of the agent process (?P<p>\w+) to `(?P<value>[a-z]+)`$"))
def sets_ending(world, p, value):
    """The ending the attempt's end keeps; an agent killed runs no more, and was killed well before it would end."""
    assert world["code"] == 0, (world["out"], world["err"])
    call, kept = started(world, p)
    assert kept["ending"] == value, kept
    if value == "killed":
        assert kept["seconds"] < 15, kept
        try:
            os.kill(call["pid"], 0)
            alive = True
        except ProcessLookupError:
            alive = False
        assert not alive, call


__all__ = [n for n in dir() if n.startswith("pytestbdd_")]
