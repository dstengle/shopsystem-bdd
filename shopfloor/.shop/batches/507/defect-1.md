---
id: defect/missingmass.io/shopsystem/shopsystem-bdd/batch-507/d1
kind: defect
batch: batch-507
item: i1542
date: 2026-12-20
---

# batch-507 d1

The 0.85.0 upgrade step 'requirement groups' drops every scenario's @g<n> tag, but a context's scenario handlers find their world by that tag (here 241 handler files with 841 group ids, as aggregates_handlers.group(step) picks the scenario's tag in WORLDS): after the upgrade 944 scenarios fail with 'no test world reads ...' (run on a clean worktree of main at v0.85.0: 952 failed against 8 on main). Reproduce: shop migrate upgrade, shop features generate, pytest.
