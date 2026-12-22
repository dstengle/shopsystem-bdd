"""The conversation runs of the shop (shop-conversations r6, r8, r10, r12-r17, i1871): each run of the conversation graph,
shop.converse, on a conversation message, kept in a folder of its own, named by its start, in the folder
`conversation-runs` of the context's scratch folder, never committed, as context_runs' are. `run.json` (`FILE`) holds
the message, its handoff and its conversation route, null until it is settled (`opened`, `keep_route`), and the run log
beside it (langgraph_log) an entry for each node run of the shop agent, one that failed too (`log`). `kept` reads them
back, oldest first."""
import json
import tempfile
import uuid
from datetime import UTC, datetime
from pathlib import Path

import langgraph_log
from plumbing import layout

FOLDER, FILE = "conversation-runs", "run.json"


def folder(root):
    """The folder that holds the conversation runs of the context."""
    return layout.located(root).scratch / FOLDER


def _write(run, record):
    (run / FILE).write_text(json.dumps(record) + "\n", encoding="utf-8")


def opened(root, message, handoff):
    """The folder of a new conversation run on the message with its handoff, its route not settled yet; the node runs
    of this process are logged in it from now on."""
    held = folder(root)
    held.mkdir(parents=True, exist_ok=True)
    run = Path(tempfile.mkdtemp(prefix=datetime.now(UTC).strftime("%Y%m%dT%H%M%S.%f-"), dir=held))
    _write(run, {"conversation message": message, "conversation handoff": handoff, "conversation route": None})
    langgraph_log.RUN_LOG["folder"] = str(run)
    return run


def keep_route(run, destination):
    """The conversation route of the run kept, by its destination."""
    _write(run, {**json.loads((run / FILE).read_text(encoding="utf-8")), "conversation route": destination})


def log(operation, start, result, why=None, erred="failed"):
    """The node run of `operation` begun at `start` logged, its figures those of the agent's final result: `done`, or
    `erred` (`failed`, or `refused` with a question) with the reason `why`. Nothing outside a conversation run."""
    said = {**langgraph_log.figures(result), "outcome": "done" if why is None else erred, "reason": why,
            "cost": float(result.get("total_cost_usd") or 0.0)}
    langgraph_log.log_node_run("%s-%s" % (operation, uuid.uuid4().hex[:8]), operation, {}, said, start)


def kept(root):
    """Each conversation run the context keeps, oldest first: what `run.json` holds, and its `node runs`."""
    runs = []
    for path in sorted(folder(root).glob("*/%s" % FILE)):
        entries = path.with_name(langgraph_log.LOG_FILE)
        lines = entries.read_text(encoding="utf-8").splitlines() if entries.is_file() else []
        runs.append({**json.loads(path.read_text(encoding="utf-8")), "node runs": [json.loads(one) for one in lines]})
    return runs
