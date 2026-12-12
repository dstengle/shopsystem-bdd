"""The node runs of a measured batch the graph runner ran (measurement r18-r23, r25, r26, i1474), written beside the
sessions telemetry_sessions_world writes: the run log `node-runs.jsonl` in the batch's driver folder with an entry for
each node run the Givens name (the operation the Givens give it, else a build), and for each its agent's session, a
transcript of requests of its own in the scenario's store. Each is kept in `step.context["runs world"]` as
{node run: (session, requests, operation)}; a batch with no run log has none."""
import json
import sys

import batch_git
import langgraph_log

OPERATIONS = {"build": "implementers.build", "repair": "implementers.repair", "look at": "implementers.look at",
              "correct": "implementers.correct", "review": "reviews.review"}
ACTIVITIES = {"build": "implementing", "repair": "implementing", "look at": "implementing", "correct": "fixing",
              "review": "review"}


def logged(step):
    """Whether a Given says the batch has a run log."""
    return any(f.get("batch") for f in step.context.get("given", {}).get("run log", {}).values())


def write(step, S, project, batch):
    """The transcripts of the node runs and the run log, kept in `step.context["runs world"]`."""
    if not logged(step):
        return
    given = step.context["given"]
    kept = step.context["runs world"] = {}
    entries = []
    for k, name in enumerate(sorted(given.get("node run", {})), 1):
        operation = given["node run"][name].get("operation", "build")
        session, count = "run-%s" % name, 2 + k
        S._testing().write_session(project, session, S._testing().store_rows(
            session, [S._iso(100 + 10 * k + n) for n in range(count)]))
        kept[name] = (session, count, operation)
        entries.append({"run": k, "operation": OPERATIONS[operation], "task": "t1", "start": S._iso(90 + k),
                        "duration": 1.0, "outcome": "done", "reason": None, "cost": 0.5, "tokens": None,
                        "permission denials": None, "session": session})
    folder = batch_git.trees_dir(step.repo) / ("%s-driver" % batch)
    folder.mkdir(parents=True, exist_ok=True)
    (folder / langgraph_log.LOG_FILE).write_text("".join(json.dumps(e) + "\n" for e in entries), encoding="utf-8")


def cost_of(step, activity):
    """The cost of the requests of the node runs whose activity is `activity`, priced as the repository prices them."""
    kept = step.context["runs world"]
    return round(sum(sys.modules["shop_telemetry_sessions_world"].request_cost(step, count)
                     for _, count, operation in kept.values() if ACTIVITIES[operation] == activity), 6)
