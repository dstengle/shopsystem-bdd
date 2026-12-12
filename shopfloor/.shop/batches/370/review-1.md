---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-370/review-1
kind: review
batch: batch-370
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/391
head: 0a8df96c2e623325dea803591dc35608e93db616
range: 8bd41492ce8c4e4b6f68a9c9f82f3a3596925d8f..0a8df96c2e623325dea803591dc35608e93db616
result: clean
---

# batch-370 review 1

## Verdict

The batch builds both items: evaluations r7 and r8, and batches r413 to r417, each do what their line says. There is nothing to fix before the merge, and three observations to record.

## Findings

### f1 Minor observation: new text calls the compiled graph and its run a program
- item: i1472
- where: shopfloor/plugin/docs/reference/commands.md:758
Decision 0192 (tier judgement) retires "program" for a compiled graph or its run in documents, code-map rows and test names, and says a review raises each new use as a finding. The item's own notes say that no code name, document or message it writes uses the word. This change adds these uses:

- `commands.md`, under `shop work batch run`: "The batch is held while the program runs, and let go when it ends."
- The docstring of `plugin/scripts/batch_program.py`: "from before the compile until the program ends, whatever its outcome: first this process's, then the program's own".
- The new row for `tests/scripts/test_batch_driving.py` in `docs/reference/code-map.md`: "the program driver's run ending its driving run however it ends".
- The names `test_the_program_drivers_run_...` in `tests/scripts/test_batch_driving.py`.

The option `--program-driver` and the file `batch_program.py` were there before, so they are not this batch's. No behaviour is wrong. Fix: say "the graph" or "the graph runner's run" in the new text, here or with the rename i1348 does.

### f2 Minor observation: a run by the same session takes the batch from a workflow that still runs
- item: i1472
- where: shopfloor/plugin/scripts/batch_driving.py:82
The risk checked was two live drivers on one batch. `lost` answers true for any batch workflow driving run of the current session, without looking at whether that workflow still runs:

```python
if run["by"] == WORKFLOW and run["session"] == session():
    return True
```

From reading the code, the sequence is:

1. A session starts the batch workflow, which holds the batch.
2. While it runs, the same session runs `shop work batch run <batch> --program-driver`, or starts the workflow a second time.
3. `_taken` sets the first driving run to `ended` and gives the hold to the new run.
4. The first workflow goes on. Its later requests are `work batch advance`, which never reads the hold, so both runs drive the batch.

The item's notes settle this on purpose: a workflow has no process of its own, and a new run by the same session counts the old one as lost. It is therefore not a wrong answer against r413 or r417. It does leave a gap in "one run at a time" inside one session, and neither `commands.md` nor the skill warns that the older workflow must be stopped first. Possible hardening: have the workflow pass its driving run to `work batch advance`, refused once that run is `ended`.

### f3 Minor observation: the change is over the size limit
- item: i1472
- where: -
The range changes 38 files, +1018 -147, against a limit of 1000 changed lines. i1472 makes most of it: `batch_driving.py` (162 lines), its scenario handlers (173), its script tests (174), the re-indented loop of `batch.js`, and its readings and scenarios. i1498 adds the regenerated readings where `meet` became `meet#2` across the batches and items corpus, which is mechanical.
