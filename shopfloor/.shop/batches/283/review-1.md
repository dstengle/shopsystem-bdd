---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-283/review-1
kind: review
batch: batch-283
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/305
head: 2048624985d036d44afd4f579228a71ae55ec3b5
range: bb83f5d4972ee2b5227d0300ef6e61f184a68705..2048624985d036d44afd4f579228a71ae55ec3b5
result: clean
---

# batch-283 review 1

## Verdict

The batch builds all four lines of i1239 (batches#r253 to r256). `poll` returns `fix task` with the later task, the files, the earlier task's branch (`merge branch`) and, once there is no clash, the first commit that cites no item (`kept change`). It returns that step before `submit batch`, and `ROLE_OF` puts it on the implementer's model, so opus when the settings name none. `workflows/batch.js` sends it to a `shopfloor:batch-implementer`. The scenarios were generated, the code-map rows are present, and every check passed at `Head:` and at the base. Nothing has to be fixed before the merge; two observations follow.

## Findings

### f1 Minor observation: the `report` of a conflict's `fix task` still says to run `work batch review`
- item: i1239
- where: shopfloor/plugin/scripts/batch_next.py:161
The item says the task's implementer never runs `work batch review` and that advance then submits once. `batch_driver.py`'s LOOP entry, `building-a-batch` step 2 and the `settle` prompt in `batch.js` all say the same. But the step's own `report` disagrees in two places:
- For a clash it still ends `then shop work batch review <batch>` (line 161).
- For a fix task of failed tests (`batch_broken`, line 174) it says the same.

Only the new uncited case says `then shop work batch advance`. `batch.js` does not pass `report` to the agent, so the workflow path is fine. A driver following the skill's fallback path (a `general-purpose` driver, or a fresh session) reads the step's `report` and would submit from inside the fix, which is the cost the item exists to remove. Fix: end the clash report and the broken fix task's report with `then shop work batch advance <batch>`, as the uncited one does. `tests/scripts/test_batch_next.py:37,58` then need their expected strings changed in the same commit.

### f2 Minor observation: the judge prompt still names a conflict merge it no longer gets
- item: -
- where: shopfloor/plugin/workflows/batch.js:522
Every `fix task` that has a `task` now goes to `settle`. So `judge()` never sees a conflict, yet its prompt still says "a merge in a task's worktree for a conflict". This is harmless dead guidance. Remove it when `batch.js` is next touched.
