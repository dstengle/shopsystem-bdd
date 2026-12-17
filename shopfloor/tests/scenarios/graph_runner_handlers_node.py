"""features/graph-runner.feature's one graph node run alone for a request (graph-runner r39, i1658), beside
graph_runner_handlers.py, whose world (graph_runner_world) and Givens it shares; loaded after it, so its handlers are
tried first, taking only a step of a scenario whose When runs a graph node (`alone`).

At the When the graph is a plugin agent's node with an agent role, whose agent model and agent effort the settings
file gives that role, and a script command's node after it in the routing table; the graph program is run with
`--node <the agent's operation>` and the request's note, never routed. The Thens read its final state and the run's
log in its run folder: the run log kept, holding the one node run, the agent model and the agent effort the node run
kept (the settings file's), and the request completed (`done`, no route call made, no other node run)."""
import json
import sys

import agent_models
import langgraph_log
import langgraph_target
from plumbing import layout, toml_edit
from vocab import handler

W = sys.modules["shop_work_queue_world"]
X = sys.modules["shop_graph_runner_world"]
P = sys.modules["shop_graph_runner_graphs"]
RAN_ON = {"agent model": "model", "agent effort": "effort"}


def alone(step):
    return (sys.modules["vocab"].vocab4.requested.capability(step.request.node) == "graph-runner"
            and any(n.startswith("the specification service runs the graph node ") for n in X.names(step)))


@W.local("WhenRequests")
def runs(step):
    """The specification service runs the graph node g1 for the request r1: the graph program run with `--node` for
    the agent's node and the request's note; a graph node the Givens say has things holding each (graph_runner_graphs'
    `held`, r40-r46), else the r39 node, settled from the settings file as a compile settles it."""
    if not alone(step):
        return False
    w = X.world(step)
    if X.facts(w, "has", of="graph node"):
        w["bound"].update({n: {"note": P.NOTE} for n, k in w["kinds"].items() if k == "request"})
        table = P.ending({"%s -" % X.ENTRY: {"requests": [{"operation": P.FIRST}]}}, P.FIRST)
        X.run(step, X.graph([P.held(step, w)]), table, {"note": P.NOTE}, node=P.FIRST)
        return None
    lay = layout.located(step.repo)
    lay.adapter_contracts.mkdir(parents=True, exist_ok=True)
    (lay.adapter_contracts / langgraph_target.CONTRACT).write_text(
        '[nodes."%s"]\nagent = "%s"\nrole = "%s"\n' % (P.FIRST, P.FIRST, P.ROLE))
    lay.delivery.parent.mkdir(parents=True, exist_ok=True)
    lay.delivery.write_text("agents.%s = %s\n" % (json.dumps(P.ROLE), toml_edit.literal(
        {f: P.GIVEN[f] for f in RAN_ON.values()})))
    binding = langgraph_target.contract(step.repo)["nodes"][P.FIRST]
    node = {"operation": P.FIRST, "invokes": langgraph_target.invokes(binding), "grants": None,
            "role": langgraph_target.agent_role(binding)}
    table = P.ending({"%s -" % X.ENTRY: {"requests": [{"operation": P.FIRST}]},
                      "%s done" % P.FIRST: {"requests": [{"operation": P.REACHED}]}}, P.REACHED)
    w["agents"] = {P.FIRST: ["done", 0.01]}
    w["bound"].update({n: P.FIRST for n, k in w["kinds"].items() if k == "graph node"})
    w["bound"].update({n: {"note": P.NOTE} for n, k in w["kinds"].items() if k == "request"})
    graph = langgraph_target.settled(X.graph([node, X.script(P.REACHED)]), agent_models.read(step.repo))
    X.run(step, graph, table, {"note": P.NOTE}, node=P.FIRST)
    return None


def logged(step):
    path = step.repo / X.RUNS / langgraph_log.LOG_FILE
    assert path.is_file(), X.world(step)["ran"]
    return [json.loads(line) for line in path.read_text().splitlines()]


@W.local("ThenDoes")
@W.local("ThenCompletes")
@W.local("ThenExitsOk")
def ran_then(step):
    """The graph runner keeps the run log r2 (its run folder's), the agent model a1 and the agent effort a2 (the node
    run's, the settings file's for its agent role); the run log r2 holds the node run n1 (its one entry); the graph
    runner completes the request r1."""
    if not alone(step):
        return False
    w = X.world(step)
    ran, of = w["ran"], X.kind(w, step, step.names[-1]) if step.names else None
    if step.term in X.keeps() and of == "run log":
        assert logged(step), ran
    elif step.term in X.keeps() and of == "node run":     # r40-r46: the one node run, of the node run alone
        assert not ran.get("errors") and [r["node"] for r in ran.get("runs") or []] == [P.FIRST], ran
        w["bound"][step.names[-1]] = P.FIRST
    elif step.term in X.keeps() and of in RAN_ON:
        [run] = ran.get("runs") or [None]
        assert run and run[RAN_ON[of]] == P.GIVEN[RAN_ON[of]], (step.text, ran)
        w["bound"][step.names[-1]] = run[RAN_ON[of]]
    elif step.term in ("hold", "holds") and of == "node run":
        [run], entries = ran["runs"], logged(step)
        assert [(e["run"], e["operation"]) for e in entries] == [(run["id"], w["bound"][step.names[-1]])], entries
    elif step.term in ("complete", "completes") or step.template == "ThenExitsOk":     # re-keyed by requested.py
        assert ran.get("outcome") == "done" and not ran.get("errors"), ran
        assert [r["node"] for r in ran["runs"]] == [P.FIRST] and w["routed"] == [], (ran, w["routed"])
        assert ran["runs"][0]["request"] == {"operation": P.FIRST, **w["bound"][step.names[-1]]}, ran
    else:
        return False
    return None


@handler("WhenRequests", "graph runner.run node")
def untaken(step):
    """The graph runner's key of its run of one graph node, which `features vocab --check` reads: what is left when
    the local above takes no step."""
    raise AssertionError("no handler of this scenario's feature took the step: %s" % step.text)
