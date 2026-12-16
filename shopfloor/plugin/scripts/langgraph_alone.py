"""One graph node of a compiled graph run alone for a request (graph-runner r39, graphs r83, i1658), embedded in the
graph's source after langgraph_runtime by langgraph_source, run by its main's `--node <operation>`: the node of the
operation run once with the things the run's request names (`--inputs`), on the agent, agent model and agent effort its
node chooses as it starts (langgraph_nodes' `chosen`), its node run kept in the run's log (langgraph_log) and never
routed, so nothing after it runs. The final state is `done` with the node run, which keeps the agent model and the
agent effort it ran on, its cost and its trace; an operation no node of the graph runs is refused naming it, and a
script command's bad usage is broken (decision 0115), as a whole run's are."""
from langgraph_runtime import (
    BAD_USAGE,
    GRAPH,
    Broken,
    Refusal,
    kept_run,
    ran_alone,
    unusable,
)

UNHELD = "graph node the graph does not hold"


def alone(operation, inputs):
    """The final state of the graph node of `operation` run alone for the request `inputs` names."""
    node = next((n for n in GRAPH["nodes"] if n["operation"] == operation), None)
    if node is None:
        raise Refusal(UNHELD, [operation])
    request = {"operation": operation, **inputs}
    ident, words, ran, said = ran_alone(node, request, None)
    run = kept_run(ident, node, request, None, words, ran, said)
    broken = unusable(node, said)
    if broken:
        raise Broken(BAD_USAGE, broken["refused"]["names"], {"runs": [run]})
    return {"outcome": "done", "runs": [run], "cost": said["cost"] or 0.0,
            "trace": [[operation, said["outcome"], said["reason"]]]}
