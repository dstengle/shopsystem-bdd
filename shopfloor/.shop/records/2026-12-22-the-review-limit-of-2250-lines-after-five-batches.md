---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-22-the-review-limit-of-2250-lines-after-five-batches
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-22
---

# The review limit of 2250 lines after five batches

The check that decision 0235 asks for (i1862): the first five batches of shopfloor merged after batch-544, against the 17 merged from batch-526 to batch-543.

| | 526 to 543 | 545 to 549 |
|---|---|---|
| batches, items | 17, 39 | 5, 7 |
| items a batch | 2.3 | 1.4 |
| changed lines a batch, `.shop` left out | 1,325 | 1,194 |
| batches over 1,500 changed lines | 7 of 17 | 2 of 5 |
| cost an item | $3.76 | $3.83 |
| findings to fix | 6 | 7, five of them in batch-547 |
| reviews a batch | 1.4 | 1.8 |
| faults found after the merge | not counted | none so far |

**What it says.** No fault has been found after a merge, so by the decision's own rule the limit stays at 2,250.

**What it does not say.** The trial hardly tried the limit. Only batches 546 and 549 passed 1,500 lines, with one finding to fix each. The five findings of batch-547 were in one item of 1,024 lines, a set of routing rules, and have nothing to do with size. The items themselves were larger, so batches held fewer of them, and all five merged within a few hours, so a fault had little time to show.

**Next.** Keep 2,250 and look again when faults have been reported on any of these batches, or at the next operational review.
