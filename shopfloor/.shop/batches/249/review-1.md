---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-249/review-1
kind: review
batch: batch-249
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/271
head: 0c896a8205f95f7032ffdf03f2cf997a3c464ac0
range: 96da797610d82a6ac0b82d8be09706be2e42ea32..0c896a8205f95f7032ffdf03f2cf997a3c464ac0
result: clean
---

# batch-249 review 1

## Verdict

The batch builds both items. b1161: `_applied` now picks again after any item given back at opening, which meets batches#r233 and r234. b1160: the chore delivers the shaping workflow, the `item-shaper` agent type, the skill and brief changes, the docs and the code-map row, and touches only its listed files. No finding needs fixing.

## Findings

### f1 Minor observation: batch_applied.applied still computes and returns `laid`, which no caller uses now
- item: b1161
- where: plugin/scripts/batch_start.py:82
`_applied` was the only reader of the fourth value `batch_applied.applied` returns. It now discards it (`more, broken, left, _ = ...`). `batch_applied.py:118`, `:145` and `:149` still build `laid` and return it. vulture misses this because the value is a tuple element. The risk I checked was whether the new condition `broken or left` still covers the lay case of r232. It does: the code reopens every item in `broken + left`, and an item given back on the lay is one of them, so r232's re-pick is kept. Fix when convenient: drop `laid` from `applied`'s return and from its one caller.
