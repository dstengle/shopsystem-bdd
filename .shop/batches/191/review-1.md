---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-191/review-1
kind: review
batch: batch-191
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/212
head: 291fa88857a2f451f8a9dd58b10cd32f4b24211e
range: f434e8a63dac1422292428a3313785432148f847..291fa88857a2f451f8a9dd58b10cd32f4b24211e
result: clean
---

# batch-191 review 1

## Verdict

The batch builds all eight lines of b941 and b940, and no test was removed or weakened (`toolchain#r5`'s scenario goes with its retirement to `r22`). Every run exits 0 at the head and at the base. Nothing to fix before the merge. There are three observations and one drop. I read the code and tests only and ran nothing.

## Findings

### f1 Minor observation: the change is over the size limit
- item: b940
- where: -
The range changes 41 files, +981 -126, 1107 lines against a limit of 1000. b940 makes most of it: `scripts/batch_command.py` (127 lines), `tests/scripts/test_batch_command.py` (155 lines), `tests/scenarios/batches_handlers_venv.py` (about 90 added) and its four scenarios with their corpus blocks. b941 is the smaller part. Much of the rest is generated text (features, corpus, `spec/adapters/cli.toml`).

### f2 Minor observation: tools_env imports an execution module, a dependency the analysis model does not declare
- item: b941
- where: scripts/tools_env.py:8
Risk named: a new import between two modules of the domain model. I verified it in `.shop/modules.toml`, where `scripts/tools_*.py` is `[analysis]` and `scripts/batch_*.py` is `[execution]`. `spec/model/analysis.md` line 4 gives `imports: [specification, tracking, upgrades]`, with no execution. Before this change no `tools*` file imported a `batch_*` module, so `shop spec coupling` now reports a new `scripts/tools_env.py -> scripts/batch_git.py`. `scripts/model_decisions.py` (specification) reaches it too through `project_python`. No import-linter contract covers analysis, so no check fails, and b941's note itself names `batch_git.common_dir`. That is why this does not hold the merge.
`scripts/plumbing/shop_files.py:198` already reads the main worktree from `git worktree list --porcelain`. A shared helper in `plumbing/` for the main checkout would serve both places and remove the coupling.

### f3 Minor observation: how a review's check is read is in no line and no Implementation section
- item: b940
- where: scripts/batch_brief.py:109
`_run` now reads a check of `[review] checks` through `batch_command.read_check`: `python3` becomes the checkout's virtual environment's interpreter except before a plugin script, a leading `NAME=value` goes into the environment, and a missing program gives exit 127 in `## Runs`. r207 to r210 speak only of finishing a task and of the batch brief. I checked that `spec/capabilities/reviews.md` and `batches.md` have no Implementation section. Only b940's `## Notes`, which ask for exactly this, and `docs/reference/commands.md` give the behaviour. I leave it an observation because the shaped item asks for it and `test_a_check_runs_by_the_checkouts_virtual_environment` covers it. A line in `reviews`, in a later item, would make it stand on the specification.

### f4 Minor drop: an empty quoted PYTHONPATH in a chore's check leaves an empty path entry
- item: b940
- where: scripts/batch_command.py:125
Read in `shell`: the value is tested as the raw text of the word, so `PYTHONPATH="" python3 x` becomes `PYTHONPATH="":<scripts> ...`, whose empty entry is the current directory. `PYTHONPATH= python3 x` is read right and is tested. `read` (`[batch] tests`) filters the empty value, so the two differ. No chore is known to write it so.
