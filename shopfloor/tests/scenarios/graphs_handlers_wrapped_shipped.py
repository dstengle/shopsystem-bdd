"""features/graphs.feature's shipped graphs (graphs r81, r82, i1546): `spec shipped graph <operation>` on the
domain-model fixture, its notes module declaring the graph of the operation o1 (`OPERATION`), which the one line of
the notebook capability is a member of, its routing and its node bindings graphs_handlers_wrapped's. The fixture's tree
keeps a shipped graph at its place from the plugin's home (plugin_home's `in_tree`).

The shipped graph s1 a Given names is one written before: where it differs from the declaration, the node binding of
the operation the line requests is changed after it; the one renewed is another operation's. Loaded after
graphs_handlers_wrapped, so its handlers are tried first; it takes a step only in a scenario that says a shipped graph."""
import json
import sys

import langgraph_target
from plumbing import layout, plugin_home

W = sys.modules["shop_work_queue_world"]
G, P = (sys.modules[next(n for n, m in list(sys.modules.items())
                         if n.startswith("shop_handlers_") and getattr(m, "__file__", "").endswith("/" + name))]
        for name in ("graphs_handlers.py", "graphs_handlers_wrapped.py"))
OPERATION, REQUESTED = "notes.add", "notes.file"
GRAPH = "g%d" % 1    # the graph g1 of graphs_handlers' world, a name the groups upgrade leaves (i1776)
MEMBER = [("_line", "request", "_requested", True), (GRAPH, "holds", "_line", True)]
OTHER = {"entry": REQUESTED, "nodes": [], "route": None, "takes": []}


def mine(step):
    return G.mine(step) and any("shipped graph" in s.name for s in P.steps(step))


def shipped(step):
    return plugin_home.in_tree(step.repo, plugin_home.graph(OPERATION))


def spec(step, *args):
    """(the run, its envelope) of `spec <args> --json` in the repository."""
    done = step.run("spec", *args, "--json")
    return done, json.loads(done.stdout)


def build(step):
    """The fixture's spec: the graph of OPERATION declared, the one line its member, its routing and its bindings."""
    w = G.world(step)
    w["kinds"].update({"_line": "requirement", "_requested": "operation"})
    w["facts"] += MEMBER
    w["bound"].update({GRAPH: OPERATION, "o1": OPERATION})
    G.build(step)
    P.write(step, [OPERATION], [OPERATION])
    P.routes(step, w, langgraph=True)
    P.nodes(step, OPERATION)


def fallen_behind(step):
    """The shipped graph written, held current, then the node binding of the requested operation changed."""
    assert spec(step, "shipped", "graph", OPERATION, "--write")[1]["outcome"] == "done"
    assert spec(step, "shipped", "graph", OPERATION, "--check")[1]["outcome"] == "passed"
    contract = layout.located(step.repo).adapter_contracts / langgraph_target.CONTRACT
    text = contract.read_text()
    assert 'command = "notes file"' in text, text
    contract.write_text(text.replace('command = "notes file"', 'command = "notes list"'))


@W.local("WhenRuns")
def renews(step):
    """`the person renews the shipped graph s1 (with the audit)`: `spec shipped graph notes.add --write` (`--check`)."""
    if not mine(step):
        return False
    w, path = G.world(step), shipped(step)
    build(step)
    audit = any(name == "`--check`" for name, _ in step.options)
    if audit:
        fallen_behind(step)
    else:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(OTHER))
    w["files"] = sys.modules["vocab"].snapshot(step.repo)
    step.context["result"], w["envelope"] = spec(step, "shipped", "graph", OPERATION, "--check" if audit else "--write")
    return None


@W.local("ThenDoes")
def shipped_then(step):
    """`the specification service keeps the shipped graph s2`: at the place the plugin ships it from, another than s1;
    `names the shipped graph s1`: its file, among the failure's names."""
    if not mine(step):
        return False
    w, path = G.world(step), shipped(step)
    if step.term == "name":
        assert [n for e in w["envelope"]["errors"] for n in e["names"]] == [
            layout.located(step.repo).relative(path)], w["envelope"]
        return None
    assert step.names == ["s2"] and w["envelope"]["outcome"] == "done", (step.text, w["envelope"])
    assert json.loads(path.read_text()) != OTHER, step.text
    return None


@W.local("ThenDoesNot")
def differs_not(step):
    """`the shipped graph s2 does not differ from the graph declaration g1`: it is the graph the langgraph target
    compiles from it now but its source, and its audit passes."""
    if not mine(step):
        return False
    _, said = spec(step, "compile", "--target", "langgraph", "--operation", OPERATION)
    assert said["outcome"] == "returned", said
    held = json.loads(shipped(step).read_text())
    assert held == {k: v for k, v in said["content"].items() if k != "source"}, (step.text, held)
    assert [n["invokes"] for n in held["nodes"] if n["operation"] == REQUESTED] == [{"script command": "notes file"}]
    assert spec(step, "shipped", "graph", OPERATION, "--check")[1]["outcome"] == "passed", step.text
    return None


sys.modules["vocab"].handler("ThenDoesNot", "differ")(P.untaken)     # `features vocab --check`


@W.local("ThenExitsErr")
def fails(step):
    if not mine(step):
        return False
    assert G.world(step)["envelope"]["outcome"] == "failed", (step.text, G.world(step)["envelope"])
    return None


@W.local("ThenChangesNothing")
def changes_nothing(step):
    if not mine(step):
        return False
    assert sys.modules["vocab"].snapshot(step.repo) == G.world(step)["files"], step.text
    return None
