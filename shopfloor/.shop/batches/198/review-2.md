---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-198/review-2
kind: review
batch: batch-198
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/219
head: dd867c108ec054203adeb1532d733a926a56381b
range: 39470326527b070f50fa990bc56453fdb555e917..dd867c108ec054203adeb1532d733a926a56381b
result: clean
---

# batch-198 review 2

## Verdict

The fix is right: `capsys` is gone from the test's parameters, nothing in its body used it, its assertions are unchanged, and `tools check` passes at Head with vulture clean. No new finding.

## Findings

None.

## Earlier findings
- f1: fixed
