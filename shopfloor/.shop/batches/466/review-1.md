---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-466/review-1
kind: review
batch: batch-466
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/504
head: 0ce49170f24ab2e80cb78b3ad3053273bf61a653
range: d53b2bc838ef2df8f0b82ac7d21b7df5fe6990fb..0ce49170f24ab2e80cb78b3ad3053273bf61a653
result: clean
---

# batch-466 review 1

## Verdict

The batch builds i1708's two lines. For batches#r501, a ready item whose new line belongs to no graph and whose scenario passes on the lay is still reopened, with the scenario named. For batches#r502, a graph member line whose scenario passes is taken out of its capability's `unbuilt:` in the lay's commit and named as built by the lay, and the item is kept. r446 is retired and its scenario is gone. That scenario's own Thens (the item reopened, the scenario named) now carry r501, which the new handlers file covers. The features were regenerated, as `features generate --check` shows. The code map gets a row for the new test file, and the `batch_laid.py` row is updated. The change is well under the size limit and every run passed at both the head and the base. There is nothing to fix now; I have two observations.

## Findings

### f1 Minor observation: the runs do not include the batch's scenario tests, so nothing given shows the r501 and r502 scenarios passing
- item: i1708
- where: shopfloor/tests/scenarios/batches_handlers_graph_lay.py:1
`## Runs` lists only size, `tools check`, `features generate --check`, `features bindings --unbound` and `spec decisions --check`. None of them runs pytest on `tests/scenarios/`, so no outcome shows that the new handlers pass in either scenario. I could not check two things they depend on, and I verified both only by reading.

First, the item's `BLOCK` puts `graph: [g10 notes.archive]` before the `#### [g10]` group heading. `spec_read.py:163-168` reports a `graph:` line outside a group as a problem, so the test depends on `work line --graph`'s item form being laid as a group's `graph:` line.

Second, the r501 scenario's Thens are the handlers that used to take r446's. `batches_handlers_cross_retires.py:7` still calls them "the other handlers of r446's steps".

Nothing here holds the merge. The scenario test run at merge is what confirms it.

### f2 Minor observation: a graph line is named "built by the lay" even when the item is reopened for another line
- item: i1708
- where: shopfloor/plugin/scripts/batch_laid.py:139
In `passing`, a graph member's hit is added to `taken` and to `notes` before the code knows whether another, non-graph line of the same item gives a reason. When one does, the item is reopened and `batch_applied` skips `built`, because it checks `if taken and not reasons`. The note is still in `notes` and the id is still in `taken`.

Today the note is not printed, because `batch_start.py:76` collects `unrun` only from kept items. The opening stays correct, but only because of that filter. Two fixes would make it hold on its own: add the graph notes only when `reasons` is empty, or clear `taken` and the notes for a reopened item.
