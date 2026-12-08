"""features/graphs.feature's exits of a declared graph (graphs r36-r38, i1268): graphs_handlers_wrapped's declaration
compiled with `spec compile --json --target graph --operation <op>`, its line, when the Givens say the requirement
reaches an operation outcome, completing the request its trigger makes (graphs_handlers' `line`).

The Thens read the graph's `exits` (an exit node of each outcome of the entry operation), its `gaps`' `missing` (a
missing exit of each outcome no member line reaches) and a transition's `exit` (the outcome whose exit node it
reaches). A handler takes a step only in a scenario of the graphs capability that names an exit node or a missing
exit (`mine`), and passes on every other to graphs_handlers_wrapped's."""
import sys

W = sys.modules["shop_work_queue_world"]
G = sys.modules[next(n for n, m in list(sys.modules.items())
                     if n.startswith("shop_handlers_") and getattr(m, "__file__", "").endswith("graphs_handlers.py"))]
KINDS = ("exit node", "missing exit")


def steps(step):
    return sys.modules["vocab"].vocab4.requested.scenario(step.request.node).steps


def mine(step):
    return G.mine(step) and any(k in s.name for s in steps(step) for k in KINDS)


def held(step, kind):
    """The outcomes of the graph's exit nodes (`exit node`) or of its missing exits (`missing exit`)."""
    graph = G.graph(step)
    found = graph.get("exits", []) if kind == KINDS[0] else graph["gaps"].get("missing", [])
    assert all(x["operation"] == G.world(step)["operation"] for x in found), (found, G.world(step))
    return [x["outcome"] for x in found]


def which(step, name):
    return G.world(step)["kinds"].get(name)


@W.local("ThenDoes")
def exits_then(step):
    if not mine(step):
        return False
    w = G.world(step)
    kind = next((k for k in KINDS if step.subject.startswith("the %s " % k)), None)
    if kind and step.term == "for":      # the exit node e1 is for the operation outcome o2
        name, outcome = step.names[0], w["bound"][step.names[-1]]
        w["bound"][name], w["kinds"][name] = outcome, kind
        assert outcome in held(step, kind), (kind, outcome, G.graph(step))
        return None
    obj = step.names[-1] if step.names else None
    if step.term == "holds" and which(step, obj) in KINDS:       # the graph g2 holds the exit node e1
        assert w["bound"][obj] in held(step, which(step, obj)), (obj, w["bound"], G.graph(step))
        return None
    if step.term == "reach" and which(step, obj) == KINDS[0]:      # the graph transition g2 reaches the exit node e1
        found = G.transition(step, step.names[0])
        assert found.get("exit") == w["bound"][obj] and found["reaches"] is None, (found, w["bound"])
        return None
    return False
