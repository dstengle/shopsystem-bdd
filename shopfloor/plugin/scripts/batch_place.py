"""The places a batch's proposed change holds (review-guarantees r20, i1494): the file and line a review finding says it
is at (`- where: <path>:<line>`), held when the line is in a hunk of the change to that file, the hunk's context lines
among them. The change is the whole one, the batch's base to its head, on a re-review too.

A removed line has only its number before the change, so a line is in a hunk by its number on either side. A path is
told from the repository's top, from the context folder in it, or whole in the batch's worktree or the checkout. A
range is held when a line of it is, and a path with no line when the change touches the file."""
import os
import re
from functools import cached_property

import batch_git
from plumbing import layout

PLACE = re.compile(r"([^\s,;:`()]+):(\d+)(?:\s*[-–]\s*(\d+))?")
HUNK = re.compile(r"^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@")
NAMED = re.compile(r"^(?:--- a/|\+\+\+ b/|rename from |rename to )(.+?)\t?$")
DIFF = ("-c", "core.quotePath=false", "diff", "--no-color", "--no-ext-diff", "--no-textconv", "-U3", "--src-prefix=a/",
        "--dst-prefix=b/")


def hunks(diff):
    """{path: [(first line, last line)]} of a git diff's text: each hunk's lines before and after the change, under
    both names of a file renamed. A hunk's own lines start with a space, `+`, `-` or `\\`, so `diff --git` and `@@`
    at a line's start are git's."""
    found, paths, heading = {}, [], False
    for line in diff.split("\n"):
        if line.startswith("diff --git "):
            paths, heading = [], True
            continue
        hunk = HUNK.match(line)
        if hunk:
            heading = False
            before, many, after, more = (int(x) if x else 1 for x in hunk.groups())
            for path in paths:
                found[path] += [(at, at + count - 1) for at, count in ((before, many), (after, more)) if count]
        named = NAMED.match(line) if heading else None
        if named:
            found.setdefault(named.group(1), [])
            paths += [] if named.group(1) in paths else [named.group(1)]
    return found


class Change:
    """The proposed change of the batch `batch` whose branch is at `head`, its diff read when a place is first asked."""

    def __init__(self, root, batch, head):
        self.root, self.batch, self.head = root, batch, head

    @cached_property
    def hunks(self):
        return hunks(batch_git.git(self.root, *DIFF, "%s..%s" % (self.batch.forked_from, self.head)).stdout)

    @cached_property
    def folders(self):
        """The folders a path may be told from: the worktree's and the checkout's top, and the context in it."""
        top = os.path.realpath(layout.top_level(self.root) or self.root)
        tree = os.path.realpath(batch_git.trees_path(self.root) / self.batch.name)
        return tree, top, os.path.relpath(os.path.realpath(self.root), top)

    def told(self, path):
        """The paths from the repository's top that `path` may name, told from each of the folders, in order."""
        tree, top, context = self.folders
        return [os.path.relpath(path, folder) for folder in (tree, top)] if os.path.isabs(path) else [
            os.path.normpath(path), os.path.normpath(os.path.join(context, path))]

    def lines(self, path):
        """The hunks of the file `path` names, None when the change does not touch it."""
        return next((self.hunks[p] for p in self.told(path) if p in self.hunks), None)

    def unheld(self, where):
        """Each place of a finding's `- where:` value `where` that the change does not hold, as the value says it."""
        out = []
        for m in PLACE.finditer(where):
            held, first = self.lines(m.group(1)), int(m.group(2))
            last = int(m.group(3) or first)
            if not any(first <= end and last >= start for start, end in held or []):
                out.append(m.group(0))
        if PLACE.search(where):
            return out
        return [] if self.lines(where.strip(" `")) is not None else [where]
