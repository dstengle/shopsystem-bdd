---
id: defect/missingmass.io/shopsystem/shopsystem-bdd/batch-98/d1
kind: defect
batch: batch-98
item: b632
date: 2026-11-30
---

# batch-98 d1

An upgrade rewrites lines that run no command of the plugin: in a console block a line a command printed (`work ready: b2 ... is not passing:`, the backlog table's `| work show prints ...`), and, in a code span or a block, a name followed by no subcommand of shop (`work run` -> `shop work run`). Reproduce: migrate_upgrade_commands.markdown on docs/concepts.md and docs/internals-tour.md.
