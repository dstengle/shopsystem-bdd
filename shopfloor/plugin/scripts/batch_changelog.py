"""The changelog entries of a batch's tasks (batches r295, r296, b1185): a task whose change a user would notice commits
its line as a file of its own, `batch-<n>-t<k>.md` in the changelog entries' folder beside the changelog
(`plugin/changelog.d/` in shopfloor's tree, plugin_home's), never the changelog itself, so no two task branches
conflict on the changelog's `## Unreleased` heading. `work batch review` writes every entry of the batch's tasks, in
task order, at the end of that heading (made when the changelog has none, the changelog made when there is none) and
removes the entries, in one commit on the batch's branch citing the batch's items (`gather`); `work batch done` lets a
chore's commit touch its task's own entry beside the chore's files (`entry`)."""
import re
from pathlib import Path

from batch_git import git
from plumbing import plugin_home

HEADING = "## Unreleased"


def changelog(tree):
    """The changelog of the context folder `tree`."""
    return plugin_home.in_tree(tree, plugin_home.CHANGELOG)


def folder(tree):
    """The folder of the changelog entries of the context folder `tree`."""
    return plugin_home.in_tree(tree, plugin_home.CHANGELOG_ENTRIES)


def entry(tree, batch, task):
    """The changelog entry of the task `task` (`t<k>`) of the batch `batch` (`batch-<n>`), as text from `tree`."""
    return (folder(tree) / ("%s-%s.md" % (batch, task))).relative_to(tree).as_posix()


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
