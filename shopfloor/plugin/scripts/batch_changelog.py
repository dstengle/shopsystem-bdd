"""The changelog entries of a batch's tasks (batches r552, r296, b1185): a task whose change a user would notice commits
its line as a file of its own, `batch-<n>-t<k>.md` in the changelog entries' folder beside the changelog
(`plugin/changelog.d/` in shopfloor's tree, plugin_home's), never the changelog itself, so no two task branches
conflict on the changelog's `## Unreleased` heading. `work batch review` writes every entry of the batch's tasks, in
task order, at the end of that heading (made when the changelog has none, the changelog made when there is none) and
removes the entries, in one commit on the batch's branch citing the batch's items (`gather`); `work batch done` lets a
chore's commit touch its task's own entry beside the chore's files (`entry`), and refuses a task whose entry names a
retired name (plugin_retired), naming the name and the entry with its reason (`refuse_retired`, r437). A task's
change to its entry after its batch's workspace gathered it (a kept workspace, merging the task's branch again) is a
merge's modify/delete conflict there: the merge takes it into the changelog in place of the text gathered, and keeps no
entry (`regathered`, batches r553). The entry of an item parked after a submit gathered it is taken out of the
changelog again at the next submit (`taken_out`, reviews r45)."""
import re
import subprocess
from pathlib import Path

import plugin_retired
from batch_git import git
from plumbing import layout, plugin_home
from plumbing.shop_files import Refused

HEADING = "## Unreleased"
RETIRED = "changelog entry mentioning a retired name"      # finish's (r437)


def changelog(tree):
    """The changelog of the context folder `tree`."""
    return plugin_home.in_tree(tree, plugin_home.CHANGELOG)


def folder(tree):
    """The folder of the changelog entries of the context folder `tree`."""
    return plugin_home.in_tree(tree, plugin_home.CHANGELOG_ENTRIES)


def entry(tree, batch, task):
    """The changelog entry of the task `task` (`t<k>`) of the batch `batch` (`batch-<n>`), as text from `tree`."""
    return (folder(tree) / ("%s-%s.md" % (batch, task))).relative_to(tree).as_posix()


def refuse_retired(tree, batch, task, branch, said_as):
    """Refused when the changelog entry of the task `task` of the batch `batch`, in its worktree `tree` on `branch`,
    names a retired name, naming each, the entry and the `changelog entry mentioning a retired name` reason."""
    rel = entry(tree, batch, task)
    path = Path(tree) / rel
    found = plugin_retired.named(path.read_text(encoding="utf-8")) if path.is_file() else []
    if found:
        raise Refused("%s: %s: the changelog entry %s on %s names a retired name, which the plugin has deleted: "
                      "%s" % (said_as, RETIRED, rel, branch, "; ".join("%s:%d: %s" % (rel, n, w) for n, w in found)),
                      reason=RETIRED, names=["retired name:%s" % found[0][1], "changelog entry:%s" % rel])


def written(text, lines):
    """The changelog text `text` with `lines` added at the end of its `## Unreleased` heading, which is made, above
    the first release's heading (or at the end), when it has none."""
    body = "\n".join(lines).strip("\n") + "\n"
    found = re.search(r"(?m)^%s[ \t]*\n" % re.escape(HEADING), text)
    if found is None:
        first = re.search(r"(?m)^## ", text)
        at = first.start() if first else len(text)
        head, tail = text[:at].rstrip("\n"), text[at:]
        return "%s\n\n%s\n\n%s%s" % (head, HEADING, body, "\n" + tail if tail else "")
    following = re.search(r"(?m)^## ", text[found.end():])
    end = found.end() + following.start() if following else len(text)
    section, rest = text[found.end():end].strip("\n"), text[end:]
    return "%s\n%s%s%s" % (text[:found.end()], section + "\n" if section else "", body, "\n" + rest if rest else "")


def gather(tree, batch, tasks, items):
    """The changelog entries of the batch's `tasks` (each with `.task`) in `tree` written into its changelog and
    removed, committed citing `items` (their names); whether there was any."""
    found = [Path(tree) / entry(tree, batch, t.task) for t in tasks]
    found = [p for p in found if p.is_file()]
    if not found:
        return False
    path = changelog(tree)
    text = path.read_text() if path.is_file() else "# Changelog\n"
    path.write_text(written(text, [p.read_text().strip("\n") for p in found]))
    git(tree, "rm", "-q", "--", *[p.relative_to(tree).as_posix() for p in found])
    git(tree, "add", "--", path.relative_to(tree).as_posix())
    git(tree, "commit", "-q", "-m", "%s: the changelog entries of its tasks written into the changelog\n\n%s" % (
        batch, "\n".join("Item: %s" % i for i in dict.fromkeys(items))))
    return True


def taken_out(tree, batch, task):
    """The changelog entry of the parked item's `task` of `batch` taken out of the changelog's `## Unreleased` in `tree`,
    as the last of its texts on the task's branch that is there, committed citing the item; whether it was there."""
    path, rel = changelog(tree), entry(tree, batch.name, task.task)
    text = path.read_text() if path.is_file() else ""
    at = text.find(HEADING)
    if at < 0:
        return False
    texts = git(tree, "log", "--full-history", "--format=%H", "%s..%s" % (batch.forked_from, task.branch), "--", rel)
    for sha in texts.stdout.split():
        done = subprocess.run(["git", "show", "%s:./%s" % (sha, rel)], cwd=tree, capture_output=True, text=True)
        said = done.stdout.strip("\n") if done.returncode == 0 else ""
        found = re.compile(r"(?m)^%s(?:\n|\Z)" % re.escape(said)).search(text, at) if said else None
        if found:
            path.write_text(text[:found.start()] + text[found.end():])
            git(tree, "commit", "-q", "-m", "%s: the changelog entry of %s, parked, taken out of the changelog\n\n"
                "Item: %s" % (batch.name, task.item, task.item), "--", path.relative_to(tree).as_posix())
            return True
    return False


def _staged(there, stage, path):
    done = subprocess.run(["git", "show", ":%d:%s" % (stage, path)], cwd=there, capture_output=True, text=True)
    return done.stdout if done.returncode == 0 else None


def regathered(tree, paths):
    """Of `paths` (git's, relative to the top level of the worktree of the context folder `tree`, left in conflict by
    a merge), each changelog entry the worktree's branch removed and the merged branch changed settled: its text the
    branch changed written into the changelog in place of the text gathered (at the end of `## Unreleased` when that
    text is not there), the entry removed, both staged (batches r553). The paths left in conflict."""
    there = layout.top_level(tree)
    entries, left = Path(folder(tree)).resolve(), []
    for path in paths:
        base, ours, theirs = (_staged(there, k, path) for k in (1, 2, 3))
        if (there / path).resolve().parent != entries or ours is not None or theirs is None:
            left.append(path)
            continue
        log = changelog(tree)
        text = log.read_text() if log.is_file() else "# Changelog\n"
        old, new = (base or "").strip("\n"), theirs.strip("\n")
        log.write_text(text.replace(old, new, 1) if old and old in text else written(text, [new]))
        git(there, "rm", "-q", "-f", "--", path)
        git(tree, "add", "--", log.relative_to(tree).as_posix())
    return left
