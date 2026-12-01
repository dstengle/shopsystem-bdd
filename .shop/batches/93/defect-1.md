---
id: defect/missingmass.io/shopsystem/shopsystem-bdd/batch-93/d1
kind: defect
batch: batch-93
item: b540
date: 2026-12-01
---

# batch-93 d1

spec check run in an adapter spec's own folder, with no --root, reads the name of an unresolved root: a valid adapter spec is refused ('kept at adapters//') and its parent is not found. Reproduce: cd adapters/<name> && shop spec check, against shop spec --root adapters/<name> check, which passes.
