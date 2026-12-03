---
id: defect/missingmass.io/shopsystem/shopsystem-bdd/batch-198/d1
kind: defect
batch: batch-198
item: b963
date: 2026-12-01
---

# batch-198 d1

Upgraded from 0.45.0 or 0.46.1 with an adapter spec that has an old modules folder, the 0.47.0 step 'the modules folder' names files under adapters/<name>/adr/ and provider/, which docs/upgrading.md says are never named, adapters/<name>/spec/index.md, which the 0.48.0 step rewrites, and adapters/<name>/README.md, which the 0.48.0 step names again.
