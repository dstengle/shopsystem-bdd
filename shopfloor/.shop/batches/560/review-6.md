---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-560/review-6
kind: review
batch: batch-560
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/614
head: a82392f5b72dd534d2c875000ac0ec3e24c9395e
range: 6c46e43400d90b12c508d6960ee3a26ceab9acfe..a82392f5b72dd534d2c875000ac0ec3e24c9395e
result: fix-now
---

# batch-560 review 6

## Verdict

The fix makes the grant work: investigate is now granted `Edit(<scratch>/**)`, its agent still has the Write tool, and the test checks both. But f6 also asked for a second change that the fix leaves out. The investigate instructions should tell the agent to file at most three ideas, the ones most worth doing, and name the rest in the record. They don't, so f6 stays open.

## Findings

None.

## Earlier findings
- f6: not fixed: the grant is fixed (`Edit(<scratch>/**)` in `conversation_grants.py`, `Write` still in shop-agent's `tools:` list, and the test checks both). The finding's fix also said the investigate instructions should allow at most three ideas, the most worth doing, and name the rest in the record, because the trial filed six. The instructions at `plugin/scripts/conversation_grants.py:61-63` still say "keep each intention it leads to as an idea", which sets no limit, so an investigation can still file every idea it has.
