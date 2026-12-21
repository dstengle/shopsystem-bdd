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


class Runs:
    """The node runs of a run log: each agent session's role (`roles`), the start of the first node run (`first`, or
    None) and the sessions of the review node runs in the order they ran (`reviews`)."""

    def __init__(self, entries):
        self.roles, self.reviews, self.first = {}, [], None
        for entry in entries:
            at = moment(entry["start"], langgraph_log.LOG_FILE) if entry.get("start") else None
            if at and (self.first is None or at < self.first):
                self.first = at
            session, role = entry.get("session"), ROLES.get(entry.get("operation"))
            if session and role:
                self.roles[session] = role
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


def driver(runs):
    """What ran the batch: the graph runner when it kept a run log, else the workflow."""
    return "workflow" if runs is None else "graph runner"
