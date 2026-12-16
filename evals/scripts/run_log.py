"""The node runs of a batch's run log, read into the figures of the attempt the batch is of.

The shop program keeps the log of a batch's graph run in the batch's driver folder, beside the graph run it names in
its answer to `work batch run` (`graph run`): `node-runs.jsonl` (`LOG`), one JSON object a line for each node run, with
its `operation`, `start`, `duration` (seconds), `outcome`, `reason`, `cost` (dollars), `tokens` ({input, output,
cache read, cache creation}), `permission denials` and the `session` of its agent; a node run of a script has no
session. A line that is no entry is passed over.

An attempt's cost is the sum of its node runs' costs, the node run of an agent that was killed (`killed`: it tells no
cost and did not end done) counted at the task's budget, so that a spend is never told too low; its tokens the sum
of each kind (`KINDS`), None where an agent's node run tells none; its time from the start of its first node run to the
end of its last; each agent's node run is told in `agents`.
Standard library only."""
import datetime
import json
from pathlib import Path

LOG = "node-runs.jsonl"
KINDS = {"output_tokens": ("output",), "new_input_tokens": ("input", "cache creation"),
         "cache_read_tokens": ("cache read",)}
REVIEW = "reviews.review"
REPAIRS = ("implementers.repair", "implementers.correct", "implementers.look at")


def located(said, notes, batch):
    """The run log of `batch`: beside the graph run the shop program's answer `said` names, else in the folder named
    `<batch>-driver` under the checkout `notes`; None when there is none."""
    named = ((said or {}).get("content") or {}).get("graph run") if isinstance((said or {}).get("content"), dict) \
        else None
    if named and (Path(named).parent / LOG).is_file():
        return Path(named).parent / LOG
    return next(iter(sorted(Path(notes).glob("**/%s-driver/%s" % (batch, LOG)))), None)


def read(path):
    """The node runs the log at `path` holds, [] where there is no log."""
    if path is None or not Path(path).is_file():
        return []
    entries = []
    for line in Path(path).read_text(encoding="utf-8", errors="replace").splitlines():
        try:
            entry = json.loads(line)
        except ValueError:
            continue
        if isinstance(entry, dict):
            entries.append(entry)
    return entries


def started(entry):
    """The start of a node run, as seconds since the epoch; None where it tells none."""
    try:
        return datetime.datetime.fromisoformat(str(entry.get("start"))).timestamp()
    except ValueError:
        return None


def number(value):
    return value if isinstance(value, (int, float)) and not isinstance(value, bool) else None


def tokens(entry, kind):
    held = entry.get("tokens")
    if not isinstance(held, dict):
        return None
    return sum(number(held.get(name)) or 0 for name in KINDS[kind])


def span(entries):
    """The seconds from the start of the first node run to the end of the last; their durations summed where a start
    is not told."""
    times = [(started(e), number(e.get("duration")) or 0.0) for e in entries]
    if not times:
        return 0.0
    if any(at is None for at, _ in times):
        return round(sum(d for _, d in times), 3)
    return round(max(at + d for at, d in times) - min(at for at, _ in times), 3)


def killed(entry):
    """Whether the node run is of an agent that was killed: it ended with no final result, so it tells no cost and
    its run did not end done."""
    return bool(entry.get("session")) and number(entry.get("cost")) is None and entry.get("outcome") != "done"


def figures(entries, budget):
    """{cost, each kind of token, seconds, denials, reviews, repairs, agents} of an attempt, from its node runs."""
    agents = [e for e in entries if e.get("session")]
    cost = sum(budget if killed(e) else number(e.get("cost")) or 0.0 for e in entries)
    told = {k: [tokens(e, k) for e in agents] for k in KINDS}
    return {"cost": round(cost, 6), **{k: None if None in found else sum(found) for k, found in told.items()},
            "seconds": span(entries),
            "denials": sum(len(e.get("permission denials") or []) for e in agents),
            "reviews": sum(e.get("operation") == REVIEW for e in agents),
            "repairs": sum(e.get("operation") in REPAIRS for e in agents),
            "agents": [{"operation": e.get("operation"), "session": e.get("session"), "seconds": number(e.get("duration")),
                        "cost": number(e.get("cost")), **{k: tokens(e, k) for k in KINDS}} for e in agents]}
