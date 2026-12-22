"""`work batch review` (capability batches r7, r11-r13, reviews r24-r27; workflow simplification plan 4, D5, D10,
D11): the batch published as one pull request, each refusal naming the reason submit declares.

Under the lock: every task of an `in-batch` item must be `done`, and every commit on their branches since the lines
commit must cite its item (or an earlier in-batch item, whose branch it merged) and leave `.shop/` alone. Then, in the
batch's worktree, the specification is rebuilt from the batch's base with every in-batch item applied in task order,
in one commit citing them (batch_rebuild, reviews r17-r20, b874: a parked item applied nowhere), the merge an earlier
submit made of an item parked since taken off with its changelog entry (batch_parked, reviews r44-r47, i1838), each in-batch item's
branch is merged into `batch-<n>` with `--no-ff` in task order, each after the ones before, the paths the apply writes
kept as the rebuild holds them with what the task changed there after its last apply, a change that does not merge
refused naming the path (batch_merge) (a parked item's branch never is, so its commits stay out; one that does not
merge but that a later item's branch holds is merged through it: `_merge_all`, reviews r22, b72), the tasks'
changelog entries written into the changelog and removed (batch_changelog, batches r552), the features the merged
generator writes otherwise written again in one commit (batch_features, batches r532, b893), a group of the merged
specification with no scenario refused (batch_scenarioless, reviews r35, i1702), and one that violates any rule
(batch_violations, reviews r36, i1704), the tests run there (the ids a failed run names kept under the batch's name, batch_rerun, for the poll's `fix task`:
batch_broken, b696, with each task branch's head as submitted, so that a later commit reads as a fix, b713), the checks of
the batch's next review brief run beside them (batch_check_runs, i1736), then the tests of each context check of the
shop that watches a file the batch changes (batch_watched, reviews r48, r49, r51, r52, i1840), the branch is pushed to the base's remote, and a draft pull request is created through gh unless the
batch has one already (plan 5's fix loop pushes only, once each commit since the last review cites an open finding
and each open finding has a commit: `batch_fix.check`). Last, the batch is `in-review` with its pull request,
committed on the base. A refusal while merging, testing, pushing or creating puts `batch-<n>` (and the remote's) back
where it was and commits nothing, but for the first refusal in a row for a breaking scenario of no item in the batch:
the tests that broke are run alone in each task's own workspace, to tell whose change breaks them (batch_broken's
`try_alone`, batches r460, i1560), and the batch's workspace is kept as it was tested, every task's branch merged, for
the repair of one the tasks break together (r461, i1423)."""
import shutil
import subprocess

import backlog_items
import batch_base_merge
import batch_brief
import batch_broken
import batch_changelog
import batch_check_runs
import batch_features
import batch_fix
import batch_merge
import batch_parked
import batch_plan
import batch_queries
import batch_rebuild
import batch_refusals
import batch_rerun
import batch_scenarioless
import batch_timings
import batch_violations
import batch_watched
from batch_commits import uncited
from batch_git import (
    discard,
    git,
    locked,
    push,
    remote,
    remote_head,
    remove_tree,
    tree_for,
    tree_path,
    trees_path,
)
from batch_tasks import (
    building,
    citable,
    item_ids,
    lines_commit,
    task_label,
    tests_pass,
    under_shop,
)
from plumbing import batch_gh
from plumbing.shop_files import Refused

COMMAND = "work batch review"
# the refusals submit declares (the domain model's execution module, reviews r24-r27): each named in what it prints
NOT_DONE, UNCITED, CONFLICTING = "task not done", "kept change citing no item", "conflicting kept change"
BREAKING = "breaking scenario"


def title(batch, items):
    return "%s: %s" % (batch.name, "; ".join(i.title for i in items))


def body(root, batch):
    """The pull request's body (D11): each in-batch item with its requirement ids, each parked one named."""
    lines = ["The %s batch: each item's requirement lines are built, its generated scenarios its acceptance tests."
             % batch.name, ""]
    for task in batch.tasks:
        item = backlog_items.find(root, task.item)
        if item.status == "in-batch":
            lines.append("- %s: %s" % (backlog_items.label(item), ", ".join(item_ids(root, item))))
        else:
            lines.append("- parked: %s (%s)" % (backlog_items.label(item), item.status))
    return "\n".join(lines) + "\n"


