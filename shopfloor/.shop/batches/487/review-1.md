---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-487/review-1
kind: review
batch: batch-487
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/532
head: dc783b880ce1b73679187d5740623b044cef7a11
range: 276881ec4df1cfefdc023c6d9e74099a58e78a4a..dc783b880ce1b73679187d5740623b044cef7a11
result: fix-now
---

# batch-487 review 1

## Verdict

The batch builds the lines of i1733 and i1734 and the chores of i1732 and i1738, and every run passes. One finding to fix: the new merge step tells the session to fix what the browser look finds by a route the commands refuse. Two observations on text left behind.

## Findings

### f1 Important fix now: step 7 tells the session to fix a look's findings "as a review finding", which an awaiting-merge batch does not allow
- item: i1738
- where: shopfloor/plugin/skills/building-a-batch/SKILL.md:44
The new text, on `-> awaiting-merge`, says the session looks at each changed page "and fixes what the look finds as a review finding; then it merges". At that point the review is concluded with nothing open, so there is no finding to cite. The risk I checked was whether the fix route exists from this status. It does not: `work batch review` hands an `awaiting-merge` batch to batch_base_merge.py, which refuses it unless its branch merged its base (lines 46-53), and the next bullet of the same step says so too. The fix loop of the `-> building` bullet needs an open finding and its `Finding: f<m>` trailer, and nothing here gives the look's finding either.

It matters because a session following the step is either refused, or pushes a fix by hand and merges code that was neither tested nor reviewed. The sentence also goes against the practice it points to: reviewing-an-interface step 1 fixes before the merge only what breaks a requirement line, and sends the rest to the backlog with `shop work idea`.

Fix: drop "fixes what the look finds as a review finding". Say that what the look finds is sorted as reviewing-an-interface step 1 says: what no line says goes to the backlog with `shop work idea` and does not hold the merge, and what breaks a requirement line holds the merge. For that second case, name a route the commands accept from `awaiting-merge`, or say plainly that the session does not merge and reports the defect.

### f2 Minor observation: the reference and the code map still say every check runs before a refusal
- item: i1734
- where: -
`work batch done` no longer runs the tests once a cheap check refused, but these places, which the change does not touch, still describe the old behaviour:
- `plugin/docs/reference/commands.md:862`: "every check is run before it refuses, and the refusal names each that failed with its output".
- `docs/reference/code-map.md`, the rows of `scripts/batch_tasks.py` (line 379), `scripts/batch_finish.py` (line 380) and `tests/scripts/test_batch_finish.py` (line 936): each says every check is run before the one refusal, and the first two cite r444, which this batch retires.
- `plugin/scripts/batch_tasks.py:13-14`, the module's docstring: "runs every check of the change" and "(r440, r444)".

A user reading the reference would take a refusal that names no broken test to mean the tests passed. Fix: say that the tests run only once the cheap checks pass, and cite r508-r510 in place of r444.

### f3 Minor observation: the concluded review still says the pull request is ready for the person's merge
- item: i1738
- where: -
`plugin/scripts/batch_reviewed.py:139` prints "is ready for the person's merge" on `-> awaiting-merge`, the moment at which the changed step 7 says the session merges it itself (decision 0225). The same output is shown in `plugin/docs/reference/commands.md:946`, `plugin/docs/internals-tour.md:411` and `plugin/docs/tutorial.md:759` and `:1355`, and `internals-tour.md:525` says "you merged one pull request". None of these files is in the chore, so the chore is met as written, but the command's own output now tells the session to wait, the wait the item set out to remove. Fix in an item of its own: print "ready to merge" and bring the documents in line.
