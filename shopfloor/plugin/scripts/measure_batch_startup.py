"""A batch's start-up, digressions and review waits (capability measurement, b1003): of the main sessions' requests in
the batch's window, only the start-up of the session that started the batch is the batch's (from the batch's start
to its dispatch of the driver described `<batch> driver`, or to the window's end with no driver); every other one is
a digression, counted in no role of the batch, as is each subagent whose description does not name the batch (b1156,
measurement r15). A review's wait runs from the last request of its reviewer (the
subagent described `<batch> review <k>`, else a review node run's session, i1474) to the commit that recorded the
review. Standard library only."""
import datetime
import subprocess

import batch_findings
import measure_cost
from plumbing.transcripts import moment


def _second(at):
    return at.replace(microsecond=0)


def described(types, *words):
    """The agents whose description starts with `words`."""
    return {agent for agent, (_, text) in types.items() if (text or "").split()[:len(words)] == list(words)}


def starting_session(requests, types, batch, started):
    """The session that started the batch: the one its driver ran in; else the main session with the last request at
    or before the start (the one that ran `work batch start`); else the first main session after it."""
    drivers = described(types, batch, "driver")
    driven = [r.session for r in requests if r.agent in drivers]
    if driven:
        return driven[0]
    main = [r for r in requests if r.agent is None]
    before = [r for r in main if _second(r.at) <= started]
    if before:
        return max(before, key=lambda r: r.at).session
    return min(main, key=lambda r: r.at).session if main else None


def elsewhere(types, batch):
    """The agents dispatched with a description that does not name the batch (no word of it is the batch's name,
    b1156): another work's dispatch in the batch's window, as a digression. An agent with no description is left to
    the batch's roles."""
    return {agent for agent, (_, text) in types.items() if (text or "").split() and batch not in text.split()}


def split(requests, types, batch, window, runs=None):
    """(the requests counted for the batch, the digressions' requests, the starting session): a main session's
    request inside the window is a digression unless it is the starting session's at or before the driver's first
    request; every request of a subagent whose description does not name the batch and whose first request is inside
    the window is a digression's (b1156). Of a batch the graph runner ran (`runs`, measure_batch_graph, i1474), the
    requests of the sessions of its node runs are the batch's, never digressions, and the start-up ends at its first
    node run, there being no dispatch of a driver."""
    roles = runs.roles if runs else {}
    session = starting_session([r for r in requests if r.session not in roles], types, batch, window[0])
    drivers = described(types, batch, "driver")
    dispatched = min((_second(r.at) for r in requests if r.agent in drivers), default=window[1])
    if runs and runs.first:
        dispatched = _second(runs.first)
    first = {}
    for r in requests:
        first[r.agent] = min(first.get(r.agent, r.at), r.at)
    other = {a for a in elsewhere(types, batch) if a in first and window[0] <= _second(first[a]) <= window[1]}
    ours, digressions = [], []
    for r in requests:
        if r.session in roles:
            ours.append(r)
            continue
        inside = window[0] <= _second(r.at) <= window[1]
        start_up = r.session == session and _second(r.at) <= dispatched
        main = r.agent is None and inside and not start_up
        (digressions if main or r.agent in other else ours).append(r)
    return ours, digressions, session


def start_up(sessions, session):
    """The starting session's entry among the batch's sessions, as the start-up: its requests, session time, tokens
    and cost (0 requests when it has none in the window)."""
    found = next((s for s in sessions if s["agent"] is None and s["session"] == session), None)
    seconds = found["session_time_seconds"] if found else 0
    return {"session": session, "requests": found["requests"] if found else 0, "session_time_seconds": seconds,
            "session_time": measure_cost.duration(seconds),
            **{k: found[k] if found else 0 for k in measure_cost.KINDS}, "cost": found["cost"] if found else 0}


def digressions_of(entries):
    """The digressions' entries, one for each main session, as sessions_of counts them, with the role `digression`."""
    return [dict(e, role="digression", driver=False) for e in entries]


def recorded_at(root, batch, k):
    """The time of the commit that added review k's record, or None."""
    done = subprocess.run(["git", "log", "--diff-filter=A", "--format=%cI", "--", batch_findings.rel_of(root, batch, k)],
                          cwd=root, capture_output=True, text=True)
    times = done.stdout.split() if done.returncode == 0 else []
    return moment(times[-1], batch_findings.rel_of(root, batch, k)) if times else None


def reviewed_last(batch, number, at, requests, types, runs=None):
    """The last request of review `number`'s reviewer, or None: the agent dispatched as `<batch> review <k>`, when
    there is one; else, of a batch the graph runner ran (`runs`), the session of a review node run whose last request
    is the latest at or before the review's record (`at`), as reviews and review node runs need not match one to one:
    the workflow may have run some of the reviews, and a broken review is run again (i1474)."""
    agents = described(types, batch, "review", str(number))
    dispatched = [r.at for r in requests if r.agent in agents]
    if dispatched or not runs or not at:
        return max(dispatched, default=None)
    last = {}
    for r in requests:
        if r.session in runs.reviews:
            last[r.session] = max(last.get(r.session, r.at), r.at)
    return max((t for t in last.values() if _second(t) <= at), default=None)


def review_waits(root, batch, reviews, requests, types, runs=None):
    """Each review's wait: from its reviewer's last request (reviewed_last) to its record, in seconds (None when
    either is not found)."""
    out = []
    for review in reviews:
        at = recorded_at(root, batch, review.number)
        last = reviewed_last(batch, review.number, at, requests, types, runs)
        seconds = round((at - _second(last)) / datetime.timedelta(seconds=1)) if last and at else None
        out.append({"review": review.number, "seconds": seconds,
                    "duration": None if seconds is None else measure_cost.duration(seconds)})
    return out
