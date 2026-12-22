---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-560/review-7
kind: review
batch: batch-560
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/614
head: 94596a3c2357872215788b48e044f9990aa94016
range: a82392f5b72dd534d2c875000ac0ec3e24c9395e..94596a3c2357872215788b48e044f9990aa94016
result: clean
---

# batch-560 review 7

## Verdict

The fix for f6 is in place and correct. Investigate's grant is `Edit(<scratch>/**)` and its agent still declares Write. The docstring of `conversation_grants.py` explains why the grant is Edit, and the test holds that form. Commit 5b5a79786c adds the instruction to file at most three ideas, the most worth doing, and to name the rest in the record, and the test checks that instruction. The specification rebuild in 690ff48026 and the commit after it leave no net change outside these two files. Every run passes at the head as it did at the base.

## Findings

None.

## Earlier findings
- f6: fixed
