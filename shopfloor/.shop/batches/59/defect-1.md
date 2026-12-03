---
id: defect/missingmass.io/shopsystem/shopsystem-bdd/batch-59/d1
kind: defect
batch: batch-59
item: b457
date: 2026-11-30
---

# batch-59 d1

The review's tools check exits 1 in a batch's worktree: with ruff, vulture and import-linter only in the main checkout's .venv and $VIRTUAL_ENV unset, 'shop tools check --base main' run by a bare python3 exits 0 in the checkout and 1 in its git worktree, printing 'missing: ...' for every tool, since tools_env.project_python looks only under the current folder and batch_brief._run picks no interpreter. Reproduced on 0.46.0.
