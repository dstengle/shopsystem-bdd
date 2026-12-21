"""The merge of an item's branch into its batch's branch (capability batches; workflow simplification plan 4, D5,
D6; reviews r7, r8, b491, b874), in the batch's worktree, with `--no-ff` and a message citing the item, each task's
branch after the ones before it. git's rerere is on for the merge and its commit, so a resolution recorded before (a
driver settling a conflict by hand) is used again and one settled now is recorded.

The paths the specification service's apply writes (`owned_paths`: `spec/`, `features/`, the spec corpus and the
catalogues, and any other path the batch's rebuild changed) are the batch branch's own: `work batch review` rebuilt
them from the base with every in-batch item applied (batch_rebuild), so a merge keeps the batch branch's side of each
(`merge`'s `owned`) with what the task changed there after its last apply (`since`: a corrected corpus block, a
decision, a catalogue row, features of a generator it changed) merged onto it (`_kept`, review f1 of batch-178), at each
submit, its branch merged before too (b983), a change that does not merge refused naming the path; only the ids a task
built leave `unbuilt:` (`built`, reviews r15, b600). Any other conflict
aborts the merge and is refused, naming each file left unsettled, the item merged and every other item whose branch
conflicts with its branch in that file (`clashing`, of code paths only), but a task's change to its changelog entry
that the batch's branch gathered, which batch_changelog takes into the changelog (`regathered`, batches r385); each refusal names them as `file:<path>` and
`item:<name>` too (i1279). A merge git refuses with no path in conflict (an untracked file in the way) is no conflict:
it is `Unmerged`, a failure outside the domain, git's words kept. Every path is git's, relative to the top
level of the worktree, which holds the context folder at the place the base checkout does (`placed`, b1063)."""
import re
import subprocess
import tempfile
from pathlib import Path

import batch_changelog
import spec_unbuilt
from batch_commits import NOT_REWRITTEN
from batch_git import git
from plumbing import layout, plugin_home
from plumbing.shop_files import Refused

CONFLICT = object()


class Unmerged(Exception):
    """git's merge failed with no path left in conflict: a failure outside the domain, not a refusal (i1279)."""


RERERE = ("-c", "rerere.enabled=true", "-c", "rerere.autoUpdate=true")

UNBUILT = re.compile(r"(?m)^unbuilt:[ \t]*\[(.*)\][ \t]*$")


def top(tree):
    """The top level of the worktree whose context folder is `tree`."""
    return layout.top_level(tree)


def placed(tree, paths):
    """Each of `paths`, relative to the context folder `tree`, as git's: relative to the worktree's top level (b1063)."""
    prefix = git(tree, "rev-parse", "--show-prefix").stdout.strip()
    return tuple(prefix + p for p in paths)


def owned_paths(tree):
    """The paths the apply writes in the context folder `tree`, as git's: its layout's spec and features folders, and
    the plugin's spec corpus and grammar files where it keeps them (b1043, plugin_home.in_tree)."""
    lay = layout.of(tree)
    corpus, rules, constructs = (lay.relative(plugin_home.in_tree(lay.folder, path))
                                 for path in (plugin_home.SPEC_CORPUS, plugin_home.RULES, plugin_home.CONSTRUCTS))
    return placed(tree, (lay.relative(lay.spec) + "/", lay.relative(lay.features) + "/", corpus + "/", rules,
                         constructs))


def _ids(text):
    found = UNBUILT.search(text)
    return [one.strip() for one in found.group(1).split(",") if one.strip()] if found else None


def owner(tree, owned=()):
    """Whether a path is one the specification service's apply writes in `tree` (`owned_paths`, or one of `owned`),
    the owned paths read once for every path it is asked of (i1400: not one git call per path)."""
    paths, owned = owned_paths(tree), set(owned)
    folders = tuple(o for o in paths if o.endswith("/"))
    exact = owned | set(paths) | {o.rstrip("/") for o in folders}
    return lambda path: path in exact or path.startswith(folders)


def is_owned(tree, path, owned=()):
    """Whether the path is one the specification service's apply writes in `tree` (`owned_paths`, or one of
    `owned`)."""
    return owner(tree, owned)(path)


