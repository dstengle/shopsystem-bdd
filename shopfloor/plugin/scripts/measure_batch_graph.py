"""A batch the graph runner ran, read from its run log (capability measurement r18-r23, r25, r26, i1474): the log
`node-runs.jsonl` in the batch's driver folder (langgraph_log) holds a node run of each agent, with the session of its
agent, whose transcript holds its requests. A session's node run gives it its role by the node run's operation, not by
the agent role its node is bound to: a build, a repair, a look at a failure and the settling of a task's open
question (i1815) implement, a correction fixes, a review reviews. A script command's node run has
no session and counts in no role. A request of such a session is never a digression. The
batch has no dispatch of a driver, so its start-up ends at its first node run, and the wait of a review with no
dispatch described for it runs from the last request of a review node run's session. A batch
with no run log is the workflow's. Standard library only."""
import json

import batch_git
import langgraph_log
from plumbing.transcripts import moment

ROLES = {"implementers.build": "implementing", "implementers.repair": "implementing",
         "implementers.look at": "implementing", "settlers.settle": "implementing",
         "implementers.correct": "fixing", "reviews.review": "review", "reviews.mend": "review"}
TOLERANCE = 5     # the percent the agent cost may be from the node cost before a measurement says so


class Runs:
    """The node runs of a run log: each agent session's role (`roles`), the start of the first node run (`first`, or
    None), the sessions of the review node runs in the order they ran (`reviews`) and the cost its node runs give each
    agent session (`costs`): the most any of them gives, since the cost of a session resumed (a review's mend) is its
    running total, the earlier node run's cost in it."""

    def __init__(self, entries):
        self.roles, self.reviews, self.first, self.costs = {}, [], None, {}
        for entry in entries:
            at = moment(entry["start"], langgraph_log.LOG_FILE) if entry.get("start") else None
            if at and (self.first is None or at < self.first):
                self.first = at
            session, role = entry.get("session"), ROLES.get(entry.get("operation"))
            if session and role:
                self.roles[session] = role
                self.costs[session] = max(self.costs.get(session, 0.0), entry.get("cost") or 0.0)
                if role == "review" and session not in self.reviews:      # a mend goes on in its review's session
                    self.reviews.append(session)


def read(root, batch):
    """The batch's node runs, or None when it has no run log; a line that is not an entry is passed over."""
    path = batch_git.trees_path(root) / ("%s-driver" % batch) / langgraph_log.LOG_FILE
    if not path.is_file():
        return None
    entries = []
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        try:
            entry = json.loads(line)
        except ValueError:
            continue
        if isinstance(entry, dict):
            entries.append(entry)
    return Runs(entries)


def cost_difference(runs, sessions):
    """How far the cost measured of the agents' sessions (`agent_cost`, of the entries of `sessions` a node run is of)
    is from the cost their node runs give (`node_cost`): `percent` of the node cost, under 0 when below it; None when
    it is no more than TOLERANCE either way, or no node run gives a cost (measurement r35, r39, i1833)."""
    node = sum(runs.costs.values()) if runs else 0
    if not node:
        return None
    agent = sum(s["cost"] or 0 for s in sessions if s["session"] in runs.costs)
    percent = 100 * (agent - node) / node
    if round(abs(percent), 6) <= TOLERANCE:
        return None
    return {"percent": round(percent, 2), "agent_cost": round(agent, 6), "node_cost": round(node, 6)}


def driver(runs):
    """What ran the batch: the graph runner when it kept a run log, else the workflow."""
    return "workflow" if runs is None else "graph runner"
