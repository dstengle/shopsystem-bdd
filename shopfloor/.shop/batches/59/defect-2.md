---
id: defect/missingmass.io/shopsystem/shopsystem-bdd/batch-59/d2
kind: defect
batch: batch-59
item: b449
date: 2026-11-30
---

# batch-59 d2

The tests run by the virtual environment only when the command begins with python3 or python: in a worktree with no .venv, [batch] tests beginning '.venv/bin/python' or 'VAR=x python3' ends in an uncaught FileNotFoundError (batch_tasks.run_tests), a venv/ folder is not used, and the acceptance-test command of the batch brief (batch_driver._tasks) is bare python3.
