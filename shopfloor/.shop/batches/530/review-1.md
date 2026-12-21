---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-530/review-1
kind: review
batch: batch-530
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/575
head: 98dc54b3e7a73183f5f792abb5e9428e79bb2c1b
range: 1f098b1bd431cf4a93ae344d50a546cbb153a355..98dc54b3e7a73183f5f792abb5e9428e79bb2c1b
result: clean
---

# batch-530 review 1

## Verdict

The batch builds both items: every line of b1099 and the notes of i1822 are met, no test is removed or weakened, and the size and the runs are within bounds. There is nothing to fix before the merge; two observations are recorded.

## Findings

### f1 Minor observation: batch start does not carry a dependent's `Relied on by:` id when it renumbers the item depended on
- item: b1099
- where: shopfloor/plugin/scripts/readiness_prerequisites.py:33
From reading the code, not from a run. `_carried` moves an item's `Relied on by:` ids to the ids its undelivered dependencies are laid under, so `shop work ready` now passes a port line that supports a core line of an undelivered item (items#r186). The pick has no such step: `_tried` in plugin/scripts/batch_pick.py renumbers each item by `backlog_lines.renumber` alone, which carries only the item's own pairs.

Reproduction by reading: b1 holds the core line `notebook#r20`, and b2 depends on b1 with a port line `Relied on by: notebook#r20`. Another batch then delivers a different `notebook#r20`. The next pick moves b1's line to a new id, and b2 still names `notebook#r20`, now the other batch's line. The bar alone passes b2 because `laid` carries the id there, so the applied port line may name the wrong core line with no refusal.

No line of the batch covers batch start, so this does not hold the merge. A fix would carry the pairs of the items picked before into the dependents' `Relied on by:` ids in the pick too.

### f2 Minor observation: work line still refuses a port line that relies on a line of an undelivered item
- item: b1099
- where: -
From reading the code, not from a run. `check` in plugin/scripts/backlog_relied.py, which this change does not touch, accepts a `--relied-on-by` id only when it is a live requirement of the capability in `spec/` or one of the item's own lines. An id held by an undelivered item that this item depends on is refused with "no requirement has the requirement id".

So the state items#r186 names passes `shop work ready`, but `shop work line --relied-on-by` cannot write it. The scenario writes the item file directly, so it does not show this. The line speaks only of readying, which is built. A later item could let the check also accept the lines of the undelivered items depended on.
