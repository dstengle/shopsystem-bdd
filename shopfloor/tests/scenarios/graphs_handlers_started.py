"""features/graphs.feature's run of a graph the person starts (graphs r60-r62, i1295): the specification service's
side of the graph runner, the `main` of a program spec_program_source writes, which runs the graph with the objects
the person's request names (`--inputs`) and keeps the node runs of the run it gets back, finished or refused.

A graph started with a shared referent and a trigger referent (r60) leaves its entry on a transition binding a note
and holding the precondition that the note is a draft, to `notes.file`, then fans out over the notes of the notebook
the trigger names to `notes.label`, so the run finishes only when its request names both, the draft note and its
notebook (graph_runner_programs' `NOTES`). A graph the runner completes or refuses (r61, r62) is graph_runner_world's
chain of an agent node per node run the graph has, then a last node that gives back `done`, which an exit takes, or
`failed`, which no transition takes. The Givens are graphs_handlers'; a handler takes a step only in a scenario of the
graphs capability that starts a graph or names the graph runner (`mine`), and passes on every other; this module
loads after graphs_handlers, so its handlers are tried first."""
import sys

from vocab import handler

W = sys.modules["shop_work_queue_world"]
G = sys.modules[next(n for n, m in list(sys.modules.items())
                     if n.startswith("shop_handlers_") and getattr(m, "__file__", "").endswith("graphs_handlers.py"))]
X = sys.modules["shop_graph_runner_world"]
P = sys.modules["shop_graph_runner_programs"]
LAST = "notes.archive"


def mine(step):
    return G.mine(step) and any(n.startswith(("the person starts the graph", "the graph runner "))
                                for n in X.names(step))


def world(step):
    """graph_runner_world's world, holding the Givens graphs_handlers kept."""
    w, given = X.world(step), G.world(step)
    w["kinds"], w["facts"] = given["kinds"], given["facts"]
    return w


def started(w):
    """(program, inputs, notes) of a graph started with the draft note and its notebook."""
    note, notebook = P.NOTES[0]["id"], P.NOTES[0]["of"][0]
    w["bound"].update({n: note for n, k in w["kinds"].items() if k == "shared referent"})
    w["bound"].update({n: notebook for n, k in w["kinds"].items() if k == "trigger referent"})
    w["bound"]["_reached"] = P.REACHED
    bound = {"requirement": "notebook#r1", "leaves": P.ENTRY, "reaches": P.REACHED, "exit": None, "outcome": None,
             "reason": None, "fan-outs": [], "forwards": [], "binds": [{"ref": P.NOTE["ref"], "kind": "note"}],
             "condition": {"logic": P.DRAFT}}
    fan = {"requirement": "notebook#r2", "leaves": P.REACHED, "reaches": P.FANNED, "exit": None, "outcome": "done",
           "reason": None, "fan-outs": [P.ranges([P.OF])], "forwards": [], "names": [P.NOTEBOOK]}
    nodes = [X.script(P.ENTRY), X.script(P.REACHED), X.script(P.FANNED, parameters=P.TAKES)]
    program = P.graph(P.ENTRY, nodes, [bound, fan, X.exit_of(P.FANNED)], P.READ)
    return program, {"note": note, "notebook": notebook}, P.NOTES


@W.local("WhenRequests")
def starts(step):
    """The person starts the graph g1 with the shared referent s1 and the trigger referent t1: the program run as
    `python3 <program> --inputs {"note": ..., "notebook": ...}`."""
    if not mine(step):
        return False
    w = world(step)
    X.run(step, *started(w))
    return None


@W.local("WhenHappens")
def replies(step):
    """The graph runner completes (or refuses) the request to run the graph g1: the chain run, its last node giving
    back `done`, which an exit takes, or `failed`, which no transition takes."""
    if not mine(step) or step.term not in ("complete", "refuse"):
        return False
    w = world(step)
    agents, transitions = X.linked(X.chain(step, w), LAST)
    completes = step.term == "complete"
    nodes = agents + [X.script(LAST, "done" if completes else P.FAILED)]
    transitions += [X.exit_of(LAST)] if completes else []
    X.run(step, P.graph(nodes[0]["operation"], nodes, transitions))
    w["completes"] = completes
    return None


@W.local("ThenDoes")
@W.local("ThenDoesNot")
def started_then(step):
    """The specification service runs the graph g1 with the shared referent s1 and the trigger referent t1: the run
    finished with its request naming both, the draft note's node run and one of the node the fan-out reaches for each
    note of the notebook, the draft note's alone. The specification service keeps (does not keep) the node run n1:
    the run finished, or refused where the runner refuses it, with the node run among its node runs (or not)."""
    if not mine(step):
        return False
    w, positive = X.world(step), step.template == "ThenDoes"
    ran = w["ran"]
    if step.term == "run" and positive:
        assert ran.get("outcome") != "refused", ran
        named = [w["bound"][n] for n in step.names[1:]]
        assert sorted((ran.get("inputs") or {}).values()) == sorted(named), (named, ran)
        fanned = [r["arguments"] for r in ran.get("runs") or [] if r["node"] == P.FANNED]
        assert fanned == [[P.NOTES[0]["id"]]] and X.kept(w, "_reached"), ran
    elif step.term in X.keeps():
        assert (ran.get("outcome") == "refused") != w["completes"], ran
        X.kept(w, step.names[-1], positive)
    else:
        return False
    return None


@handler("WhenRequests", "specification.start")
def untaken(step):
    """The specification service's key of its start, which `features vocab --check` reads: what is left when the local
    above takes no step."""
    raise AssertionError("no handler of this scenario's feature took the step: %s" % step.text)
