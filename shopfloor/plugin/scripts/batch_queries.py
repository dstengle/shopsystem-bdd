"""The collection queries a batch's driver reads (decision 0193): `work batch route`'s routing decisions
(batch_route_build) read a batch through these alone (the poll of `work batch next` retired, i1637). Each reads the
batch's tasks, branches and items as they stand and changes nothing: the tasks of an item still `in-batch` (`in_batch`, `tasks`), the open `fix now` findings no commit cites (`unfixed`), the running
tasks whose branch holds a kept change citing their item, or whose item holds no requirement and no chore
(`built`, `nothing_to_build`), whether a task's branch holds an amendment citing its item (`amended`),
the first two tasks whose branches conflict (`conflict`), every task whose branch holds a kept change of its own citing no item it may cite (`uncited`), every task
whose branch holds a kept change no task has of its own that cites no item of the batch (`held_uncited`), the task whose
branch a merge on a task's own line merges (`merged_task`), whether a correction of an item's findings is still to come
(`correcting`), whether every item of the batch is parked (`parked`) and whether every task is done (`all_done`)."""
import backlog_chore
import backlog_items
import batch_commits
import batch_corrections
import batch_findings
import batch_fix
import batch_git
import batch_merge
import batch_tasks
from plumbing.shop_files import Refused


def in_batch(root, task):
    """Whether the task's item is still `in-batch`."""
    try:
        return backlog_items.find(root, task.item).status == "in-batch"
    except Refused:
        return False


def tasks(root, batch):
    """The batch's tasks of items still `in-batch`, in plan order."""
    return [t for t in batch.tasks if in_batch(root, t)]


def all_done(batch, held):
    """Whether the batch is `building`, holds tasks of in-batch items `held`, and every one of them is `done`."""
    return batch.status == "building" and bool(held) and all(t.status == "done" for t in held)


def unfixed(root, batch):
    """The open `fix now` findings with no commit on their item's branch citing them since the last review, an
    amendment's not counted until the finding's correction completed (i1820)."""
    cited = batch_fix.corrections(root, batch)
    return [f for f in batch_findings.open_findings(root, batch.name) if not cited.get(f.fid)]


def correcting(root, batch, item, finding):
    """Whether the review finding `finding` (its id) is still open, or a correction of another open finding on `item` is
    under way (r570): one is where it is kept, which it is until the batch is resumed, and its finding still open."""
    still = {f.fid for f in unfixed(root, batch) if f.item == item}
    return finding in still or bool(still & set(batch_corrections.kept(root, batch.name)))


def _citing(root, since, branch, item):
    """Of each commit on `branch` after `since` with an `Item: <item>` trailer, whether it is an amendment `work batch
    amend` applied, by its `Applied:` (or, before b874, `Laid:`) trailer."""
    out = batch_git.git(root, "log", "--format=%(trailers:key=Applied,valueonly,separator=%x2c)"
                        "%(trailers:key=Laid,valueonly,separator=%x2c)%x09"
                        "%(trailers:key=Item,valueonly,separator=%x2c)", "%s..%s" % (since, branch)).stdout
    rows = (line.split("\t", 1) for line in out.splitlines() if "\t" in line)
    return [bool(laid.strip()) for laid, cited in rows if item in {c.strip() for c in cited.split(",")}]


def cites(root, since, branch, item):
    """Whether a commit on `branch` after `since` cites `item` and is no amendment, which cites the item but builds
    nothing (b698)."""
    return not all(_citing(root, since, branch, item))


def nothing_to_build(root, task):
    """Whether the task's item holds no requirement and no chore: only model lines or terms, which the batch's
    opening already wrote, so its task is finished with no build asked (batches r368, i1281)."""
    try:
        item = backlog_items.find(root, task.item)
        return not batch_tasks.item_ids(root, item) and backlog_chore.read(item) is None
    except Refused:
        return False


def built(root, batch, held):
    """The ids of the running tasks of `held` whose branch holds a commit citing the task's item since the batch's
    lines commit: the kept change its subagent reported; or whose item holds nothing to build (r368)."""
    found = set()
    for task in [t for t in held if t.status == "running"]:
        if nothing_to_build(root, task):
            found.add(task.task)
            continue
        try:
            if cites(root, batch_tasks.lines_commit(root, batch, task), task.branch, task.item):
                found.add(task.task)
        except Refused:          # no such branch yet: nothing built on it
            pass
    return found


