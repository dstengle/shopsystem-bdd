"""`work batch start` (capability batches r1-r3; workflow simplification plan 4, D4-D9, D18; b874): the pick, a new
branch `batch-<n>` (`<context name>/batch-<n>` in a shop of several contexts: batch_branches, b1027) made at the
base's HEAD with no commit of its own, each picked item applied to the specification of
its task's workspace, and the batch file with the moved items committed on the base.

Each picked item gets its task's worktree `batch-<n>-t<k>` on its branch at opening, where the specification service
applies it alone (an item it depends on picked before it applied there first), the specification is validated with it
and one commit on the task's branch keeps it (batch_applied; batches r194-r197, r202). An item whose validation fails
(a requirement of it violates a rule of severity error on its workspace, which the readiness bar's copy of `spec/`
alone could not find, b478) goes back to `shaped` naming each rule, as does one a requirement of which, retiring none,
has a scenario that already passes before it is built (batch_laid, b488), and so does each picked item that depends
on it, directly or not (batches r203, b889); no other item is applied again. Then the base
gets one commit: `plan.md` with a `pending` task for each kept item, the kept items `in-batch`, and the items given
back `shaped`. The base checkout's own `spec/` and `features/` are never written, and its branch never switched; a
failure once the branch is made removes the worktrees and branches made before it is raised again. What it prints says
how the batch is to be driven, by the graph runner (batch_instruction; r467, r468). Each kept task's worktree gets a
detached warming of its laid state (batch_warm, i1732), never waited on. Before the pick, the states it checks
whose result is not kept yet are checked side by side (batch_ahead, i1797, i1814)."""
import time
from pathlib import Path

import backlog_items
import backlog_lifecycle
import backlog_report_news
import batch_ahead
import batch_applied
import batch_branches
import batch_driver
import batch_instruction
import batch_pick
import batch_publishing
import batch_timings
import batch_warm
import decision_successor
import spec_grouped
from batch_git import current_branch, git, locked, remove_tree, trees_dir
from batch_plan import Batch, Task, commit, next_name, refuse_beside
from plumbing import layout, phases, shop_files
from plumbing.shop_files import Refused


def labels(items):
    return ", ".join(backlog_items.label(i) for i in items)


def _returns(root, returned):
    rels = [backlog_items.rel_of(root, i.name) for i, _ in returned]

    def write():
        for item, _ in returned:
            (Path(root) / backlog_items.rel_of(root, item.name)).write_text(backlog_items.render(item), encoding="utf-8")
    shop_files.committed(root, rels, "work batch start: no batch; %s -> shaped" % labels(i for i, _ in returned),
                        write)


def _build(root, base, pick):
    """(the batch or None, the Pick): the batch's branch made at the base's HEAD, each picked item applied to its
    task's workspace (batch_applied), the items given back reopened; the batch and its plan committed on the base once
    an item is kept. A failure removes every worktree and branch made before it is raised again."""
    batch_driver.push_prefix(root)      # a malformed `[batch] push` refused before anything is written
    batch_driver.batch_rules(root)      # and a malformed `[batch] rules`
    name = next_name(root)
    branch = batch_branches.branch(root, name)      # named by the context in a shop of several (r485, r487)
    forked = git(root, "rev-parse", "HEAD").stdout.strip()
    made = []
    try:
        git(root, "branch", branch, forked)
        kept, pick = _applied(root, name, forked, pick, made)
        if not kept:
            _removed(root, name, branch, made)
            return None, pick
        with phases.phase(phases.COMMIT):
            kept = batch_applied.numbered(root, name, kept)
            batch = _committed(root, base, (name, branch), forked, kept, pick.returned)
    except BaseException:
        with phases.phase(phases.COMMIT):
            _removed(root, name, branch, made)
        raise
    said = decision_successor.said([s for d in kept for s in d.superseded])
    batch_driver.write(root, batch, pick.picked, [u for d in kept for u in d.unwritten], said)
    for done in kept:       # each laid state warmed while its implementer works, never waited on (i1732)
        batch_warm.start(done.tree, task=True)
    return batch, pick._replace(superseded=tuple(said), unrun=tuple(n for d in kept for n in d.unrun))


def _applied(root, name, forked, pick, made):
    """([Applied] of the items kept, the Pick with them as `picked`): the picked items applied (batch_applied), each
    given back reopened (an item depending on one reopened with it, r203); while an item was given back (a scenario of
    it passes on the lay, a failed validation, or one it depends on given back), the items the review limit left out
    tried again after the kept (batch_pick's `again`: b883, batches r447-r449), those it picks applied in worktrees
    past the ones made."""
    kept, todo, tried = [], pick.picked, 0
    while todo:
        more, broken, left, _ = batch_applied.applied(root, name, forked, todo, made, tried)
        tried += len(todo)
        for item, reasons in broken + left:         # an item depending on one reopened is reopened with it (r203)
            backlog_lifecycle.reopen(item, "returned by work batch start: %s" % "; ".join(reasons))
        kept += more
        pick = pick._replace(returned=pick.returned + broken + left)
        over = [i for i, _ in pick.left_out if i.name in pick.over]
        if not (broken or left) or not over:     # any item given back frees its share (r447-r449)
            break
        again = batch_pick.again(root, [d.item for d in kept], over)     # its returned reopened by the pick
        pick = pick._replace(returned=pick.returned + again.returned, over=again.over,
                             left_out=[p for p in pick.left_out if p[0].name not in pick.over] + again.left_out,
                             renumbered=dict(pick.renumbered, **again.renumbered))
        todo = again.picked
    return kept, pick._replace(picked=[d.item for d in kept])