def checked(root, batch):
    """The tasks of the in-batch items, once each is done and its commits are as the review wants (r12, r13)."""
    tasks = [(t, backlog_items.find(root, t.item)) for t in batch.tasks]
    mine = [(t, i) for t, i in tasks if i.status == "in-batch"]
    late = [t for t, _ in mine if t.status != "done"]
    if late:
        raise Refused("\n".join("%s: %s: %s is %s, not done: %s" % (COMMAND, batch.name, task_label(root, t), t.status,
                                                                   NOT_DONE) for t in late),
                      reason=NOT_DONE, names=["task:%s" % t.task for t in late])
    if not mine:
        raise Refused("%s: %s has no item that is in-batch" % (COMMAND, batch.name))
    for task, item in mine:
        since = lines_commit(root, batch, task)
        shop = under_shop(root, since, task.branch)
        if shop:
            raise Refused("%s: %s: a commit on %s changes %s, which only the base branch's batch commands change" % (
                COMMAND, task_label(root, task), task.branch, ", ".join(shop)))
        bare = uncited(root, since, task.branch, citable(root, batch, task))
        if bare:
            raise Refused("%s: %s: %s: a commit on %s cites no item (an `Item: %s` line): %s" % (
                COMMAND, task_label(root, task), UNCITED, task.branch, item.name, "; ".join(bare)),
                reason=UNCITED, names=["kept change:%s" % bare[0].split()[0]])
    return mine


def _merge(root, tree, batch, task, item, mine, owned):
    """The item's branch merged after the ones before it; a conflict left names, as text and as `item:` and `file:`
    names, the item, each file and the other items whose branches conflict with it there (reviews r26, i1279). git's
    merge failing with no path in conflict is no conflict: batch_merge's `Unmerged` goes on as it is."""
    others = [(backlog_items.label(i), t.branch, i.name) for t, i in mine if t.branch != task.branch]
    try:
        batch_merge.merge(tree, task.branch, "%s: %s\n\nItem: %s" % (batch.name, backlog_items.label(item), item.name),
                          backlog_items.label(item), others, owned,
                          lines_commit(root, batch, task, last=True), name=item.name)   # its own changes (review f1)
        batch_merge.built(tree, task.branch, item_ids(root, item))     # a line its task built after an amend (b600)
    except Refused as refused:
        mine_name = "item:%s" % item.name
        raise Refused("%s: %s: %s: %s into %s" % (COMMAND, task_label(root, task), CONFLICTING, refused, batch.branch),
                      reason=CONFLICTING, names=[mine_name] + [n for n in refused.names if n != mine_name]) from None


def _holds(tree, branch, other):
    return subprocess.run(["git", "merge-base", "--is-ancestor", branch, other], cwd=tree).returncode == 0


def _merge_all(root, tree, batch, mine, owned):
    """Each in-batch item's branch merged in task order; one that does not merge but that a later item's branch holds
    (its fix's conflict settled there, reviews r22, b72) merged through that branch, then once more for what it changed
    on the paths the apply writes and the ids it built."""
    waiting = []
    for k, (task, item) in enumerate(mine):
        try:
            _merge(root, tree, batch, task, item, mine, owned)
        except Refused:
            if not any(_holds(tree, task.branch, t.branch) for t, _ in mine[k + 1:]):
                raise
            waiting.append((task, item))
        for held in [w for w in waiting if _holds(tree, w[0].branch, "HEAD")]:
            waiting.remove(held)
            _merge(root, tree, batch, *held, mine, owned)
            if batch_merge.built_on(tree, held[0].branch, item_ids(root, held[1])):
                git(tree, "commit", "-q", "-m", "%s: %s built\n\nItem: %s" % (
                    batch.name, backlog_items.label(held[1]), held[1].name))


def _tested(root, tree, batch):
    """The ids of the tests that failed in the whole run and succeeded alone; a run whose failures do not succeed alone
    refused with the `breaking scenario` reason, naming each scenario that broke alone too, its failure and each that
    succeeded alone (batch_rerun's `breaking_alone`), else each scenario that broke (reviews r30, i1418)."""
    try:
        return tests_pass(root, tree, "%s: %s" % (COMMAND, batch.name), key=batch.name,
                          alone=True, of=(batch.name, "submit"))     # its failures kept (b696), or passed alone (b1188)
    except Refused as refused:
        kept = batch_broken.failed(root, batch)
        if not kept:       # a run that names no failed test (its command did not run): no scenario broke
            raise
        names = list(refused.names) if any(n.startswith("scenario:") for n in refused.names) else [
            "scenario:%s" % i for i in kept]
        broke = [n.split(":", 1)[1] for n in names if n.startswith("scenario:")]
        raise Refused("%s: %s: %s: %s\n%s" % (COMMAND, batch.name, BREAKING, ", ".join(broke), refused),
                      reason=BREAKING, names=names) from None


def _timed(root, tree, batch):
    """`_tested`, the brief's checks run beside it (i1736) and its duration kept (b73)."""
    with batch_check_runs.beside(root, tree, batch, batch_brief.runs), batch_timings.timed(root, batch.name, "review"):
        return _tested(root, tree, batch)


def _put_back(root, tree, before, name, branch, remote_before, pushed):
    git(tree, "reset", "-q", "--hard", before)
    if pushed:
        target = ("+%s:refs/heads/%s" % (remote_before, branch)) if remote_before else ":refs/heads/%s" % branch
        subprocess.run(["git", "push", "-q", name, target], cwd=root, capture_output=True)


