"""The task a batch's refused submit is to be fixed by (b696, batches r149).

`work batch review` keeps the ids of the tests its failed whole-suite run named, as batch_rerun keeps a task's, under
the batch's own name (`<git common dir>/shopsystem-bdd/rerun/batch-<n>`), never committed; a passing run forgets
them. While they are kept, they are the scenarios that break in the batch's workspace, and the batch poll gives the
step `fix task` with the task of the item whose change broke them (`task_of`): the first task one of whose item's
scenarios (a scenario of `features/<capability>.feature` on the task's branch tagged with one of its requirement
ids) a failed id names, else none: the poll then says `look at failure` with the failed tests and no task (b703,
batches r162). That a task's change reaches a failed test is no proof that it broke it (i1560).

Whose change broke a test of no item's is told by running it: `work batch review` runs the failed tests, those alone,
in each task's own workspace (`try_alone`) and keeps which failed in whose beside the failed ids
(`rerun/batch-<n>.alone`). The graph's routing reads it (`alone`, batches r460); one that failed in no task's own is
broken by the tasks together (r461).

A fix (b713, batches r161-r163) is a commit on a task's branch newer than the refused submit: `work batch review`
keeps each task branch's head as it submits (`submitted`, beside the failed ids, `rerun/batch-<n>.heads`), and while
the failed ids are kept, a task branch that holds a commit its kept head does not is fixed (`fixed`); the poll then
says `submit batch`, not `fix task` nor `look at failure`, whose run tests the fix."""
import re

import backlog_items
import batch_rerun
import batch_tasks
import outcome_read
from batch_git import git, remove_tree, tree_for
from plumbing import layout
from plumbing.shop_files import Refused


def failed(root, batch):
    """The ids the batch's last whole-suite run named failed, kept until a run passes."""
    return batch_rerun.kept(root, batch.name)


def _heads_key(batch):
    return "%s.heads" % batch.name


def submitted(root, batch, tasks):
    """Each task's branch head kept as the batch is submitted, so that a later commit on it reads as a fix."""
    heads = []
    for task in tasks:
        try:
            heads.append("%s %s" % (task.branch, git(root, "rev-parse", task.branch).stdout.strip()))
        except Refused:
            continue
    batch_rerun.keep(root, _heads_key(batch), heads)


def fixed(root, batch, tasks):
    """Whether a fix exists: the batch's failed run is kept and a task's branch holds a commit newer than its head
    at that submit."""
    if not failed(root, batch):
        return False
    heads = dict(line.split(" ", 1) for line in batch_rerun.kept(root, _heads_key(batch)) if " " in line)
    for task in tasks:
        head = heads.get(task.branch)
        if not head:
            continue
        try:
            if git(root, "rev-list", "--count", "%s..%s" % (head, task.branch)).stdout.strip() != "0":
                return True
        except Refused:
            continue
    return False


def test_name(title):
    """The test function pytest-bdd makes of a scenario titled `title`."""
    return "test_" + re.sub(r"^\d+_*", "", re.sub(r"\W", "", title.replace(" ", "_"))).lower()


def scenarios(feature, rid):
    """The titles of the scenarios of the feature text `feature` tagged `@<rid>`."""
    found, tags = [], set()
    for line in feature.splitlines():
        text = line.strip()
        if text.startswith("@"):
            tags = set(text.split())
        elif text.startswith(("Scenario:", "Scenario Outline:")):
            if "@" + rid in tags:
                found.append(text.split(":", 1)[1].strip())
            tags = set()
    return found


def _ids(root, task):
    try:
        return batch_tasks.item_ids(root, backlog_items.find(root, task.item))
    except Refused:
        return []


def _scenario_tests(root, branch, ids):
    """(test file, test function) of each scenario of the requirement ids `ids` on `branch`."""
    found, lay = set(), layout.located(root)
    for rid in ids:
        cap, _, number = rid.partition("#")
        try:
            feature = git(root, "show", "%s:./%s" % (branch, lay.relative(lay.feature(cap)))).stdout
        except Refused:
            continue
        test = lay.relative(lay.scenario_test(cap))
        found |= {(test, test_name(title)) for title in scenarios(feature, number)}
    return found


def tasks_of(root, batch, tasks):
    """Every task of `tasks` one of whose item's scenarios a kept failed id is, else none: the tasks to fix for the
    batch's kept failed run (r344). Read on the task's own branch: the batch's, put back by a refused submit, holds no
    item's scenarios."""
    kept = {(i.partition("::")[0], i.partition("::")[2].split("[")[0]) for i in failed(root, batch)}
    return [t for t in tasks if kept & _scenario_tests(root, t.branch, _ids(root, t))] if kept else []


def task_of(root, batch, tasks):
    """The task of `tasks` to fix for the batch's kept failed run, or None when none is kept or none's item broke it."""
    found = tasks_of(root, batch, tasks)
    return found[0] if found else None


def _alone_key(batch):
    return "%s.alone" % batch.name


def _failing(root, tree, ids):
    """The tests of `ids` that fail in the workspace `tree`, run there alone: in one run, or in a run each where that
    run names none of them, as one its branch does not hold stops pytest before any test. A test whose file breaks as
    it is collected fails; one that is not there does not."""
    done = batch_tasks.run_tests(root, tree, strict=False, workspace=tree, args=ids)[1]
    if outcome_read.holds(done):
        return []
    named = batch_rerun.failed(done.stdout + done.stderr)
    broke = [i for i in ids if i in named or i.partition("::")[0] in named]
    return broke if broke or len(ids) == 1 else [i for one in ids for i in _failing(root, tree, [one])]


def try_alone(root, batch, tasks, ids, command):
    """The failed tests `ids` run alone in each task's own workspace, made for the run where it is gone and removed
    after it, and which failed in whose kept (r460, r461). One that cannot be made tells nothing of its task."""
    broke = []
    for task in tasks:
        tree = batch_tasks.tree_of(root, batch, task)
        try:
            made = tree_for(root, tree, task.branch, command)
        except Refused:
            continue
        try:
            broke += ["%s %s" % (task.task, i) for i in _failing(root, tree, ids)]
        finally:
            if made:
                remove_tree(root, tree)
    batch_rerun.keep(root, _alone_key(batch), broke)


def alone(root, batch):
    """{task id: the failed tests that fail in that task's own workspace}, as the batch's refused submit kept them."""
    found = {}
    for line in batch_rerun.kept(root, _alone_key(batch)):
        task, _, test = line.partition(" ")
        found.setdefault(task, []).append(test)
    return found
