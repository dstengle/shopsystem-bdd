"""`work batch resume`, `done` and `park` (capability batches r5, r6; workflow simplification plan 4, D10, D12,
D15-D18): one task for each item, built on its branch `batch-<n>-b<j>` in the worktree `batch-<n>-t<k>`.

`resume` sets each pending task of an `in-batch` item `running` in the worktree `work batch start` made it (b874),
and gives a task whose worktree is gone its worktree back on its branch, with the commits made so far; it reads no
input. `done` checks the task's worktree and branch and runs the tests there, where no other item's lines are but
those of an item it depends on, before it sets the task `done`. `park` sets an item `needs-input` with its question
and its task back to `pending`, its branch kept and its worktree removed, nothing taken out of any other workspace;
a worktree with uncommitted changes is refused unless `--discard` (plan 4 review, S2). A path is used as a worktree
only when it is that worktree on its branch (`batch_git.is_tree`, S1). Each change is one commit of the batch file
(and the item) on the base branch, made under the lock. The checks shared with `work batch review` are here: the lines
commit and the tests, and from batch_commits uncited commits and commits that change `.shop/`; `done`, once its worktree
is as it wants, runs every check of the change (batch_finish's `held`) and refuses once, naming what each that failed
names, with its reason (r440, r444): batch_finish's, batch_kept's, batch_changelog's (r437), the tests the change
reaches (r367), backlog_chore's, batch_violations' (r526), batch_lint's (r438) and batch_audit's (r443)."""
import shlex
from pathlib import Path

import backlog_chore
import backlog_items
import backlog_lifecycle
import backlog_lines
import backlog_moves
import batch_audit
import batch_changelog
import batch_command
import batch_corrections
import batch_failures
import batch_features
import batch_finish
import batch_fix
import batch_git
import batch_kept
import batch_lint
import batch_plan
import batch_reach
import batch_refusals
import batch_rerun
import batch_serial
import batch_timings
import batch_violations
import delivery_settings
import outcome_read
import spec_unbuilt
from batch_commits import under_shop
from batch_git import delivery, git, is_tree, locked, tree_path, uncommitted
from plumbing.shop_files import Refused

LAID, OVER, UNCITED = batch_finish.LAID, batch_finish.OVER, batch_finish.UNCITED      # finish's (r278, r300, r347)
TOUCHING, JOINING = batch_kept.TOUCHING, batch_kept.JOINING      # finish's (r379, r524)
BREAKING = "breaking scenario"      # finish's (r367)

TESTS = "python3 -m pytest -q -p work_items"


def lines_commit(root, batch, task, last=False):
    """The commit that keeps the task's item applied at opening (batch_applied, b874): the first on the task's branch
    after `forked_from` citing its item whose subject says its requirement lines (with `last`, the last such, an
    amend's too: the task's last apply); the first commit after the fork of a batch laid on its branch before b874."""
    out = git(root, "log", "--reverse", "--format=%H%x00%s", "--grep=^Item: %s$" % task.item,
              "%s..%s" % (batch.forked_from, task.branch)).stdout
    found = [sha for sha, _, subject in (line.partition("\0") for line in out.splitlines())
             if subject.startswith("%s: the requirement lines of " % batch.name)
             and (last or not subject.endswith(" amended"))]
    if found:
        return found[-1] if last else found[0]
    found = git(root, "rev-list", "--reverse", "--first-parent", "%s..%s" % (batch.forked_from, task.branch)).stdout
    if not found.split():
        raise Refused("work batch: %s has no commit after %s" % (task.branch, batch.forked_from[:7]))
    return found.split()[0]


