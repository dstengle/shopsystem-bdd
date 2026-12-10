"""features/graphs.feature's gap names (graphs r76, i1406): graphs_handlers_wrapped's declaration compiled with
`spec compile --json --target graph --operation <op>`, given a member requirement that requests `notes.file` and
handles none of its outcomes when the Givens name a gap and no requirement, so that the compile has gaps to name.

`the gap g2 does not conform to the gap form` is kept as a fact; `the specification service does not name the gap g2`
reads the gap notices (an outcome no requirement handles, spec_graph_answers' unanswered outcomes and unreplied
reasons): there is one, and each of their names is one name of the gap form, `<operation>: <outcome>`, then
`: <reason>` (the operation a node of the graph, the outcome one the model declares of it), never a part of a gap
alone. A handler takes a step only in a scenario of the graphs capability that names a gap (`mine`), and passes on
every other to graphs_handlers_wrapped's."""
import sys

W = sys.modules["shop_work_queue_world"]
G = sys.modules[next(n for n, m in list(sys.modules.items())
                     if n.startswith("shop_handlers_") and getattr(m, "__file__", "").endswith("graphs_handlers.py"))]


def steps(step):
    return sys.modules["vocab"].vocab4.requested.scenario(step.request.node).steps


def mine(step):
    return G.mine(step) and any(s.name.startswith("a gap ") for s in steps(step))


@W.local("GivenDoesNot")
def gap_not(step):
    """`the gap g2 does not conform to the gap form`: kept, its object the gap form."""
    if not mine(step) or step.term != "conform":
        return False
    G.world(step)["facts"].append((step.names[0], step.term, "the gap form", False))
    return None


@W.local("WhenRuns")
def gapped(step):
    """A member requirement requesting an operation of the graph, when the Givens name none, then passed on."""
    if not mine(step):
        return False
    w = G.world(step)
    if "requirement" not in w["kinds"].values():
        declaration = next(n for n, k in w["kinds"].items() if k == "graph declaration")
        w["kinds"].update({"_member": "requirement", "_gapped": "operation"})
        w["facts"] += [("_member", "request", "_gapped", True), (declaration, "holds", "_member", True)]
    return False


def gap_names(step):
    """The names of the compile's gap notices."""
    import spec_graph_answers
    import spec_graph_render
    reasons = {spec_graph_render.UNHANDLED, spec_graph_answers.UNANSWERED, spec_graph_answers.UNREPLIED}
    envelope = G.world(step)["envelope"]
    found = [n for e in envelope.get("notices", []) if e["reason"] in reasons for n in e["names"]]
    assert found, envelope
    return found


def conforms(name, nodes):
    """`<operation>: <outcome>`, then `: <reason>`: an outcome (with its reason) the graph's node of the operation has."""
    operation, _, outcome = name.partition(": ")
    return operation in nodes and outcome in nodes[operation]


@W.local("ThenDoesNot")
def gaps_then_not(step):
    if not mine(step) or step.term != "name" or G.world(step)["kinds"].get(step.names[-1]) != "gap":
        return False
    nodes = {n["operation"]: n["outcomes"] for n in G.graph(step)["nodes"]}
    outside = [n for n in gap_names(step) if not conforms(n, nodes)]
    assert not outside, (outside, nodes)
    return None
