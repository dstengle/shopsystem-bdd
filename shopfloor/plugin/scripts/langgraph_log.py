"""The run log of a graph the LangGraph adapter runs (the LangGraph adapter's r26-r32, adapter decision
0014, i1471), embedded in its source before langgraph_nodes' by langgraph_source: `node-runs.jsonl`
(`LOG_FILE`) in the run folder, one JSON object a line for each node run, appended and flushed when its reply is read
and before it is routed (`log_node_run`), so a run refused, broken or killed later keeps every node run that ended.
Node runs end side by side in threads, so each append is under one lock; a second run in the folder appends to it.

An entry holds every one of its fields, in this order: `run`, `operation`, `task`, `start`, `duration`, `outcome`,
`reason`, `cost`, `tokens`, `permission denials` and `session`, the last three an agent's, read off its final result
(`figures`); where it gave none, the first two null and `session` the id it was started with (adapter decision 0015). The run folder is the one the run is given, else the driver folder of the
batch its inputs name, beside its brief and never committed, else a new temporary one (`run_folder`). The log is
read for the session a later node run goes on in (`last_session`, i1494)."""
import json
import os
import re
import tempfile
import threading
import time
from datetime import UTC, datetime

LOG_FILE = "node-runs.jsonl"
RUN_LOG = {"folder": None}     # the folder of the run's log, set by the source's main; no log is kept without one
APPENDING = threading.Lock()
WORKTREES = "."     # the folder a batch's worktrees and driver folder are in, set by the source after this module
USED = (("input", "input_tokens"), ("output", "output_tokens"), ("cache read", "cache_read_input_tokens"),
        ("cache creation", "cache_creation_input_tokens"))     # a log's token figures, as a final result's usage names them


def run_folder(given, inputs):
    """The run folder: the one `given`, else the driver folder of the batch the run's `inputs` name, else a new one."""
    batch = str(inputs.get("batch") or "")
    if given:
        return given
    if re.fullmatch(r"batch-\d+", batch):
        return os.path.join(WORKTREES, "%s-driver" % batch)
    return tempfile.mkdtemp(prefix="graph-run-")


def figures(result):
    """An agent's figures off its final result: the tokens it used, its permission denials and its session, each None
    where the final result does not say it."""
    usage, denials = result.get("usage"), result.get("permission_denials")
    return {"tokens": None if usage is None else {name: usage.get(key) or 0 for name, key in USED},
            "denials": None if denials is None else [{"tool": d.get("tool_name"), "input": d.get("tool_input")}
                                                     for d in denials],
            "session": result.get("session_id")}


def last_session(operations):
    """The session of the latest node run of one of `operations` in the run's log, None where it has none."""
    path = os.path.join(RUN_LOG["folder"] or "", LOG_FILE)
    if RUN_LOG["folder"] is None or not os.path.isfile(path):
        return None
    with APPENDING, open(path, encoding="utf-8") as f:
        ran = [e for e in map(json.loads, filter(str.strip, f)) if e.get("operation") in operations]
    return ran[-1].get("session") if ran else None


def begun():
    """The start of a node run: the time in UTC, and the clock its duration is measured by."""
    return datetime.now(UTC).isoformat(timespec="milliseconds"), time.monotonic()


def log_node_run(run, operation, request, said, start):
    """The entry of the node run `run` of `operation` appended to the run's log, its reply `said` just read: its
    duration from `start` (`begun`'s) until now, and the task its next request names. Nothing where the run has no
    log."""
    if RUN_LOG["folder"] is None:
        return
    entry = {"run": run, "operation": operation, "task": request.get("task"), "start": start[0],
             "duration": round(time.monotonic() - start[1], 3), "outcome": said["outcome"], "reason": said["reason"],
             "cost": said["cost"], "tokens": said["tokens"], "permission denials": said["denials"],
             "session": said["session"]}
    line = json.dumps(entry) + "\n"
    with APPENDING, open(os.path.join(RUN_LOG["folder"], LOG_FILE), "a", encoding="utf-8") as f:
        f.write(line)
