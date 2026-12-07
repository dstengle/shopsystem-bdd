---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-275/review-1
kind: review
batch: batch-275
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/297
head: 81c6d32cdd3e89f380267d3eb3d9e3d3408683aa
range: 47afe4549860f9d422460a9c4aff2b522f481fba..81c6d32cdd3e89f380267d3eb3d9e3d3408683aa
result: clean
---

# batch-275 review 1

## Verdict

The batch builds b1212's two lines (batches#r247, batches#r246). `shop work batch merged` now prints each `started` epic that holds an item of the batch's tasks. It prints the epic after delivery, so its items listed are only those not `delivered`. A started epic that holds no item of the batch is not printed. Each line has a scenario, the code map has rows for both new Python files, and every check in `## Runs` passes as it did at the base. I found nothing to fix now and give two observations.

## Findings

### f1 Minor observation: an item taken out of the batch still counts as one the batch moved
- item: b1212
- where: plugin/scripts/batch_reread.py:162
`moved` builds its set from every task of the batch (`{t.item for t in batch.tasks}`), not from the items the merge delivered. A task can stay in the batch after its item was taken out, parked or made ready again (see `batch_close.merged`, which delivers only the tasks whose item is `in-batch`). If such an item belongs to a started epic, the merge names that epic for rereading even though the batch delivered none of its items. r247 says "holds an item in a batch", which does not settle whether an item taken out still counts. Reproduction: a batch with two tasks, where one item in a started epic was parked before the merge. Its epic is printed after `work batch merged`. A possible fix is to key `moved` on the items `batch_close.merged` delivered.

### f2 Minor observation: an epic item with no file is skipped without a word
- item: b1212
- where: plugin/scripts/batch_reread.py:169
`backlog_items.find` raising `Refused` is caught and the item is dropped, so an epic that names an item with no file gets a shorter reread list and nobody is told. No line names this case, and `work epic show` (epic.py:229) refuses on the same input. Printing the missing id would keep the session from rereading an incomplete list.
