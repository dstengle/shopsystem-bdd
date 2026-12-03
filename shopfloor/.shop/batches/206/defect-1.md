---
id: defect/missingmass.io/shopsystem/shopsystem-bdd/batch-206/d1
kind: defect
batch: batch-206
item: b866
date: 2026-12-01
---

# batch-206 d1

work inspect crashes (UnicodeDecodeError, outcome broken) on a .shop/contexts.toml or a .shop/plugin-version that is not UTF-8 (the byte 0xff), as work context list, migrate status and migrate upgrade do. Its remedy for a plugin version file with no version does not work: the file written as said and migrate upgrade run, it is refused for the uncommitted .shop/plugin-version. Its remedy for a missing plugin version file, shop migrate upgrade, runs every step from 0.23.1: on the notes example, current but for that file, it rewrites spec/capabilities/notes.md and spec/index.md, and spec check then has 9 violations and 5 file problems.
