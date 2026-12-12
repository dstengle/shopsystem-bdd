"""`work batch run <batch> --graph-runner` (batches r418-r422, i1470): the batch taken to its end by batches.run's own
graph. The langgraph target writes the graph (langgraph_target's `written`) from the specification at the batch's
base revision, read in a detached worktree of it that is removed again, while the graph runs in the base checkout,
with this plugin. It is kept in the batch's driver folder as `graph-<base revision>.py` (`GRAPH`), then run on the
batch by the interpreter that runs the plugin, its run folder that same folder, where its node runs' log is
(langgraph_log, i1471).

A graph run is kept beside it when the graph ends, `graph-run-<k>.json` (`RUN`): the compiled graph's name
and its final state, which it prints. The response is the run's: its outcome, a refusal's or a failure's reason and
the names it names, and the batch's proposed change (`proposed change:<pull request>`, r421) where it has one. A
graph that ends with no final state is broken, as is one ending with no outcome of the domain.

A graph run that ends refused or broken leaves its batch to the batch workflow: the response holds the driving
instruction that starts it (batch_instruction, r428, r429), but for a batch that is no longer one to drive.

The run holds its batch by a driving run (batch_driving, r413-r417) from before the compile until the graph ends,
whatever its outcome: first this process's, then the graph's own, which a killed command leaves running.

LangGraph is looked for before anything is compiled or kept (graph_library, r422). A batch awaiting its merge needs no
graph (r354), nor does one merged or abandoned: nothing is run on it, and `work batch run` answers it as ever."""
import json
import os
import re
import subprocess
import sys

import batch_driver
import batch_driving
import batch_instruction
import batch_plan
import graph_library
import langgraph_log
import langgraph_target
from batch_git import git, remove_tree, top_of, tree_path
from plumbing.domain_envelope import DOMAIN, ERRING, Response, error

OPERATION, COMMAND = "batches.run", "work batch run"
DRIVEN = batch_driving.DRIVEN      # the statuses a run of the graph starts from (r325, r326)
GRAPH, RUN = "graph-%s.py", "graph-run-%d.json"
ENDLESS = "graph run with no operation outcome"


def compiled(root, batch):
    """The path of the graph compiled for the base revision of the batch and kept in its driver folder (r418, r419)."""
    tree = tree_path(root, "%s-graph" % batch.name)
    remove_tree(root, top_of(root, tree))
    git(root, "worktree", "add", "-q", "--detach", str(top_of(root, tree)), batch.forked_from)
    try:
        graph, _ = langgraph_target.written(tree.resolve(), OPERATION, home=root)
    finally:
        remove_tree(root, tree)
    path = batch_driver.path(root, batch.name).parent / (GRAPH % batch.forked_from[:12])
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(graph["source"], encoding="utf-8")
    return path


def run(root, batch, graph, held):
    """(the path the graph run is kept at, its final state) of `graph` run on the batch until it ends, `held` the
    driving run it holds the batch by."""
    folder = graph.parent
    print("%s: %s runs %s; its node runs' log: %s" % (COMMAND, graph.name, batch.name,
                                                     folder / langgraph_log.LOG_FILE), file=sys.stderr, flush=True)
    with subprocess.Popen([sys.executable, str(graph), "--inputs", json.dumps({"batch": batch.name}), "--run-folder",
                           str(folder)], cwd=root, env=dict(os.environ, **{batch_driving.MARK: held}),
                          stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True) as ran:
        try:
            batch_driving.runs_in(root, held, ran.pid)
            stdout, stderr = ran.communicate()
        except BaseException:
            ran.kill()
            raise
    final = read(subprocess.CompletedProcess(ran.args, ran.returncode, stdout, stderr))
    held = [int(found.group(1)) for p in folder.iterdir() if (found := re.fullmatch(r"graph-run-(\d+)\.json", p.name))]
    path = folder / (RUN % (max(held, default=0) + 1))
    path.write_text(json.dumps({"compiled graph": graph.name, **final}, indent=2) + "\n", encoding="utf-8")
    return path, final


def read(done):
    """The final state an ended graph printed; one broken, with what it said last, where it printed none."""
    try:
        final = json.loads(done.stdout)
    except ValueError:
        final = None
    if isinstance(final, dict) and final.get("outcome") in (*DOMAIN, "broken"):
        return final
    said = (done.stderr or done.stdout).strip().splitlines()[-1:] or ["exit %d" % done.returncode]
    return {"outcome": "broken", "errors": [{"reason": ENDLESS, "names": said}]}


def errors(final):
    """The errors of a graph run refused, failed or broken: those its final state holds, else the reason of the exit
    node it ended at, with what that exit names (batches r356-r358), which the state keeps on its node run."""
    if final["outcome"] not in ERRING:
        return []
    if final.get("errors"):
        return [error(e.get("reason"), [str(n) for n in e.get("names") or []]) for e in final["errors"]]
    ends = [r["ends"] for r in final.get("runs") or [] if r.get("ends") and r["id"] in (final.get("exits") or [])]
    return [error(final.get("reason") or ENDLESS, [n for e in ends for n in e.get("names") or []])]


def driven(root, name):
    """The response of the batch `name` run by the graph, or None for a batch there is nothing to run it on."""
    batch = batch_plan.find(root, name)
    if batch.status == "awaiting-merge":
        return None
    graph_library.required(COMMAND)
    if batch.status not in DRIVEN:
        return None
    held = batch_driving.take(root, batch, batch_driving.GRAPH_RUNNER)
    try:
        graph = compiled(root, batch)
        kept, final = run(root, batch, graph, held)
    finally:
        batch_driving.end(root, held)
    batch = batch_plan.find(root, name)
    content = {"batch": batch.name, "status": batch.status, "compiled graph": str(graph), "graph run": str(kept)}
    if batch.pull_request:
        content["names"] = ["proposed change:%s" % batch.pull_request]
    if final["outcome"] in ("refused", "broken") and batch.status in DRIVEN:
        content["driving instruction"] = batch_instruction.of(root, batch.name, batch_driving.WORKFLOW)
    return Response(final["outcome"], content, errors(final))


def text(response):
    held = response.content
    lines = ["%s %s: %s" % (held["batch"], held["status"], response.outcome)]
    lines += ["%s: %s%s" % (response.outcome, e["reason"], " (%s)" % ", ".join(e["names"]) if e["names"] else "")
              for e in response.errors]
    lines += ["%s: %s" % (k, held[k]) for k in ("compiled graph", "graph run")]
    lines += ["named: %s" % n for n in held.get("names", [])]
    lines += [batch_instruction.said(held["driving instruction"])] if "driving instruction" in held else []
    return "".join(line + "\n" for line in lines)


def cmd_run(args):
    response = driven(args.root, args.batch)
    if response is not None and not args.json:
        print(text(response), end="")
    return response