def _removed(root, name, branch, made):
    for tree, made_branch in made:
        batch_applied.drop(root, tree, made_branch)
    for tree in trees_dir(root).glob("%s-t*" % name) if trees_dir(root).is_dir() else ():
        remove_tree(root, tree)
    if git(root, "branch", "--list", branch).stdout.strip():
        git(root, "branch", "-D", branch)


def _committed(root, base, named, forked, kept, returned):
    """The batch's plan, a `pending` task of each kept item on its branch, with the moved items, on the base; `named`
    is (the batch's name, its branch)."""
    name, branch = named
    context = shop_files.context_path(root)
    batch = Batch(name=name, ident="batch/%s/%s" % (context, name), status="building", base=base,
                  forked_from=forked, branch=branch, pull_request=None,
                  tasks=[Task("t%d" % k, d.item.name, "pending", d.branch) for k, d in enumerate(kept, 1)])
    picked = [d.item for d in kept]
    for item in picked:
        backlog_lifecycle.allocate(item)
    commit(root, batch, picked + [i for i, _ in returned], "work batch start: %s %s" % (name, labels(picked)))
    for item in picked:     # each report an allocated item refers to told (items r91, b1095)
        backlog_report_news.tell(root, item, "ready", "work batch start")
    return batch


def start(root):
    """(the batch or None, the Pick) of `work batch start`, under the lock; the time it took to open a batch kept as
    its opening time (b73), and the time of each of its phases (b876: plumbing.phases' stopwatch)."""
    began = time.monotonic()
    phases.started()
    try:
        return _start(root, began)
    finally:
        phases.stopped()


def _start(root, began):
    with locked(root):
        base = current_branch(root)
        if base is None:
            raise Refused("work batch start: the checkout is on a detached HEAD; run it on the branch the batch is to be "
                          "built from")
        lay = layout.located(root)
        loose = git(root, "status", "--porcelain", "--untracked-files=all", "--", lay.relative(lay.spec),
                    lay.relative(lay.features)).stdout
        if loose.strip():
            raise Refused("work batch start: spec/ or features/ has uncommitted changes, and the lines are laid on the "
                          "commit: %s; commit them or put them away first" % ", ".join(
                              line[3:] for line in loose.splitlines()))
        refuse_beside(root, "work batch start")     # one awaiting its merge holds no other back (r513)
        if not any(i.status == "ready" for i in backlog_items.items(root)):
            raise Refused("work batch start: no item is ready; shape one by telling the session what you want built "
                          "before opening a batch")
        spec_grouped.refuse(root, "work batch start")
        batch_publishing.check(root, base)      # a shared store and the issue host's access, before anything (b394)
        with phases.phase(phases.AHEAD):
            batch_ahead.prepared(root)
        with phases.phase(phases.PICK):
            pick = batch_pick.pick(root)
        batch = None
        if pick.picked:
            batch, pick = _build(root, base, pick)
        if batch is not None:
            batch_timings.kept_phases(root, batch.name, phases.stopped())
            batch_timings.kept(root, batch.name, "opening", time.monotonic() - began)
            return batch, pick
        if pick.returned:
            _returns(root, pick.returned)
        return None, pick


def said(root, batch, pick):
    """What `work batch start` prints."""
    out = []
    if batch is not None:
        out.append("%s building: %s" % (batch.name, ", ".join(
            "%s %s" % (t.task, backlog_items.label(i)) for t, i in zip(batch.tasks, pick.picked))))
        out.append("batch brief: %s" % batch_driver.path(root, batch.name))
        out += batch_instruction.opened(root, batch.name)
        out += list(pick.superseded)
        out += list(pick.unrun)          # a kept item whose laid scenarios' run stopped before any (batches r231)
    else:
        out.append("no batch started")
    out += ["%s -> shaped: %s" % (backlog_items.label(i), "; ".join(r)) for i, r in pick.returned]     # every rule (r181)
    out += ["%s left out: %s" % (backlog_items.label(i), r[0]) for i, r in pick.left_out]
    for item in pick.picked:
        pairs = pick.renumbered.get(item.name)
        out += ["%s renumbered: %s" % (backlog_items.label(item), ", ".join("%s -> %s" % p for p in pairs))] if pairs \
            else []
    return "\n".join(out)
