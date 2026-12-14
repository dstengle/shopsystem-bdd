---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-410/review-1
kind: review
batch: batch-410
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/430
head: 51020d005d9dfe19e7831e5284e800cbd4293cbe
range: ce6b8a9fd63e4c84be72ed8c2cfdb35f8fb4d317..51020d005d9dfe19e7831e5284e800cbd4293cbe
result: clean
---

# batch-410 review 1

## Verdict

The batch builds i1604. A relation marked `derived` is read after any cardinality, gives none of the five bases, keeps its mark in the contract form, and passes the check as checking#r215 says. No test is removed or weakened. The change is within the size limit, and every run in the brief passed. Those runs include no pytest run, so I judged the new tests by reading them, not by a result.

## Findings

None.
