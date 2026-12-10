---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-329/review-3
kind: review
batch: batch-329
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/350
head: 99203e9a5abc05e7c3338dded087131cea17fb3d
range: 73f619f031fc4467798c81f8496dbf47b1f487b6..99203e9a5abc05e7c3338dded087131cea17fb3d
result: clean
---

# batch-329 review 3

## Verdict

The fix for f4 is right. It renames the unused `key` parameter to `_key` in the four stubs of `batch_refusals.kept`, and each stub still takes two arguments. `tools check` now passes at `Head:`, and so does every other run. Every call to `batch_refusals.kept` passes its arguments by position, so the rename breaks no caller. The size is well under the limit (1 file, +4 -4). No new findings.

## Findings

None.

## Earlier findings
- f4: fixed
