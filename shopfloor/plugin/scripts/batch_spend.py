"""What a building batch has spent so far (batches r462, i1622), read from its sessions as `measure batch` reads them
at its close (measure_batch): the sessions of its window from its opening until now, each with its session time and
cost. A task's agent time is the session time of the subagents described `<batch> t<k> ...` (the task's build and its
fixes); the batch's cost is the cost of every session counted for it. Only transcripts written since the batch opened
are read. Standard library only."""
import measure_batch
import measure_batch_graph
import measure_batch_read
import measure_batch_sessions
import measure_batch_startup
import measure_cost
from plumbing.transcripts import moment


def _task_of(description, batch):
    """The task `t<k>` a subagent's description names after the batch's name, else None."""
    words = (description or "").split()
    return words[1] if len(words) >= 2 and words[0] == batch and words[1][:1] == "t" and words[1][1:].isdigit() \
        else None


def spent(root, batch, sessions_dir=None):
    """{"agent time": {task: seconds}, "cost": dollars} of the batch `batch` (a plan) so far; a task with no session
    has 0 seconds."""
    started = measure_batch.window_of(root, batch)["started"]
    stop = measure_batch.now()
    start = moment(started, batch.name) if started else stop
    directory = sessions_dir or measure_batch_read.sessions_dir(root)
    requests = measure_batch_read.requests_of(directory, since=start)
    types = measure_batch_read.agent_types(directory)
    runs = measure_batch_graph.read(root, batch.name)
    ours, _, _ = measure_batch_startup.split(requests, types, batch.name, (start, stop), runs)
    sessions = measure_batch_sessions.sessions_of(ours, types, (start, stop), None, measure_cost.prices(root),
                                                  batch=batch.name, parents=measure_batch_read.parents(directory),
                                                  roles=runs.roles if runs else None)
    seconds = {t.task: 0 for t in batch.tasks}
    for one in sessions:
        task = _task_of(types.get(one["agent"], (None, None))[1], batch.name) if one["agent"] else None
        if task in seconds:
            seconds[task] += one["session_time_seconds"]
    return {"agent time": seconds, "cost": round(sum(s["cost"] or 0 for s in sessions), 6)}
