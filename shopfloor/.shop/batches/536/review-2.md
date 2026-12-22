---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-536/review-2
kind: review
batch: batch-536
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/586
head: 46b95096babbff72484b1a728893ec800389a544
range: 846047a6087c00825a086f5f5e490a3bb2c653e7..46b95096babbff72484b1a728893ec800389a544
result: clean
---

# batch-536 review 2

## Verdict

The fix settles f1. `_give_back` now compares against the merge base of `before` and the item's branch, so a later commit on that branch no longer hides a change made alike. The merge that follows brings the later commit. The new test covers both the shared file and the alike new file, before and after that merge. The fix's own change shows nothing wrong, and every check in the brief passed.

## Findings

None.

## Earlier findings
- f1: fixed
