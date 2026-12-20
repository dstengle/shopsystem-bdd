---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-504/review-2
kind: review
batch: batch-504
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/549
head: 7071a81d29a34fcad68fe9b25db2805d2c7511f7
range: 91c1f14db5267c83a02502566b337e3257fa7a1e..7071a81d29a34fcad68fe9b25db2805d2c7511f7
result: clean
---

# batch-504 review 2

## Verdict

The fix closes the one earlier finding; no new finding. `tests/scripts/test_batch_violations.py` runs `batch_violations.others` and `finish` on a capability whose one line is in `g1`. It covers both holders: another item of the batch, and the task's own item. If `g.id` were dropped from `held`, the first test would fail. The code map has the new file's row, and the file is 42 lines long. The rebuild of the specification and the merge of i1761 after it leave no net change beyond the test and its row. The brief's runs hold no run of the test suite, so this verdict on the new tests comes from reading them.

## Findings

None.

## Earlier findings
- f1: fixed
