---
id: defect/missingmass.io/shopsystem/shopsystem-bdd/batch-310/d1
kind: defect
batch: batch-310
item: i1319
date: 2026-12-09
---

# batch-310 d1

shop spec --root adapters/langgraph check fails on main after batch-310: features/claude-cli.feature (i1319's contract scenarios) names no group in its scenarios (4 v_s1) and is named for no capability (1 file problem). i1319's chore check ran only the provider test and the context's check, not the adapter spec's. Reproduce: python3 plugin/scripts/shop spec --root adapters/langgraph check. Fixed in i1320's batch.