def clashes(tree, branch, other):
    """The paths in which `branch` and `other` conflict, other than those the apply writes (git merge-tree)."""
    done = subprocess.run(["git", "merge-tree", "--write-tree", "--no-messages", branch, other], cwd=tree,
                          capture_output=True, text=True)
    if done.returncode != 1:
        return []
    names, mine = [], owner(tree)
    for line in done.stdout.splitlines()[1:]:
        info, _, name = line.partition("\t")
        if name and len(info.split()) == 3 and not mine(name) and name not in names:
            names.append(name)
    return names


def clashing(tree, branch, other, path):
    """Whether `branch` and `other` conflict in `path`, a path the apply does not write (git merge-tree)."""
    return path in clashes(tree, branch, other)


def _merging(tree):
    return subprocess.run(["git", "rev-parse", "-q", "--verify", "MERGE_HEAD"], cwd=tree,
                          capture_output=True).returncode == 0


def _ours(tree, owned):
    """Each path the apply writes taken as the worktree's branch holds it, a file only the merged branch added there
    taken out."""
    there = top(tree)
    held = set(git(there, "ls-tree", "-r", "--name-only", "HEAD").stdout.splitlines())
    staged = set(git(there, "ls-files").stdout.splitlines()) | set(
        git(there, "diff", "--name-only", "--diff-filter=U").stdout.splitlines())
    owns = owner(tree, owned)
    mine = sorted(p for p in held if owns(p))
    for k in range(0, len(mine), 200):
        git(there, "checkout", "HEAD", "--", *mine[k:k + 200])
    added = sorted(p for p in staged - held if owns(p))
    if added:
        git(there, "rm", "-q", "-f", "--", *added)


def _show(tree, commit, path):
    done = subprocess.run(["git", "show", "%s:%s" % (commit, path)], cwd=tree, capture_output=True, text=True)
    return done.stdout if done.returncode == 0 else None


def _unbuilt_as(text, held):
    """`text` with its `unbuilt:` line as `held` has it, so a task's built ids are `built`'s and never conflict."""
    line = UNBUILT.search(held or "")
    return UNBUILT.sub(lambda _: line.group(0), text, count=1) if text and line and UNBUILT.search(text) else text


def _three_way(ours, base, theirs):
    """The text `git merge-file` makes of the three (a file absent, or taken out, is None), or `CONFLICT`."""
    if theirs == base or ours == theirs:
        return ours
    if ours == base:
        return theirs
    if None in (ours, base, theirs):
        return CONFLICT
    with tempfile.TemporaryDirectory() as there:
        names = []
        for name, text in (("ours", ours), ("base", base), ("theirs", theirs)):
            Path(there, name).write_text(text)
            names.append(str(Path(there, name)))
        done = subprocess.run(["git", "merge-file", "-p", *names], capture_output=True, text=True)
    return done.stdout if done.returncode == 0 else CONFLICT


def own_paths(tree, since, branch):
    """The paths the branch's own commits after `since` changed: of its first parents, not a merge, so what it took in
    merging another item's branch is that branch's, which the batch's rebuild holds (reviews r22, b72); nor the features
    a finish wrote again, which the submit writes with the merged generator (b893)."""
    out = git(tree, "log", "--first-parent", "--no-merges", "--no-renames", *NOT_REWRITTEN, "--format=", "--name-only",
              "%s..%s" % (since, branch)).stdout
    return list(dict.fromkeys(p for p in out.splitlines() if p.strip()))


def _kept(tree, branch, since, owned):
    """Each path the apply writes that `branch` changed after `since` (its last apply's commit) merged onto the
    worktree's side and staged; the paths that do not merge."""
    there = top(tree)
    paths = own_paths(tree, since, branch)
    left = []
    owns = owner(tree, owned)
    for path in [p for p in paths if owns(p)]:
        file = there / path
        ours = file.read_text() if file.is_file() else None
        made = _three_way(ours, _unbuilt_as(_show(tree, since, path), ours),
                          _unbuilt_as(_show(tree, branch, path), ours))
        if made is CONFLICT:
            left.append(path)
        elif made is None and ours is not None:
            git(there, "rm", "-q", "-f", "--", path)
        elif made != ours:
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_text(made)
            git(there, "add", "--", path)
    return left


def _named(lost, items):
    """The names of a merge's refusal: `file:<path>` of each path, then `item:<name>` of each item, once each."""
    return list(dict.fromkeys(["file:%s" % p for p in lost] + ["item:%s" % i for i in items]))