def run_tests(root, tree, strict=True, workspace=None, unreached=(), extra=None, args=()):
    """`[batch] tests` of `.shop/delivery.toml` (default `TESTS`) run in `tree`, the plugin's scripts on PYTHONPATH
    (D12), its leading words read by batch_command's rule over `tree`, the `workspace` the tests stand for and `root`
    (batches r77, r209, r427, r435, reviews r6, b449, b940); with `strict` false, an unbuilt scenario that passes in
    `tree` is no failure (`spec_unbuilt.NONSTRICT`, batches r19); the test files `unreached` not collected (batch_reach,
    b456); `extra` more of the run's environment (batch_laid's, b488); `args` after its words (batch_rerun's, b474)."""
    words = shlex.split(delivery(root).get("batch", {}).get("tests", TESTS))
    ran, env = batch_command.read(words, tree, workspace, root)
    ran += list(args) if ran else []
    env.pop(spec_unbuilt.NONSTRICT, None)
    if not strict:
        env[spec_unbuilt.NONSTRICT] = str(Path(tree).resolve())
    env.pop(batch_reach.ENV, None)
    if unreached:
        env[batch_reach.ENV] = "\n".join(unreached)
    env.setdefault("PYTHONDONTWRITEBYTECODE", "1")      # the tests leave the worktree as they found it
    env.update(extra or {})
    return batch_command.said(words, ran), batch_command.run(ran, tree, env)


def tests_pass(root, tree, command_name, strict=True, workspace=None, unreached=(), key=None, extra=None,
               alone=False, of=None):
    """The ids of the failed tests that succeeded alone (`alone`, b1188), else refused when the tests do not hold
    (outcome_read, b943: `[batch] tests` may name a `shop` command); of a `key`, its last failures run first
    (batch_rerun, b474), and only a whole run's failures are run alone (review-1 f1); `extra` more of the run's
    environment. A task's run (a `key`, not `alone`) that names failed tests is refused with the `breaking scenario`
    reason, naming each and its failure (r367); a review's, those that broke alone too (r30). Of a run `of` (batch,
    operation), each failed test is kept, and where it passes later (batch_failures, r534)."""
    def run(args, env=None):
        return run_tests(root, tree, strict, workspace, unreached, extra={**(extra or {}), **(env or {})}, args=args)
    run = batch_failures.watched(root, tree, run, of[1] == "submit") if of else run
    command, done, whole = batch_rerun.ran(root, key, run) if key else run(()) + (True,)
    batch_failures.keep(root, tree, of, done)
    passed, again = batch_rerun.tried_alone(root, key, run, done) if alone and key and whole else ([], None)
    if not passed and not outcome_read.holds(done):
        out = done.stdout + done.stderr
        broke = batch_rerun.kept(root, key) if key and not alone else []
        names, said = batch_rerun.breaking_alone(done, again) if again else (
            batch_rerun.named(out, broke), batch_rerun.said(out, broke))
        raise Refused("%s: %sthe tests `%s` failed in %s (%s):\n%s%s" % (
            command_name, "%s: %s: " % (BREAKING, ", ".join(broke)) if broke else "", command, tree,
            outcome_read.why(done), "\n".join(out.splitlines()[-20:]), said),
            reason=BREAKING if broke else None, names=names)
    return passed


def item_ids(root, item):
    return backlog_lines.ids(backlog_lines.read(item, backlog_items.rel_of(root, item.name)))


def tree_of(root, batch, task):
    return tree_path(root, "%s-%s" % (batch.name, task.task))


def citable(root, batch, task):
    """The items a commit on the task's branch may cite (plan 4 rulings, Q2): its own, and each `in-batch` item of a
    task before it in plan order, so that a later branch may merge an earlier one's; never a parked item."""
    earlier = batch.tasks[:batch.tasks.index(task)]
    return [task.item] + [t.item for t in earlier if backlog_items.find(root, t.item).status == "in-batch"]


def task_label(root, task):
    return "%s %s" % (task.task, backlog_items.label(backlog_items.find(root, task.item)))


def building(root, name, command):
    """The batch `name`, refused unless it is `building` and `root` is on its base."""
    batch = batch_plan.find(root, name)
    batch_plan.on_base(root, batch)
    if batch.status != "building":
        raise Refused("%s: %s is %s; %s takes a batch that is building" % (command, batch.name, batch.status, command))
    return batch


