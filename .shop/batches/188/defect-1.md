---
id: defect/missingmass.io/shopsystem/shopsystem-bdd/batch-188/d1
kind: defect
batch: batch-188
item: b920
date: 2026-11-30
---

# batch-188 d1

The 0.46.0 step takes the empty `## Behaviour` section out of a capability whose ids are all retired (migrate_upgrade_modules._no_empty), and spec check then says "no '## Behaviour' section". Reproduce: migrate upgrade from 0.45.0 to 0.46.0 on a repository whose spec/capabilities/reading.md has only retired ids and an empty Behaviour; spec check has one file problem more than before.