def merge(tree, branch, message, item=None, others=(), owned=(), since=None, name=None):
    """`branch` (of `item`, a label, whose name is `name`) merged into the worktree's branch, the paths the apply writes
    kept as the worktree's branch holds them with what `branch` changed there after `since` (its last apply's commit)
    merged onto them, a branch merged before giving those changes again (b983: the batch was rebuilt since), in a
    commit of `message` when it adds any; refused, when such a change does not merge, naming each path and the item,
    and when another conflict is left, naming each file, the item and each of `others` ((label, branch) or (label,
    branch, name) of the batch's other items) whose branch conflicts with `branch` there; `Unmerged` when git's merge
    fails with no path in conflict."""
    name = name or item or branch
    done = subprocess.run(["git", *RERERE, "merge", "-q", "--no-ff", "--no-commit", branch], cwd=tree,
                          capture_output=True, text=True)
    merging = _merging(tree)
    if not merging and done.returncode != 0:
        said = [line for line in (done.stdout + done.stderr).splitlines() if line.strip()]
        raise Unmerged("%s does not merge: %s" % (branch, said[0] if said else "exit %d" % done.returncode))
    owned = placed(tree, owned)
    if merging:
        _ours(tree, owned)
    lost = _kept(tree, branch, since, owned) if since else []
    if lost:
        undo = ["merge", "--abort"] if merging else ["reset", "-q", "--hard"]
        subprocess.run(["git", *undo], cwd=tree, capture_output=True)
        raise Refused("%s does not merge: %s" % (branch, "; ".join(
            "%s, as %s changed it after its lines, conflicts with the batch's rebuilt specification" % (
                path, item or branch) for path in lost)), names=_named(lost, [name]))
    if not merging:         # merged before: only what it changed on the rebuilt paths is left to keep
        if git(tree, "diff", "--cached", "--name-only").stdout.strip():
            git(tree, "commit", "-q", "-m", message)
        return
    left = batch_changelog.regathered(tree, git(tree, "diff", "--name-only", "--diff-filter=U").stdout.splitlines())
    if not left:
        git(tree, *RERERE, "commit", "-q", "-m", message)
        return
    subprocess.run(["git", "merge", "--abort"], cwd=tree, capture_output=True)
    clash = {path: [(o[0], (o[2:] or o[:1])[0]) for o in others if clashing(tree, branch, o[1], path)]
             for path in left}
    raise Refused("%s does not merge: %s" % (branch, "; ".join(
        "%s conflicts between %s and %s" % (path, item or branch, ", ".join(
            label for label, _ in clash[path]) or "the batch's branch") for path in left)),
        names=_named(left, [name] + [n for path in left for _, n in clash[path]]))


def built(tree, branch, ids):
    """Each of `ids` (`<capability>#r<n>`, the merged item's) that `branch` holds as a line and lists no more as
    unbuilt taken out of the worktree's `unbuilt:`, in the merge commit just made; the paths changed."""
    second = subprocess.run(["git", "rev-parse", "-q", "--verify", "HEAD^2"], cwd=tree, capture_output=True, text=True)
    if second.stdout.strip() != git(tree, "rev-parse", branch).stdout.strip():
        return []           # no merge commit of the branch made: it was merged before
    changed = built_on(tree, branch, ids)
    if changed:
        git(tree, "commit", "-q", "--amend", "--no-edit")
    return changed


def built_on(tree, branch, ids):
    """Each of `ids` that `branch` holds as a line and lists no more as unbuilt taken out of the worktree's
    `unbuilt:`, staged; the paths changed."""
    caps = {}
    for ident in ids:
        cap, _, rid = ident.partition("#")
        caps.setdefault(cap, []).append(rid)
    changed = []
    for cap, rids in caps.items():
        rel = layout.located(tree).relative(layout.located(tree).capability(cap))
        path = Path(tree) / rel
        done = subprocess.run(["git", "show", "%s:./%s" % (branch, rel)], cwd=tree, capture_output=True, text=True)
        if not path.is_file() or done.returncode != 0:
            continue
        text, theirs = path.read_text(), done.stdout
        gone = [r for r in rids if r in (_ids(text) or []) and r not in (_ids(theirs) or []) and "[%s]" % r in theirs]
        if gone:
            path.write_text(spec_unbuilt.without_unbuilt(text, gone))
            changed.append(rel)
    if changed:
        git(tree, "add", "--", *changed)
    return changed
