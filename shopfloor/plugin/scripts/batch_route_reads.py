"""Which of two lines repairs a task whose finish is refused with the `breaking scenario` reason (batches r361, r465,
i1516): r465 when every failed test the refusal names (`scenario:<id>`) reads a file the task's kept change touches
(batch_reach's `reads`: the test's text, as the task's branch holds it, names the file), r361 otherwise. The kept change
is every commit on the task's branch after its lines commit (batch_tasks' `lines_commit`); a branch git cannot read
touches nothing, so r361 repairs."""
import batch_reach
import batch_tasks
from batch_git import git
from plumbing.shop_files import Refused


def _tests(run):
    return list(dict.fromkeys(n.split(":", 1)[1].split("::")[0].strip() for n in run.names
                              if n.startswith("scenario:")))


def reading(run):
    """Whether every failed test the refused finish of the run's task names reads a file its kept change touches."""
    tests = _tests(run)
    if not tests or run.task is None:
        return False
    try:
        since = batch_tasks.lines_commit(run.root, run.batch, run.task)
        changed = batch_reach.touched(git, run.root, since, run.task.branch)
        texts = [git(run.root, "show", "%s:./%s" % (run.task.branch, test)).stdout for test in tests]
    except Refused:
        return False
    return bool(changed) and all(any(batch_reach.reads(text, p) for p in changed) for text in texts)


GUARDS = {"batches#r361": lambda run: not reading(run), "batches#r465": reading}