def resume(root, name):
    """(the batch, [(task, its worktree or None)]) of `work batch resume` (D16)."""
    with locked(root):
        batch = building(root, name, "work batch resume")
        moved, out = [], []
        for task in batch.tasks:
            item = backlog_items.find(root, task.item)
            tree = tree_of(root, batch, task)
            if item.status != "in-batch" or task.status not in ("pending", "running"):
                out.append((task, None))
                continue
            if not is_tree(tree, task.branch):          # made at opening (b874); given back when lost
                batch_git.tree_for(root, tree, task.branch, "work batch resume", batch.branch)
            if task.status == "pending":
                task.status = "running"
                moved.append(task.task)
            out.append((task, tree))
        if moved:
            batch_plan.commit(root, batch, [], "work batch resume: %s %s running" % (batch.name, ", ".join(moved)))
        batch_corrections.drop(root, batch.name)      # none of the run before it under way (r399)
        batch_fix.trees(root, batch)    # each open finding's worktree, its task left done (plan 5, D14)
        return batch, out


def resume_said(root, batch, out):
    said = ["%s %s: plan %s" % (batch.name, batch.status, batch_plan.rel_of(root, batch.name))]
    for task, tree in out:
        item = backlog_items.find(root, task.item)
        label = "%s %s" % (task.task, backlog_items.label(item))
        if tree is not None:
            said.append("%s: running in %s on %s: build %s; then shop work batch done %s %s, or shop work batch park %s %s "
                        "--question <text>" % (label, tree, task.branch, "; ".join(backlog_chore.said(item, Path(root) / tree)[1:]) or
                        ", ".join(item_ids(root, item)), batch.name, task.task, batch.name, item.name))
        elif item.status != "in-batch":
            said.append("%s: parked (%s)" % (label, item.status))
        else:
            said.append("%s: %s" % (label, task.status))
    return "\n".join(said + batch_fix.said(root, batch, batch_fix.trees(root, batch)))


def checked(root, batch, task):
    """The head of the task's branch once its worktree, its commits and its ids are as `done` wants (D10, D12)."""
    command = "work batch done"
    label = task_label(root, task)
    if task.status not in ("running", "done"):     # a done task again once repaired after a refused submit (r335, r336)
        raise Refused("%s: %s is %s; it takes a running or done task" % (command, label, task.status))
    tree = tree_of(root, batch, task)
    if not is_tree(tree, task.branch):
        raise Refused("%s: %s has no worktree at %s; run shop work batch resume %s" % (command, label, tree, batch.name))
    loose = uncommitted(tree)
    if loose:
        raise Refused("%s: %s has uncommitted changes in %s: %s" % (command, label, tree, ", ".join(loose)))
    since = lines_commit(root, batch, task)
    shop = under_shop(root, since, task.branch)
    if shop:
        raise Refused("%s: %s: a commit on %s changes %s, which only the base branch's batch commands change" % (
            command, label, task.branch, ", ".join(shop)))
    said, branch = "%s: %s" % (command, label), task.branch
    rules = delivery_settings.code_rules(delivery(tree))
    item = backlog_items.find(root, task.item)
    ids, head = item_ids(root, item), git(tree, "rev-parse", "HEAD").stdout.strip()
    layout_held, size_held = "layout" in rules, "size" in rules     # where the settings hold them (r278, r239, r300)
    batch_finish.held([     # every one run, then one refusal of those that failed (r440); the tests only once none
        lambda: batch_finish.cited(root, since, task, citable(root, batch, task), batch, said),      # did (r508-r510)
        lambda: batch_kept.refuse(root, since, branch, batch.name, said),     # r379, r524
        lambda: layout_held and batch_finish.laid(tree, since, branch, said),
        lambda: size_held and batch_finish.sized(tree, since, branch, said),
        lambda: batch_changelog.refuse_retired(tree, batch.name, task.task, branch, said),     # r437
        lambda: backlog_chore.in_scope(root, since, branch, item, said,      # b316, its changelog entry apart (b1185)
                                       own=[batch_changelog.entry(root, batch.name, task.task)]),
        lambda: batch_finish.built(tree, ids, said),
        lambda: backlog_chore.passes(item, tree, said, workspace=tree, root=root),
    ], beside=[
        lambda: layout_held and batch_lint.refuse(root, batch, tree, branch, said),     # r438
    ], then=[
        lambda: reached_pass(root, batch, task, tree, since, head, ids, said),
    ], along=[
        lambda: batch_violations.finish(tree, branch, said, batch_violations.others(root, batch, item)),  # r526, r519
        lambda: batch_audit.refuse(root, tree, ids, branch, said)])     # r443
    return head


