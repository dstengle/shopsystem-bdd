"""`work batch node --node <operation> --request <batch>` (specification.start node, graphs r83, graph-runner r39,
i1658): one graph node of a batch's graph run alone for the batch. The graph is batches.run's own, compiled for the
batch's base revision or the one the plugin ships, kept in the batch's driver folder as `work batch run` keeps it
(batch_graph_run's `compiled`), and run there with `--node <operation>` (langgraph_alone): the node of the operation
runs once for the batch, on the agent, agent model and agent effort its node chooses, its node run kept in the run log
of the driver folder (langgraph_log) and never routed, so nothing after it runs and no driving run is taken.

The response is the graph's: `done` with the node run (its node, request, outcome, reason, cost and the agent, agent
model and agent effort it ran on), the compiled or shipped graph and the run log; refused where the graph holds no node
of the operation, naming it, or broken, as `work batch run` reads a graph that ends with no outcome. LangGraph is looked
for first (graph_library), and a batch the plan does not hold is refused naming it (batch_plan)."""
import json
import subprocess

import batch_graph_run
import batch_plan
import graph_library
import langgraph_log
from plumbing.domain_envelope import Response

COMMAND = "work batch node"


def started(root, node, request):
    """The response of the graph node of `node` run alone for the batch named `request`."""
    batch = batch_plan.find(root, request)
    graph_library.required(COMMAND)
    graph = batch_graph_run.compiled(root, batch)
    folder = graph.parent
    done = subprocess.run([*graph_library.command(graph), "--inputs", json.dumps({"batch": batch.name}),
                           "--run-folder", str(folder), "--node", node], cwd=root, stdin=subprocess.DEVNULL,
                          capture_output=True, text=True)
    final = batch_graph_run.read(done)
    content = {"batch": batch.name, "graph node": node, batch_graph_run.kind(graph): str(graph),
               "run log": str(folder / langgraph_log.LOG_FILE), "node runs": final.get("runs") or []}
    return Response(final["outcome"], content, batch_graph_run.errors(final))


def text(response):
    held = response.content
    lines = ["%s %s: %s" % (held["batch"], held["graph node"], response.outcome)]
    lines += ["%s: %s%s" % (response.outcome, e["reason"], " (%s)" % ", ".join(e["names"]) if e["names"] else "")
              for e in response.errors]
    lines += ["node run %s: %s, agent model %s, agent effort %s" % (r["id"], r["outcome"], r.get("model") or "-",
                                                                     r.get("effort") or "-") for r in held["node runs"]]
    lines += ["run log: %s" % held["run log"]]
    return "".join(line + "\n" for line in lines)


def cmd_node(args):
    response = started(args.root, args.node, args.request)
    if not args.json:
        print(text(response), end="")
    return response


def add_parser(cmds):
    s = cmds.add_parser("node", help="run one graph node of a batch's graph alone for the batch, on the agent model "
                                     "and effort it chooses, its node run kept in the run log and never routed")
    s.add_argument("--node", required=True, help="the operation of the graph node, as reviews.review")
    s.add_argument("--request", required=True, help="the batch the node runs for, as batch-<n>")
