"""A parked item's kept changes taken off its batch's branch at submit (reviews r44-r47, i1838): an earlier submit merged
its branch there, and the item was parked after. `take_off`, run by `work batch review` once the specification is
rebuilt and before the in-batch items' branches are merged, reverts each such merge against its first parent, the last
merged first, in a commit citing the item, and takes the item's changelog entry out of the changelog (batch_changelog's
`taken_out`); the item's own branch is never touched, so it is there for the item's return. The paths the
specification service's apply writes and the changelog are kept as the batch's branch holds them: the rebuild applied no
parked item.

A revert that conflicts is another item's kept change that needs the parked one's: refused with the `conflicting kept
change` reason, naming each in-batch item whose kept changes touch a file in conflict, the parked item and the files. A
change an in-batch item made too, the same as the parked one's, goes with the revert, since git merged the two as one:
it is given back from that item's branch (`_give_back`, r46)."""
import re
import subprocess

import backlog_items
import batch_changelog
import batch_merge
import batch_rebuild
from batch_git import git
from batch_tasks import lines_commit
from plumbing.shop_files import Refused

CONFLICTING = "conflicting kept change"      # submit's reason, batch_review's
REVERTS = re.compile(r"(?m)^This reverts commit ([0-9a-f]{40})\.$")


def merges(tree, batch):
    """[(the merge commit, the item it cites)] of each merge of an item's branch into the batch's branch since its fork
    that no later commit there reverts, the last first."""
    out = git(tree, "log", "--first-parent", "--format=%H%x00%P%x00%(trailers:key=Item,valueonly,separator=%x2c)%x00"
              "%B%x1e", "%s..HEAD" % batch.forked_from).stdout
    found, undone = [], set()
    for entry in filter(str.strip, out.split("\x1e")):
        sha, parents, cited, text = entry.strip("\n").split("\x00")
        if sha in undone:
            continue
        undone.update(REVERTS.findall(text))
        if len(parents.split()) > 1 and cited.strip() and "," not in cited:
            found.append((sha, cited.strip()))
    return found


def _changed(there, sha):
    """The paths the merge `sha` changed on the batch's branch."""
    return set(git(there, "diff", "--name-only", "--no-renames", "%s^1" % sha, sha).stdout.splitlines())


def _refuse(root, tree, batch, name, left, mine, held, command):
    """The refusal of a revert that left the paths `left` in conflict, naming each item of `mine` that touches one."""
    there, needing = batch_merge.top(tree), []
    for task, item in mine:
        touched = set(batch_merge.own_paths(tree, lines_commit(root, batch, task), task.branch)).union(
            *[_changed(there, sha) for sha, cited in held if cited == item.name])
        if touched & set(left) and item.name not in [i.name for i in needing]:
            needing.append(item)
    said = ", ".join(backlog_items.label(i) for i in needing) or "the batch's branch"
    raise Refused("%s: %s: %s: the kept change of %s needs that of %s, which is parked: %s does not come off %s" % (
        command, batch.name, CONFLICTING, said, backlog_items.label(backlog_items.find(root, name)), ", ".join(left),
        batch.branch), reason=CONFLICTING,
        names=["item:%s" % i.name for i in needing] + ["item:%s" % name] + ["file:%s" % p for p in left])


def _revert(tree, batch, sha, label, name, kept):
    """The merge `sha` of the parked item `name` reverted against its first parent and committed, the paths the apply
    writes and `kept` left as they are; the paths left in conflict, nothing then committed."""
    there = batch_merge.top(tree)
    done = subprocess.run(["git", "-c", "rerere.enabled=false", "revert", "--no-commit", "-m", "1", sha], cwd=there,
                          capture_output=True, text=True)
    if done.returncode != 0 and not _unsettled(there):
        raise batch_merge.Unmerged("the merge %s of %s does not revert: %s" % (sha[:10], label, done.stderr.strip()))
    batch_rebuild.taken(tree, "HEAD", kept)
    left = _unsettled(there)
    if not left:
        git(there, "commit", "-q", "--allow-empty", "-m", "%s: %s is parked: its merge taken off\n\n"
            "This reverts commit %s.\n\nItem: %s" % (batch.name, label, sha, name))
    return left


def _unsettled(there):
    return git(there, "diff", "--name-only", "--diff-filter=U").stdout.splitlines()


def _with(there, base, commit, branch):
    """(the tree git makes merging `branch` into `commit` over `base`, the paths in conflict in it)."""
    done = subprocess.run(["git", "merge-tree", "--write-tree", "--no-messages", "--name-only", "--merge-base", base,
                           commit, branch], cwd=there, capture_output=True, text=True)
    lines = done.stdout.splitlines()
    return (lines[0], set(lines[1:])) if done.returncode in (0, 1) and lines else (None, set())


def _differ(there, one, other, paths):
    return set(git(there, "diff", "--name-only", "--no-renames", one, other).stdout.splitlines()) & paths


def _give_back(tree, batch, mine, before, paths):
    """Of `paths`, those the reverts changed: each change of an in-batch item's branch the batch's branch held at
    `before` and holds no more written again as that branch had it when last merged, in a commit citing the item (r46).
    A commit made on that branch since is left for the merge that follows."""
    there = batch_merge.top(tree)
    for task, item in mine:
        merged = git(there, "merge-base", before, task.branch).stdout.strip()
        was, clashed = _with(there, batch.forked_from, before, merged)
        now, clashes = _with(there, batch.forked_from, "HEAD", merged)
        if was is None or now is None:
            continue
        held = paths - clashed - clashes - _differ(there, before, was, paths)
        lost = sorted(_differ(there, "HEAD", now, held))
        if not lost:
            continue
        there_now = set(git(there, "ls-tree", "-r", "--name-only", now).stdout.splitlines())
        for path in lost:
            git(there, *(["checkout", now, "--", path] if path in there_now else ["rm", "-q", "-f", "--", path]))
        git(there, "commit", "-q", "-m", "%s: %s: its change a parked item made too, kept\n\nItem: %s" % (
            batch.name, backlog_items.label(item), item.name))


def take_off(root, tree, batch, mine, owned, command):
    """The kept changes and the changelog entry of each item of the batch that is not one of `mine` (the in-batch
    items' (task, item)) taken off the batch's branch in its worktree `tree`, `owned` the paths the rebuild's apply
    changed; refused, naming the items, when an in-batch item's kept change needs them."""
    stay = {item.name for _, item in mine}
    parked = [t for t in batch.tasks if t.item not in stay]
    held, before = merges(tree, batch), git(tree, "rev-parse", "HEAD").stdout.strip()
    kept = [*owned, batch_changelog.changelog(tree).relative_to(tree).as_posix()]
    names, paths = {t.item for t in parked}, set()
    for sha, name in held:
        if name in names:
            left = _revert(tree, batch, sha, backlog_items.label(backlog_items.find(root, name)), name, kept)
            if left:
                _refuse(root, tree, batch, name, left, mine, held, command)
            paths |= _changed(batch_merge.top(tree), sha)
    owns = batch_merge.owner(tree, batch_merge.placed(tree, kept))
    paths = {p for p in paths if not owns(p)}
    if paths:
        _give_back(tree, batch, mine, before, paths)
    for task in parked:
        batch_changelog.taken_out(tree, batch, task)