def reached_pass(root, batch, task, tree, since, head, ids, said):
    """Refused when a test the task's change reaches fails in its workspace (b456), the run timed (b73); the change
    counted from the lines commit's parent, so that what the lines commit itself touches (a generated page, a feature)
    reaches its tests too (batches r507, i1733)."""
    skipped = batch_reach.unreached(git, tree, "%s^" % since, head, ids)
    with batch_timings.timed(root, batch.name, "done", task.task) as run:
        run["parallelism"] = batch_serial.done(root, tree, skipped, lambda args: run_tests(
            root, tree, False, tree, skipped, args=args), TESTS)        # no worker for a few tests (b1195)
        tests_pass(root, tree, said, strict=False, workspace=tree, unreached=skipped, of=(batch.name, "finish"),
                   key="%s-%s" % (batch.name, task.task), extra=batch_serial.env(run["parallelism"]))   # r19


def done(root, name, tid):
    """The task `done` (D16's `done`): the features its own generator rewrites kept (r530), checked and tested outside
    the lock, then, under it, committed if still running at the head tested; a refusal kept (batch_refusals, r291)."""
    key = "%s-%s" % (batch_plan.find(root, name).name, tid)
    with batch_refusals.finishing(root, key), batch_features.finishing(root, name, tid) as unwritten:
        return _done(root, name, tid, unwritten)


def _done(root, name, tid, unwritten, command="work batch done"):
    batch = building(root, name, command)
    head = checked(root, batch, batch_plan.task(batch, tid, command))
    batch_features.refuse(unwritten)        # its generator's failure, once no check refused
    with locked(root):
        batch = building(root, name, command)
        task = batch_plan.task(batch, tid, command)
        tree = tree_of(root, batch, task)
        if task.status not in ("running", "done") or git(root, "rev-parse", task.branch).stdout.strip() != head or (
                not is_tree(tree, task.branch) or uncommitted(tree)):
            raise Refused("work batch done: %s changed while its tests ran; run it again" % task_label(root, task))
        if task.status == "running":        # a done task checked again stays done, nothing to write (r335)
            task.status = "done"
            batch_plan.commit(root, batch, [], "work batch done: %s %s" % (batch.name, task_label(root, task)))
        return task


def refuse_loose(root, batch, tasks, command):
    """Refused while a worktree of `tasks` has uncommitted changes, naming the files and the worktree (S2)."""
    said = []
    for task in tasks:
        tree = tree_of(root, batch, task)
        loose = uncommitted(tree) if is_tree(tree) else []
        if loose:
            said.append("%s: %s has uncommitted changes in %s: %s; commit them on %s with `Item: %s`, or pass "
                        "--discard" % (command, task_label(root, task), tree, ", ".join(loose), task.branch, task.item))
    if said:
        raise Refused("\n".join(said))


def park(root, name, item_name, question, discard=False):
    """`in-batch` -> `needs-input` (D15): the question under `## Question`, a note naming the branch; its task back to
    `pending`, its worktree removed, its branch kept. Refused over uncommitted changes, unless `discard`."""
    question = backlog_moves.text_line(question, "question")
    with locked(root):
        batch = building(root, name, "work batch park")
        item = backlog_items.find(root, item_name)
        task = next((t for t in batch.tasks if t.item == item.name), None)
        if task is None:
            raise Refused("work batch park: %s is not in %s" % (backlog_items.label(item), batch.name))
        if item.status != "in-batch":
            raise Refused("work batch park: %s is %s; work batch park takes an item that is in-batch" % (
                backlog_items.label(item), item.status))
        if not discard:
            refuse_loose(root, batch, [task], "work batch park")
        backlog_lifecycle.suspend(item, question, "parked from %s; its work is on branch %s" % (batch.name,
                                                                                               task.branch))
        task.status = "pending"
        batch_git.remove_tree(root, tree_of(root, batch, task))      # its lines were only ever on its own branch (b874)
        batch_plan.commit(root, batch, [item], "work batch park: %s %s -> needs-input" % (
            batch.name, backlog_items.label(item)))
        return item
