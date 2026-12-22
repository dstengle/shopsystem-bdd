"""The priced sessions of a measured batch (measurement r35-r39, i1833), written beside the sessions
telemetry_sessions_world writes: an implementer of the batch whose requests ran on the model name the Givens give the
batch, or, for a cost difference, a run log whose node runs give a cost the Givens' percent apart from what their
sessions cost, one of them a review and its mend, whose cost is the session's running total, as Claude Code gives it of
a session resumed. Each is kept in `step.context["prices world"]`."""
import json
import sys

import batch_git
import langgraph_log

AGENT = "implementer-1"
REQUESTS = 3
MODELS = ("model name", "dated id", "further version")
# {node run's session: (its requests, its node runs as (operation, the share of the session's cost it gives))}
RUNS = {"run-build": (100, (("implementers.build", 1.0),)),
        "run-review": (60, (("reviews.review", 0.9), ("reviews.mend", 1.0)))}


def world(step):
    """`names`: {kind: the model name its Given block gives}; `prices`: {kind: the price the block holds}; `has`: the
    kind the batch has; `percent`: how far the agent cost is above the node cost."""
    return step.context.setdefault("prices world", {"names": {}, "prices": {}, "has": None, "percent": None})


def wanted(step):
    return "prices world" in step.context


def write(step, S, project, batch):
    if not wanted(step):
        return
    kept = world(step)
    if kept["has"] is not None:
        rows = S._testing().store_rows(S.STARTER, [S._iso(100 + n) for n in range(REQUESTS)], agent=AGENT,
                                       model=kept["names"][kept["has"]])
        S._testing().write_agent(project, S.STARTER, AGENT, rows, "general-purpose", "%s t1 i1" % batch)
    if kept["percent"] is not None:
        write_runs(step, S, project, batch, kept)


def write_runs(step, S, project, batch, kept):
    entries, kept["agent cost"], kept["node cost"] = [], 0, 0
    for session, (count, runs) in RUNS.items():
        S._testing().write_session(project, session, S._testing().store_rows(
            session, [S._iso(100 + n) for n in range(count)]))
        cost = S.request_cost(step, count)
        given = cost / (1 + kept["percent"] / 100)
        kept["agent cost"] += cost
        kept["node cost"] += given
        for operation, share in runs:
            entries.append({"run": len(entries) + 1, "operation": operation, "task": "t1", "start": S._iso(90),
                            "duration": 1.0, "outcome": "done", "reason": None, "cost": given * share, "tokens": None,
                            "permission denials": None, "session": session})
    folder = batch_git.trees_dir(step.repo) / ("%s-driver" % batch)
    folder.mkdir(parents=True, exist_ok=True)
    (folder / langgraph_log.LOG_FILE).write_text("".join(json.dumps(e) + "\n" for e in entries), encoding="utf-8")


def cost_at(price):
    """The cost of the implementer's requests at `price`, the Given block's dollars per million tokens."""
    usage = sys.modules["shop_measure_batch_testing"].USAGE
    return round(REQUESTS * (usage["input_tokens"] * price["input"] + usage["output_tokens"] * price["output"]
                             + usage["cache_read_input_tokens"] * price["cache_read"]) / 1_000_000, 6)
