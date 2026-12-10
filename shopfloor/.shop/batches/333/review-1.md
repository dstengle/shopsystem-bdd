---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-333/review-1
kind: review
batch: batch-333
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/354
head: f94231d4f000f1c26f30088d97d24ab8d8db9145
range: dc2d7ab533e9de1a0d486b171fceb1cc5a6a6394..f94231d4f000f1c26f30088d97d24ab8d8db9145
result: clean
---

# batch-333 review 1

## Verdict

The batch builds all three items. i1390 makes the compiled route data say which option spells each thing, so a `review finding` is passed as `--finding`. i1391 passes an agent's trailing JSON to the route as its reply. i1377 makes `work batch done` refuse only the task's own uncited commits, plus any commit that cites a parked item. The UNFOUND and UNASKED xfail marks are gone, no test is weakened, and every run passes as it did at the base. Nothing needs fixing before the merge; there are two observations.

## Findings

### f1 Important observation: `work batch review` still refuses the merged uncited commit that `done` now accepts
- item: i1377
- where: plugin/scripts/batch_review.py:96
The item's note says a conflict repair "otherwise stalls at done". After this batch, `done` accepts another task's merged commit that cites no item (r346, through `unmergeable`). But the submit check in `batch_review.py` still calls `uncited(root, since, task.branch, citable(...))` without `own=True`. That reads every commit in `since..branch`, merged ones included, so `work batch review` refuses the same commit with `UNCITED`. The repair now stalls at submit instead of at done. The risk I checked: whether review's check got the same first-parent change. It did not; the call at line 96 is unchanged apart from its import moving to `batch_commits`. No line of this batch covers submit, so this is not a fix-now finding. A follow-up item should decide whether review, like done and `batch_queries.uncited`, refuses only a task's own first-parent commits.

### f2 Minor observation: `done` now accepts a merged commit citing an item outside its citable set
- item: i1377
- where: plugin/scripts/batch_commits.py:33
`unmergeable` refuses a merged-in commit only when it cites a parked item. Before this change, `uncited` without `own` also refused a merged commit that cited a later task's in-batch item or an item outside the batch, because neither is in `citable`. Now `done` accepts both. r346 names only a kept change that "cites no item in the batch", so this is a widening no line asks for. It matters little because such a commit also had to be merged in. Reproduction: merge a branch whose commit says `Item: <a later task's item>` into an earlier task's branch, then run `shop work batch done`. It now sets the task `done`.

### f3 Minor observation: no changelog entry for i1390
- item: i1390
- where: plugin/CHANGELOG.md:103
i1391 and i1377 each have an Unreleased entry. i1390 changes what users see: the compiled program now routes a correction's node run, and its `route` data gains a `spells` key. It has no entry. It is a chore, so an entry may be optional, but a reader of the release would not learn that two fix-now review rounds now run on the compiled graph.
