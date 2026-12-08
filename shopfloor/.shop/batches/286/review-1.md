---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-286/review-1
kind: review
batch: batch-286
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/308
head: 2c63ebe84633853ad9f78b44f6743f489845f48d
range: 7526a664ded2ed1a1d5664b6c22a3537e64b576e..2c63ebe84633853ad9f78b44f6743f489845f48d
result: clean
---

# batch-286 review 1

## Verdict

The batch builds i1246's seven lines (batches r266-r272). The new port operation `implementers.correct` is in the agents model, the vocabulary and cli.toml's unexposed operations. `work batch advance` now parks a finding's item on a corrector's question and abandons a building batch whose every item is `needs-input`, and `workflows/batch.js` passes a corrector's question on to the advance. Each line has a scenario with a handler, and every run passes at Head with no regression from the base. The new handler file has 269 lines and its own code-map row. No test was removed or weakened.

Two risks checked and cleared:
- A parked item's open finding being picked again as `fix finding`, which would loop the workflow: `batch_findings.open_findings` keeps only findings whose item is still `in-batch`, so it cannot happen.
- `work batch abandon` refusing over a loose worktree: the advance catches the `Refused` and returns `abandon batch` with the refusal, which batch.js passes to `judge`.

There is no finding to fix now.

## Findings

### f1 Minor observation: the advance's module docstring still lists `abandon batch` as a judgement step
- item: -
- where: plugin/scripts/batch_advance.py:12
Line 12 still says the advance returns `abandon batch` as a step that needs a judgement (`fix task`, `look at failure`, `park item`, `abandon batch`). Lines 20-21 of the same docstring, the new `ACTIONS` entry at line 121 and the batch_driver LOOP row now say the advance abandons the batch itself and returns `abandon batch` only with a refusal. A reader of the top paragraph gets the old behaviour. Fix: take `abandon batch` out of the judgement list at line 12, or note there that it comes back only refused.

### f2 Minor drop: `--question`'s metavar still says TASK
- item: -
- where: plugin/scripts/batch_cli.py:300
`--question` now takes a task or an item, and the help text says so, but the metavar is still `("TASK", "QUESTION")`. So `shop work batch advance --help` shows `TASK` where an item id is also accepted.
