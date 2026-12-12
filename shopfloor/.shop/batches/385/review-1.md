---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-385/review-1
kind: review
batch: batch-385
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/406
head: bcc0a9f396ece095df8f68148a6e5f26a336d32b
range: 8dfe7a3de213865e683a67b8b6c6fcb8d309fbb3..bcc0a9f396ece095df8f68148a6e5f26a336d32b
result: clean
---

# batch-385 review 1

## Verdict

The batch builds pages r10, r11 and r12, with tests for each on real commits; no finding to fix before the merge, three minor observations on what git is asked. No test is removed or weakened, every run passes, the new Python files have their code-map rows and the size is under the limit.

## Findings

### f1 Minor observation: a file changed only in a merge commit that cites an item is not linked on the item's page
- item: i1538
- where: shopfloor/plugin/scripts/spec_code_files.py:95
The risk: r12 covers any kept change that touches a Python file and cites an item, and `work` writes merge commits that cite one (`batch_review.py:115` gives each task's merge an `Item:` trailer, and `batch_next.py` asks for a settled conflict in "a commit citing Item"). `_log` runs `git log --name-status` with no `-m`, `-c` or `--cc`, and git then lists no files for a merge. `citing` uses `git blame`, which does credit lines written in a merge's resolution to that merge. So a file that an item changed only in a merge's resolution links the item beside the passage, while the item's page does not link the file. I read this in the code and did not run it. It is rare, since a conflicting file has normally been changed by a commit of the item's own branch too. Fix: list the files of merges with `--cc`, which names only those that differ from every parent, and add a test with a settled conflict.

### f2 Minor observation: a Python file deleted and later restored loses the items of its earlier commits
- item: i1538
- where: shopfloor/plugin/scripts/spec_code_files.py:106
`_log` reads from the newest commit to the oldest and records `None` for a path at its deletion. Every older commit of that path then resolves to `None` through `moved.get(path, path)`, even when a newer commit added the file again at the same path and it is there now. Reproduction, from reading the code: a commit citing i1 changes `a.py`, a second deletes it, a third citing no item restores it; the page of i1 then has no link for `a.py`, though the commit citing i1 touched that path. No line says whether a restored file is the same Python file, so this is an edge and not a wrong answer. Fix, if it is to be the same file: when the path was deleted and is tracked now, keep the path in place of `None`.

### f3 Minor observation: a commit that only re-indents or moves lines is not the one a passage is linked to
- item: i1538
- where: shopfloor/plugin/scripts/spec_code_files.py:67
The vocabulary entry of `write` says the kept change is "the last that changed a line of the passage", but `git blame -w -M` passes over a commit that changed only the whitespace of a line or moved it within the file. In Python a re-indentation can change what the code does: lines put under a new `if` by a commit of i2 stay marked with the item before it, and only the `if` line links i2. The item's notes choose `-w -M` on purpose, so the code does what was shaped; the entry does not say so, and neither does the paragraph of `commands.md`, which says "the last commit of those lines". Fix: say in both that a change of whitespace alone, or a move within the file, is not counted.
