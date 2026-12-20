---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-503/review-2
kind: review
batch: batch-503
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/548
head: 7ea17e88456bbcaa79ee466e616f7c3d19a45293
range: 59dbeb54bee71d1b3bd9e34f834b1da3c246697c..7ea17e88456bbcaa79ee466e616f7c3d19a45293
result: clean
---

# batch-503 review 2

## Verdict

The fix settles f1. The shared helper `named` is gone, and `refused` and the slots test compare every name after the slot again. The three cases of a response verb beside a setting are now in tests of their own, which assert the exact names. No new finding.

## Findings

None.

## Earlier findings
- f1: fixed
