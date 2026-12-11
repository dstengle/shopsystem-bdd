"""The changelog entries of a batch's tasks (batches r295, r296, b1185): a task whose change a user would notice commits
its line as a file of its own, `batch-<n>-t<k>.md` in the changelog entries' folder beside the changelog
(`plugin/changelog.d/` in shopfloor's tree, plugin_home's), never the changelog itself, so no two task branches
conflict on the changelog's `## Unreleased` heading. `work batch review` writes every entry of the batch's tasks, in
task order, at the end of that heading (made when the changelog has none, the changelog made when there is none) and
removes the entries, in one commit on the batch's branch citing the batch's items (`gather`); `work batch done` lets a
chore's commit touch its task's own entry beside the chore's files (`entry`), and refuses a task whose entry names a
retired command (plugin_retired), naming the command and the entry with its reason (`refuse_retired`, r387)."""
import re
from pathlib import Path

import plugin_retired
from batch_git import git
from plumbing import plugin_home
from plumbing.shop_files import Refused

HEADING = "## Unreleased"
RETIRED = "changelog entry mentioning a retired command"      # finish's (r387)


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
    names a retired command, naming each, the entry and the `changelog entry mentioning a retired command` reason."""
    rel = entry(tree, batch, task)
    path = Path(tree) / rel
    found = plugin_retired.named(path.read_text(encoding="utf-8")) if path.is_file() else []
    if found:
        raise Refused("%s: %s: the changelog entry %s on %s names a retired command, which the plugin has deleted: "
                      "%s" % (said_as, RETIRED, rel, branch, "; ".join("%s:%d: %s" % (rel, n, w) for n, w in found)),
                      reason=RETIRED, names=["retired command:%s" % found[0][1], "changelog entry:%s" % rel])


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
