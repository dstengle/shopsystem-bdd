---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-378/review-1
kind: review
batch: batch-378
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/399
head: 1b5ca04971376b67f35f8a00766f3829103b816b
range: c7117760ee5747def5be9cfd8aa0035c312ef493..1b5ca04971376b67f35f8a00766f3829103b816b
result: clean
---

# batch-378 review 1

## Verdict

The batch builds all eight lines of i1464. I found no wrong answer against a line, no test removed or weakened beyond those of the retired lines, and nothing to fix before the merge. There are three observations.

## Findings

### f1 Minor observation: a fix after a refused submit is linted by nobody before the review when the batch workflow drives
- item: i1464
- where: shopfloor/plugin/workflows/batch.js:176
The risk I checked was a path where a prompt lost its lint and no finish follows it. `settle` (the `fix task` step) no longer asks for the lint. Its prompt says "advance submits the batch once you are done", and `batch_advance.action` runs `_done` only for `finish task`, so the fixed task goes straight to `work batch review`.

The comment above `LINT` says "Said to a correction alone: no finish follows it". That is also true of `settle` in this driver. In the graph the same repair is followed by `batches.finish` (r261), so the two drivers now differ.

The item's notes ask for the settle prompt to lose the lint, and no requirement line covers this path. The review's own `shop tools check` still catches a finding, one review round later. A later item could either run `done` after a `fix task` in the workflow, or say the lint in `settle` as in `fix`.

### f2 Minor observation: a finding whose line moves starts the count of refused finishes again
- item: i1464
- where: shopfloor/plugin/scripts/batch_lint.py:108
`batch_refusals.reason` keeps the first line of each refusal as its reason. The lint's first line holds `<path>:<line>: <finding>`. When a repair does not remove the finding but moves it to another line, the kept reason differs and `batch_refusals.count` starts again at one. The item is then repaired again instead of parked at the third refusal (r290).

With several checks in one refusal the parts are joined into one reason. One failure that changes therefore also resets the count of another that stays the same.

I read this in `batch_refusals.count` and `batch_refusals.reason`. The layout path refusal already had the same weakness at the base, so it is not new in kind. A fix would leave the line number out of the kept reason, as `batch_lint.LINE` already does when it compares with the base, or count each part by its own reason.

### f3 Minor observation: the change is over the review limit
- item: i1464
- where: -
The range changes 39 files, +1230 -353, against a limit of 1000 changed lines. i1464 is the batch's only item and makes all of it. Much of it is generated or restated text: `features/batches.feature`, the grammar corpus, the capability file and `spec/adapters/cli.toml`. The item was already split once, with its other lines moved to i1516.