def review(root, name):
    """(the pull request's URL (r8), the ids of the tests that failed in the whole run and succeeded alone, reviews
    r23): the batch merged, tested, pushed and published, and `in-review`; a refusal kept as one of the batch's
    refused submits in a row with its reason, and nothing of a review brief for its head (batch_check_runs), and a
    submit done forgets them (batch_refusals, batches r511)."""
    batch = batch_plan.find(root, name)
    with batch_refusals.submitting(root, batch.name), batch_check_runs.thrown_away(root, batch):
        return _review(root, name)


def _beside(root, batch):
    """batch_tasks' `tests_pass`, the checks of the batch's review brief run beside the tests (i1736)."""
    def run(root, tree, *args, **kwargs):
        with batch_check_runs.beside(root, tree, batch, batch_brief.runs):
            return tests_pass(root, tree, *args, **kwargs)
    return run


def _review(root, name):
    with locked(root, writes=False):        # it writes no item, so none waits for its tests (i1893)
        if batch_plan.find(root, name).status == "awaiting-merge":     # its branch merged its base (b492)
            batch = batch_plan.find(root, name)
            return batch_base_merge.resubmit(root, batch, COMMAND, _beside(root, batch))
        batch = building(root, name, COMMAND)
        mine = checked(root, batch)
        batch_fix.check(root, batch, mine, COMMAND)     # a batch with a recorded review: its fixes (plan 5, D11)
        fresh = not trees_path(root).is_dir()
        tree = tree_path(root, batch.name)
        try:
            made = tree_for(root, tree, batch.branch, COMMAND)
        except BaseException:
            if fresh:
                shutil.rmtree(trees_path(root), ignore_errors=True)
            raise
        discard(tree)       # a change left in a kept workspace is never submitted (reviews r34, i1434)
        before = git(tree, "rev-parse", "HEAD").stdout.strip()
        where = remote(root, batch.base)
        remote_before, pushed = remote_head(root, where, batch.branch), False
        try:
            owned = batch_rebuild.rebuild(root, tree, batch, list({i.name: i for _, i in mine}.values()),
                                          [(t.branch, item_ids(root, i)) for t, i in mine], COMMAND)   # r17-r20
            batch_parked.take_off(root, tree, batch, mine, owned, COMMAND)      # r44-r47, i1838
            _merge_all(root, tree, batch, mine, owned)
            batch_changelog.gather(tree, batch.name, [t for t, _ in mine], [i.name for _, i in mine])  # b1185
            batch_broken.submitted(root, batch, [t for t, _ in mine])      # a later commit a fix (b713)
            try:
                batch_features.keep(tree, batch.name, [i.name for _, i in mine], batch.name, COMMAND)      # r532, b893
            except batch_features.Unwritten:       # a line that does not parse fails it: its rule is named first (r37)
                batch_violations.check(tree, COMMAND, batch.name)
                raise
            batch_scenarioless.check(tree, COMMAND, batch.name)     # no group left with no scenario (r35, i1702)
            batch_violations.check(tree, COMMAND, batch.name)       # no rule violated (r36, i1704)
            passed = batch_watched.tested(root, tree, batch, COMMAND, lambda: _timed(root, tree, batch))    # r48-r52
            push(root, where, batch.branch, COMMAND)
            pushed = True
            url = batch.pull_request or batch_gh.create(
                root, batch.base, batch.branch, title(batch, [i for _, i in mine]), body(root, batch), COMMAND)
        except Refused as refused:
            if _kept_as_tested(root, batch, refused):
                batch_broken.try_alone(root, batch, [t for t, _ in mine], [
                    n.split(":", 1)[1] for n in refused.names if n.startswith("scenario:")], COMMAND)
            else:
                _put_back(root, tree, before, where, batch.branch, remote_before, pushed)
                _drop(root, tree, made, fresh)
            raise
        except BaseException:
            _put_back(root, tree, before, where, batch.branch, remote_before, pushed)
            _drop(root, tree, made, fresh)
            raise
        batch.status, batch.pull_request = "in-review", url
        batch_plan.commit(root, batch, [], "%s: %s -> in-review %s" % (COMMAND, batch.name, url))
        return url, passed


def _kept_as_tested(root, batch, refused):
    """Whether the refused submit's workspace is kept as it tested the batch, every task's branch merged (batches r461,
    i1423): a breaking scenario of no item in the batch, the first such refusal in a row, so its failure is seen there;
    else (an item's scenario broke, or a repair did not mend it, r373, or only a context check's test broke, r52) the
    batch is put back."""
    if refused.reason != BREAKING or not any(n.startswith("scenario:") for n in refused.names):
        return False
    if batch_broken.task_of(root, batch, batch_queries.tasks(root, batch)) is not None:
        return False
    before = batch_refusals.kept(root, batch_refusals.submit_key(batch.name))
    why = batch_refusals.reason(refused, batch_rerun.kept(root, batch.name))
    return not (before["reason"] == why and before["count"] >= 1)


def _drop(root, tree, made, fresh):
    """The worktree (and its directory) this review made removed, so the checkout is as it was."""
    if made:
        remove_tree(root, tree)
    if fresh:
        shutil.rmtree(trees_path(root), ignore_errors=True)

