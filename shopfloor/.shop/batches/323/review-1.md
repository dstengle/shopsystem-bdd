---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-323/review-1
kind: review
batch: batch-323
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/344
head: 64c1eba045838bba75f87d12131d0069f242797e
range: 972df3d95d4c7f73c66b1b4556d9e4e4a9923d20..64c1eba045838bba75f87d12131d0069f242797e
result: clean
---

# batch-323 review 1

## Verdict

The batch builds both items. I found nothing to fix now. i1374's chore changes only `tests/scripts/test_hooks.py`, as its chore files allow, and the test now looks for `i1` as a whole word. i1380 builds r318 and r319:

- `work batch route` returns the next requests of the transitions that leave the node on its outcome. The operation each one reaches is checked against the domain model's parameters.
- An outcome that no transition leaving the node takes is refused with the `graph node outcome no graph transition takes` reason, naming the graph node and the operation outcome.

`batch_queries.py` takes `_in_batch`, `_unfixed`, `_cites`, `_built`, `_conflict`, `_uncited` and `_parked` out of `batch_next.py` unchanged. The code map has rows for the four new Python files. Every run passes, as it did at the base, and the change is under the size limit.

## Findings

### f1 Minor observation: the batches.run scenarios still take their When on `work batch advance`
- item: i1380
- where: shopfloor/features/batches.feature:2738
i1380's Notes say that the scenarios of batches r259, r261, r262, r264, r265, r271, r274, r276, r289, r290, r293 and r294 move their When from `work batch advance` to `work batch route`, and their Then to its next requests. The change adds only the g318 and g319 scenarios. The routing decisions for those lines are checked by `tests/scripts/test_batch_route.py` alone, and only for r259, r289, r290, r293, r294 and r276. The scenarios of those lines still drive `advance`. The item's requirement lines (r318 and r319) do not ask for the move, so it does not hold the merge. It should be written as an item of its own so it is not lost.

### f2 Minor observation: a refusal reason no transition holds is refused as an untaken outcome
- item: i1380
- where: shopfloor/plugin/scripts/batch_route.py:545
`taken` matches the reply's refusal reason as well as the node and the outcome. So a node run that ends `refused` with a reason no transition holds is refused with the `graph node outcome no graph transition takes` reason, even though transitions leaving the node do hold that outcome. Example: `--from implementers.build --outcome refused` with no `--reply`, or with a reason other than `open question`. r319 names only the outcome, and the refusal also names `reason:<r>`. This reads as a reasonable extension of r319, but no line states it.

### f3 Minor observation: some routing decisions return nothing and are not refused
- item: i1380
- where: shopfloor/plugin/scripts/batch_route.py:553
A transition with a precondition can apply and then return None, because its precondition does not hold. Example: `--from batches.resume --outcome done` when tasks are still pending, neither running nor all done. In that case the route returns `returned` with no requests and no `ends`, and prints `no request`. No line says what the driver should do then. A driver that keeps routing on this output could stall without anything telling it why.
