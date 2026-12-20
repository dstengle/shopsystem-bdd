---
id: defect/missingmass.io/shopsystem/shopsystem-bdd/batch-508/d1
kind: defect
batch: batch-508
item: i1770
date: 2026-12-20
---

# batch-508 d1

The withholding of the 0.85.0 requirement groups step applies only to a repository of release 0.84.0 or later (upgrades r78, r79; migrate_withheld.WITHHELD's third bound), so a repository recorded before 0.84.0 (this one, at 0.57.0) is still offered and runs the step on 0.85.1. Reproduce: on 0.85.1, shop migrate status in a repository whose .shop/plugin-version is 0.57.0.
