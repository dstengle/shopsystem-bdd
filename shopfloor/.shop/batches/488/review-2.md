---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-488/review-2
kind: review
batch: batch-488
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/533
head: fa330288fdc9917ee395cb4b17be107f7c524e1b
range: 99b46e92a0c666997a5706aa43aa87558a600041..fa330288fdc9917ee395cb4b17be107f7c524e1b
result: clean
---

# batch-488 review 2

## Verdict

The fix for f1 is right. `_waiting` gathers the group, requirement and universal condition ids of the `in-batch` items of every batch `awaiting-merge`. `_alone` and `_State` both start from them, in `pick` and in `again`. The new test covers the first item picked and the one laid over it. One observation: `work batch amend` does not have the same protection.

I read the failed `tools check` run. It is the two vulture lines on `tests/scripts/test_batch_queries.py` that review 1 already recorded as an observation, and this range does not touch that file.

## Findings

### f5 Minor observation: an amend can still take an id of a batch awaiting its merge
- item: i1737
- where: -
The risk I checked was whether ids are allocated to a batch's items anywhere besides the pick. They are, in `work batch amend`, in `plugin/scripts/batch_amend.py`, which this change does not touch.

`amend` calls `relay` with `taken=_others(root, batch, item)`. `_others` goes over `batch.tasks` only, so it holds the ids of the amended item's own batch. `relay` then renumbers past the task worktree's specification and those ids. Neither holds the lines of another batch that is `awaiting-merge`.

Example, from reading the code and not run:
- batch-1 is `awaiting-merge` with `g4` and `r5` of a capability on its branch.
- batch-2 is `building`, and its item has no lines of that capability.
- The item is given a new line of that capability with `work line`, and `work batch amend` is run.
- If the new line is numbered `r5`, nothing in the amend moves it, and the two batches hold two different requirements under one id.

The same can happen the other way round, when a waiting batch is reopened and amended beside another batch that is also waiting.

This is narrower than f1, since it needs lines added after the batch opened. The fix would be to add the ids `batch_pick._waiting` gives to what `_others` returns, leaving out the amended item's own ids when its batch is among those waiting.

## Earlier findings
- f1: fixed
