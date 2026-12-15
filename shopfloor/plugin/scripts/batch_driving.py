"""The driving runs of a batch (batches r413-r417, i1472): one run at a time drives a batch, by the graph runner or by
the batch workflow, and holds it until the driver ends the run or the run is lost. `work batch run` takes the hold
(`take`) as it begins, and so does the graph's entry as `work batch route` routes it (`enter`), for a compiled graph
run on its own; a batch that another run holds is refused, naming that driving run (`HELD`).

They are kept in `driving-runs.json` beside the batch brief (batch_driver), never committed: each with its name, its
status (`running`, or `ended` once the driver ended it, `work batch end`, or another run took the batch over), its
session and its process, read and written under the lock batch_git holds, so of two runs that start at once one gets
the batch. Its name says the batch, which of the two it is by and its session:
`batch-<n>-<graph-runner|batch-workflow>-<k>-<session>`.

That a driving run is `lost` is derived, never written (`lost`): its process no longer runs, a process being its id
with its start time, so that a reused id is not taken for it. The graph runner's is the process that runs the graph. A
batch workflow has none of its own, so its process is its session's (Claude Code's `CLAUDE_PID`), and it is lost too
once the same session starts a new run of the batch. Outside a session, the process that asked for the run stands for
the session."""
import json
import os
import re
import subprocess
from pathlib import Path

import batch_driver
from batch_git import locked
from plumbing.shop_files import Refused

GRAPH_RUNNER, WORKFLOW = "graph-runner", "batch-workflow"      # the two a driving run says it is by
HELD = "batch held by another run"
DRIVEN = ("building", "in-review")      # the statuses a run of a batch takes the hold in (r414, r415)
MARK = "SHOPFLOOR_DRIVING_RUN"          # the environment variable naming, to a compiled graph, the run that runs it
NAME = re.compile(r"(batch-\d+)-(?:%s|%s)-\d+-.+" % (GRAPH_RUNNER, WORKFLOW))


def where(root, batch):
    return batch_driver.path(root, batch).with_name("driving-runs.json")


def kept(root, batch):
    """The driving runs of the batch named `batch`, in the order they started."""
    path = where(root, batch)
    return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else []


def _keep(root, batch, runs):
    path = where(root, batch)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(runs, indent=2) + "\n", encoding="utf-8")


def started(pid):
    """When the process `pid` started, as the system says it, or None when it does not run (a killed one its parent
    has not read yet among them)."""
    try:
        said = Path("/proc/%d/stat" % pid).read_text(encoding="utf-8", errors="replace").rpartition(")")[2].split()
        return None if said[0] in "ZX" else said[19]
    except OSError:
        if Path("/proc/self/stat").exists():
            return None
    said = subprocess.run(["ps", "-o", "stat=,lstart=", "-p", str(pid)], capture_output=True, text=True,
                          env=dict(os.environ, LC_ALL="C", TZ="UTC")).stdout.split()
    return None if not said or said[0].startswith("Z") else " ".join(said[1:])


def process(pid):
    return {"id": pid, "started": started(pid)}


def session():
    """The session this command runs in, else the process that asked for it."""
    return os.environ.get("CLAUDE_CODE_SESSION_ID") or "process-%d" % os.getppid()


def _session_process():
    said = os.environ.get("CLAUDE_PID", "")
    return int(said) if said.isdigit() else os.getppid()


def lost(run):
    """Whether the driving run, not ended, no longer runs, as a new run of its batch by this session finds it."""
    if run["by"] == WORKFLOW and run["session"] == session():
        return True
    return run["process"]["started"] is None or started(run["process"]["id"]) != run["process"]["started"]


def holder(root, batch):
    """The driving run that holds the batch named `batch`: the one not ended, lost or not, or None."""
    return next((r for r in reversed(kept(root, batch)) if r["status"] == "running"), None)


def _taken(root, batch, by, pid):
    """(the driving run of this run, None), kept when it is new, a lost one that held the batch ended (r414, r415,
    r417); or (None, the driving run of another run that holds the batch) (r413). One that the graph runner's process
    already holds the batch with is its own."""
    with locked(root):
        runs = kept(root, batch.name)
        held = next((r for r in reversed(runs) if r["status"] == "running"), None)
        mine = process(pid)
        if held and by == GRAPH_RUNNER and (held["name"] == os.environ.get(MARK) or (
                held["by"] == by and held["process"] == mine)):
            return held, None
        if held and not lost(held):
            return None, held
        if batch.status not in DRIVEN:
            return None, None
        if held:
            held["status"] = "ended"
        run = {"name": "%s-%s-%d-%s" % (batch.name, by, len(runs) + 1, session()), "status": "running", "by": by,
               "session": session(), "process": mine}
        _keep(root, batch.name, runs + [run])
        return run, None


def take(root, batch, by):
    """The name of the driving run that now holds `batch` for this run, by the graph runner (its process this one
    until `runs_in` says another) or by the batch workflow; None for a batch there is nothing to drive on; refused,
    naming the driving run, when another run holds it."""
    if batch.status == "awaiting-merge":
        return None
    run, other = _taken(root, batch, by, os.getpid() if by == GRAPH_RUNNER else _session_process())
    if other:
        raise Refused("work batch run: %s is held by %s; run it again once that run has ended, or end it with work "
                      "batch end" % (batch.name, other["name"]), reason=HELD, names=["driving run:%s" % other["name"]])
    return run and run["name"]


def enter(root, batch):
    """The driving run of another run that holds `batch`, or None once the compiled graph that asked for this route
    holds it itself."""
    return None if batch.status == "awaiting-merge" else _taken(root, batch, GRAPH_RUNNER, os.getppid())[1]


def _changed(root, name, **fields):
    """The driving run `name` with `fields` set, or None where none of that name is kept."""
    found = NAME.fullmatch(name)
    if not found:
        return None
    with locked(root):
        runs = kept(root, found.group(1))
        run = next((r for r in runs if r["name"] == name), None)
        if run:
            run.update(fields)
            _keep(root, found.group(1), runs)
    return run


def runs_in(root, name, pid):
    """The driving run `name` runs in the process `pid`: the compiled graph's, which outlives a killed starter."""
    return _changed(root, name, process=process(pid))


def end(root, name):
    """The driving run `name` ended, so that it holds its batch no more (r416); None where none is kept, as once its
    batch is merged or abandoned."""
    return _changed(root, name, status="ended")


def cmd_end(args):
    if end(args.root, args.driving_run) is None:
        raise Refused("work batch end: there is no driving run %s" % args.driving_run, reason="driving run not kept",
                      names=["driving run:%s" % args.driving_run])
    print("%s ended" % args.driving_run)
    return 0
