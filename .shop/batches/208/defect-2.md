---
id: defect/missingmass.io/shopsystem/shopsystem-bdd/batch-208/d2
kind: defect
batch: batch-208
item: b927
date: 2026-12-01
---

# batch-208 d2

A batch opened at 0.45.0 or 0.46.1 and left open across migrate upgrade to 0.48.0 cannot be finished: work batch done works, then work batch review is refused 'spec/model/ is the modules folder of a release before 0.47.0: run shop migrate upgrade', since the batch's branch is forked from the tree before the upgrade; the upgrade is done on the base and refused on a task branch, and merging the base into the batch's branch does not help. Only work batch abandon gets out. To reproduce: a notes example founded at 0.46.1, two ready chores, work batch start, migrate upgrade with 0.48, both tasks built and done, work batch review. Upgraded to 0.47.0 the same batch finishes.
