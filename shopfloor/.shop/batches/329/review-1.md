---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-329/review-1
kind: review
batch: batch-329
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/350
head: e1292d2adedacfb3e586252849bdb5106a33921f
range: dd07ef2052bcbaf7f4bfad1ead34286074d1e954..e1292d2adedacfb3e586252849bdb5106a33921f
result: fix-now
---

# batch-329 review 1

## Verdict

The batch builds reviews r29 and batches r345 as their lines say, and builds r344 for only one item. When the scenarios of two items in the batch break, the route repairs the tasks of the first item only. That finding is to fix now. Every check passed at `Head:`, and the change is within its size limit.

## Findings

### f1 Important fix now: r344 repairs the tasks of only the first item whose scenario breaks
- item: i1367
- where: shopfloor/plugin/scripts/batch_route_review.py:310
`repair_breaking` calls `batch_broken.task_of`. That function returns the first task that matches (shopfloor/plugin/scripts/batch_broken.py:116-128), and the route repairs only the tasks of that one item:
```python
found = batch_broken.task_of(run.root, run.batch, held)
...
for t in held if t.item == found.item]
```
r344 applies to every scenario of an item that breaks: "While a scenario of an item in a batch breaks ..., then the driver shall repair every task of the item." Take a batch whose kept failed ids name a scenario of i1 and a scenario of i2. The route repairs the tasks of i1 and sends nothing to i2's tasks. i2's scenario is then left broken until the next submit is refused, and the driver gets that refusal and pays another full test run for a line that already asked for the repair. The scenario of g344 has only one item breaking, so it does not catch this.

Fix: repair every task of each in-batch item one of whose scenarios a kept failed id names. One way is a `batch_broken` query that returns every matching task rather than the first one, keeping `task_of`'s fallback for the case where no item's scenario breaks. Add a scenario, or a test case, with two items whose scenarios both break.

### f2 Minor observation: the r29 refusal also names tests that succeed alone
- item: i1367
- where: shopfloor/plugin/scripts/batch_review.py:231
`_tested` names every id that `batch_rerun` kept. When the whole run fails on test A, which succeeds alone, and test B, which does not, `batch_rerun.alone` reruns both. That rerun fails, so A and B both stay kept, and the refusal names A as a `breaking scenario` too. r29 names only a scenario that "does not succeed alone". This does no harm today, because the repair only takes test files. A fix would rerun the failed ids one by one, or name only the ids that still fail in the rerun.

### f3 Minor observation: the fallback that matches on reached files can send r344 a scenario of no item
- item: i1367
- where: shopfloor/plugin/scripts/batch_broken.py:125
`task_of` falls back to "a task whose change reaches a failed id's file". So a scenario of no item, in a test file that a task's change reaches, is routed to r344's repair and never to r345's end. Read literally, r345's While ("no scenario of an item ... breaks") holds in that state. This is the same reading `work batch next` already gives r161 and r162, and the item asks for that parity, so it is recorded here and does not hold the merge.
