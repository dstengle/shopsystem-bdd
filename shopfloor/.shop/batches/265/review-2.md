---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-265/review-2
kind: review
batch: batch-265
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/287
head: d6b7fc443884a6d37cc2eff931ab74c8408fe165
range: fd948ae056f970cf7fc7aa2020b88798bc52c9c8..d6b7fc443884a6d37cc2eff931ab74c8408fe165
result: clean
---

# batch-265 review 2

## Verdict

The fix addresses f1. `tests_pass` now runs `batch_rerun.alone` only on the result of a whole run. When a resubmit's kept ids fail again in the focused run, the review is refused as it was before. There are no new findings.

## Findings

None.

## Earlier findings
- f1: fixed
