"""The routing decisions of a submit refused for a breaking test of a context check, no scenario of the batch's own
breaking (batches r566, r567, i1840), registered with batch_route_build's `decides`: which files and tests are read of
the refusal's names (batch_watched's `groups`), and whose they are of the kept changes on each task's branch
(`touched`). Each task that touches such a file is repaired with the files it touches, the tests and their failures
while the batch's submit is refused at most twice in a row; at the third its item is parked, naming the reason."""
import batch_queries
import batch_watched
from batch_route_build import decides, repair
from batch_route_review import BREAKING, park, repairing


def _breaking(run):
    """[(task, {"file", "test", "failure"})] of every task of an in-batch item whose kept change touches a file a
    context check that broke watches: those files, and the tests of each such check with their failures."""
    broke, found = batch_watched.groups(run.names), []
    for task in batch_queries.tasks(run.root, run.batch) if broke else ():
        mine, held = batch_watched.touched(run.root, run.batch, task), {"file": [], "test": [], "failure": []}
        for check in broke:
            files = [f for f in check["file"] if f in mine]
            if files:
                held["file"] += [f for f in files if f not in held["file"]]
                held["test"] += check["test"]
                held["failure"] += check["failure"]
        if held["file"]:
            found.append((task, held))
    return found


@decides("batches.submit", "refused", "batches#r566", "implementers.repair", reason=BREAKING, precondition=True)
def repair_watched(run):
    """r566: while the batch's submit is refused at most twice in a row, each task whose kept change touches the file a
    context check watches is repaired with the file, the breaking test and the batch brief, on its own branch."""
    found = _breaking(run) if repairing(run) else []
    return [repair(run, t, branch=t.branch, kept_change=run.kept_change(t.branch), **held) for t, held in found] or None


@decides("batches.submit", "refused", "batches#r567", "batches.park", reason=BREAKING, precondition=True)
def park_watched(run):
    """r567: the item of such a task is parked, naming the reason, when the submit is refused a third time in a row."""
    found = [] if repairing(run) else _breaking(run)
    return park(run, [t.item for t, _ in found]) if found else None