def amended(root, batch, task):
    """Whether the task's branch holds an amendment citing its item since the batch's lines commit (r396)."""
    try:
        return any(_citing(root, batch_tasks.lines_commit(root, batch, task), task.branch, task.item))
    except Refused:          # no such branch yet: nothing amended on it
        return False


def conflict(root, held):
    """(the later task, the earlier one, the files) of the first two tasks whose branches conflict, in plan order, or
    None."""
    for j, later in enumerate(held):
        for earlier in held[:j]:
            files = batch_merge.clashes(root, earlier.branch, later.branch)
            if files:
                return later, earlier, files
    return None


def uncited(root, batch, held):
    """[(the task, its first own kept change that cites no item it may cite)] of every task whose branch holds one of
    its own since its lines commit, in plan order, or None: what `work batch review` refuses (i1239, r342). A kept change
    is the task's own on its branch's first-parent line, so a task whose branch merged another's holding one is not
    told to amend it too (i1361); one on two tasks' first-parent lines (a fast-forward) is the first task's."""
    found, seen = [], set()
    for task in held:
        try:
            bare = batch_commits.uncited(root, batch_tasks.lines_commit(root, batch, task), task.branch,
                                         batch_tasks.citable(root, batch, task), own=True)
        except Refused:
            continue
        bare = [b for b in bare if b.split()[0] not in seen]
        seen.update(b.split()[0] for b in bare)
        if bare:
            found.append((task, bare[0]))
    return found or None


def held_uncited(root, batch, held):
    """[(the task, the first kept change its branch holds that no task of `held` has on its own first-parent line and
    that cites no item of the batch)] of every such task, in plan order, or None: a kept change merged into the tasks'
    branches from a side branch, which `uncited` gives no task (r351, r359, r360)."""
    names = [t.item for t in batch.tasks]
    since, own = {}, set()
    for task in held:
        try:
            since[task.task] = batch_tasks.lines_commit(root, batch, task)
            own.update(b.split()[0] for b in batch_commits.uncited(root, since[task.task], task.branch, [], own=True))
        except Refused:
            continue
    found = []
    for task in [t for t in held if t.task in since]:
        bare = [b for b in batch_commits.uncited(root, since[task.task], task.branch, names)
                if b.split()[0] not in own]
        if bare:
            found.append((task, bare[0]))
    return found or None


def _was_tip(root, sha, branch):
    """Whether the commit `sha` is held by `branch` or was once its tip, as its reflog keeps it: a branch rewritten
    since (an amended commit) no longer holds what it held when it was merged."""
    try:
        if batch_git.git(root, "rev-list", "--max-count=1", "^%s" % branch, sha).stdout.strip() == "":
            return True
        return sha in batch_git.git(root, "reflog", "show", "--format=%H", "refs/heads/%s" % branch).stdout.split()
    except Refused:
        return False


def merged_task(root, batch, task, held):
    """The first other task of `held` whose branch a merge commit on the task's own first-parent line, since its lines
    commit, merges (r359): the merge's merged side was that branch's tip, held by it or kept in its reflog, or the
    merge's subject names the branch; None when no such merge is on the line (r360)."""
    try:
        out = batch_git.git(root, "log", "--first-parent", "--merges", "--format=%P%x00%s",
                            "%s..%s" % (batch_tasks.lines_commit(root, batch, task), task.branch)).stdout
    except Refused:
        return None
    for entry in out.splitlines():
        parents, _, subject = entry.partition("\x00")
        for other in [t for t in held if t.task != task.task and t.branch != task.branch]:
            if "'%s'" % other.branch in subject or any(_was_tip(root, p, other.branch) for p in parents.split()[1:]):
                return other
    return None


def parked(root, batch):
    """Whether the batch holds items and every one of them is `needs-input` (b722)."""
    try:
        return bool(batch.tasks) and all(backlog_items.find(root, t.item).status == "needs-input" for t in batch.tasks)
    except Refused:
        return False
