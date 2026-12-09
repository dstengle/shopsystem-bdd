---
id: defect/missingmass.io/shopsystem/shopsystem-bdd/batch-133/d1
kind: defect
batch: batch-133
item: b637
date: 2026-12-09
---

# batch-133 d1

adapter_uses.py's OP pattern allows no space in a uses: line's port side, while the checker keys port operations by the service name as the model declares it: a port service named 'graph runner' (spaced) can never be named in uses:, and the hyphenated 'graph-runner.run' parses but matches nothing, so spec check reports 'uses no operation'. Reproduce: an adapter spec realising a port whose service is 'graph runner', uses: graph-runner.run -> x.y. Fixed in batch-309 (i1317).
