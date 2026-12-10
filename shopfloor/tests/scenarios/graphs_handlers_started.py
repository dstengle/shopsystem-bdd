"""features/graphs.feature's run of a graph the person starts (graphs r61, r62, r70, i1295, i1383): the specification
service's side of the graph runner, the `main` of a program spec_program_source writes, which runs the graph with the
things the person's request names (`--inputs`) and keeps the node runs of the run it gets back, finished or refused.

A graph started with a shared referent (r70) is one for an operation that takes a note: its entry's routing, given the
note, requests a node of the note, which an exit follows, so the run finishes only when its request names it. A graph
the runner completes or refuses (r61, r62) is graph_runner_world's chain of an agent node per node run the graph has,
then a last node that gives back `done`, which the routing ends at an exit, or `failed`, which the route refuses. The
Givens are graphs_handlers'; a handler takes a step only in a scenario of the graphs capability that starts a graph or
names the graph runner (`mine`), and passes on every other; this module loads after graphs_handlers, so its handlers
are tried first."""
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
    """(program, table, inputs) of a graph for an operation that takes a note, started with the note."""
    note = P.NOTE
    w["bound"].update({n: note for n, k in w["kinds"].items() if k == "shared referent"})
    request = {"operation": P.REACHED, "note": note}
    table = P.ending({"%s -" % X.ENTRY: {"requests": [request]}}, P.REACHED)
    program = X.graph([X.script(P.REACHED, parameters=X.TAKES)], P.TAKES)
    return program, table, {"note": note}


@W.local("WhenRequests")
def starts(step):
    """The person starts the graph g1 with the shared referent s1: the program run as `python3 <program> --inputs
    {"note": ...}`."""
    if not mine(step):
        return False
    w = world(step)
    X.run(step, *started(w))
    return None


@W.local("WhenHappens")
def replies(step):
    """The graph runner completes (or refuses) the request to run the graph g1: the chain run, its last node giving
    back `done`, which the routing ends at an exit, or `failed`, which the route refuses."""
    if not mine(step) or step.term not in ("complete", "refuse"):
        return False
    w = world(step)
    agents, table = X.linked(X.chain(step, w), LAST)
    completes = step.term == "complete"
    nodes = agents + [X.script(LAST, "done" if completes else P.FAILED)]
    X.run(step, X.graph(nodes), P.ending(table, LAST) if completes else table)
    w["completes"] = completes
    return None


@W.local("ThenDoes")
@W.local("ThenDoesNot")
def started_then(step):
    """The specification service runs the graph g1 with the shared referent s1: the run finished at its exit with its
    request naming the note, the entry routed with it and the node of the note run on it. The specification service
    keeps (does not keep) the node run n1: the run finished, or refused where the runner refuses it, with the node run
    among its node runs (or not)."""
    if not mine(step):
        return False
    w, positive = X.world(step), step.template == "ThenDoes"
    ran = w["ran"]
    if step.term == "run" and positive:
        assert ran.get("outcome") == "done" and not ran.get("errors"), ran
        named = [w["bound"][n] for n in step.names[1:]]
        assert sorted((ran.get("inputs") or {}).values()) == sorted(named), (named, ran)
        entry = [c["words"] for c in w["routed"] if c["words"][c["words"].index("--from") + 1] == X.ENTRY]
        assert entry and all(words[1] in named for words in entry), (named, w["routed"])     # after its --json
        took = [r["arguments"] for r in ran.get("runs") or [] if r["node"] == P.REACHED]
        assert took == [named], ran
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
