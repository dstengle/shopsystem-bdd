---
id: defect/missingmass.io/shopsystem/shopsystem-bdd/batch-510/d1
kind: defect
batch: batch-510
item: i1773
date: 2026-12-20
---

# batch-510 d1

The requirement groups step is keyed 0.85.0, and a step is pending only while the repository's release is before its key; withheld on 0.85.1 and 0.85.2, it is never offered once a repository records 0.85.1 or later, so on 0.86.0 shop migrate status shows no pending step to a repository upgraded on 0.85.1/0.85.2 (this one, at 0.85.2). Reproduce: plugin 0.86.0, .shop/plugin-version 0.85.2, a capability in groups: shop migrate status lists no upgrade step.
