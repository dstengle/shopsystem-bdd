"""features/graphs.feature's one graph node started alone for a request (graphs r83, i1658) and the node run the
graph runner's completed run of it returns (graphs r84, i1659): the person's start of a graph node, and the graph
runner's completion of its run, is `work batch node --node <operation> --request <batch> --json`, run on batches_handlers_graph_run's
repository (this context's specification, the batch batch-1 of one running task, the stand-in `claude` on the PATH),
the graph node batches.resume, whose script command is `work batch resume`, and the request the batch. Loaded after
graphs_handlers_started, so its handlers are tried first, taking only a step of a scenario whose When starts a graph
node (`mine`). The Then reads the response: done, the one node run of the graph node for the batch, kept in the run
log of the batch's driver folder, and nothing routed after it."""
import json
import sys

import batch_driver
import langgraph_log

W = sys.modules["shop_work_queue_world"]
G = sys.modules[next(n for n, m in list(sys.modules.items())
                     if n.startswith("shop_handlers_")
                     and getattr(m, "__file__", "").endswith("batches_handlers_graph_run.py"))]
NODE = "batches.resume"


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return (found is not None and found.feature.filename.endswith("graphs.feature")
            and any(s.name.startswith(("the person starts the graph node ",
                                       "the graph runner completes the request to run the graph node "))
                    for s in found.steps))


def world(step):
    return step.context.setdefault("node started", {})


@W.local("WhenRuns")
@W.local("WhenRequests")
@W.local("WhenHappens")
def starts(step):
    """`the person starts the graph node g1 for the request r1` (r83), `the graph runner completes the request to run
    the graph node g1 for the request r2` (r84): `work batch node --node batches.resume --request batch-1 --json` in
    the batch's repository, the run of its one node completed."""
    if not mine(step) or (step.template == "WhenHappens" and step.term != "complete"):
        return False
    G._made(step)
    done = step.context["result"] = step.run("work", "batch", "node", "--node", NODE, "--request", G.BATCH, "--json",
                                             env=G._env(step), timeout=300)
    try:
        world(step)["said"] = json.loads(done.stdout)
    except ValueError:
        world(step)["said"] = {"outcome": None, "stdout": done.stdout, "stderr": done.stderr}
    return None


@W.local("ThenDoes")
def runs(step):
    """`the specification service runs the graph node g1 for the request r1`: done, with the one node run of
    batches.resume for batch-1, kept in the run log of the batch's driver folder."""
    if not mine(step) or step.term != "run":
        return False
    ran(step)
    return None


@W.local("ThenPrints")
def returns(step):
    """`the specification service returns the node run n1` (r84): the response's one node run, of batches.resume for
    batch-1, the one the run log of the batch's driver folder holds."""
    if not mine(step):
        return False
    ran(step)
    return None


def ran(step):
    """The one node run of the response: done, of batches.resume for batch-1, the run log's one entry."""
    said = world(step)["said"]
    assert said.get("outcome") == "done" and not said.get("errors"), said
    [run] = said["content"]["node runs"]
    assert run["node"] == NODE and run["request"] == {"operation": NODE, "batch": G.BATCH}, run
    assert run["outcome"] != "refused" and "requests" not in run, run
    log = batch_driver.path(step.repo, G.BATCH).parent / langgraph_log.LOG_FILE
    assert said["content"]["run log"] == str(log), said
    entries = [json.loads(line) for line in log.read_text().splitlines()]
    assert [(e["run"], e["operation"]) for e in entries] == [(run["id"], NODE)], entries
    return run
