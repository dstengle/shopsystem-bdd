---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-342/review-1
kind: review
batch: batch-342
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/363
head: 3979b46c2111a07e8ee31ac7335885f2d2d0e1c8
range: ff5215334e20962986258fbc91dcffb8f0c69737..3979b46c2111a07e8ee31ac7335885f2d2d0e1c8
result: clean
---

# batch-342 review 1

## Verdict

The batch builds both items: r369 and r370 for i1420, and r371 to r374 for i1417. The tests that were taken out belong to the retired lines r293 and r345. Every run passed at `Head:`. There is no finding to fix now; two observations follow.

## Findings

### f1 Minor observation: no scenario checks that `work batch advance` builds a resumed batch's running tasks any more
- item: i1420
- where: tests/scenarios/batches_handlers_driven.py:46
**What was removed.** The handlers of g293 (`given_request`'s resume, `_shape`'s resume branch, `has_brief`, `builds`, `_dispatches`) were deleted when r293 was retired.

**What still checks this.** r369 is now checked only through `work batch route` (batches_handlers_route_resumed.py). No scenario now checks that `work batch advance` (the batch.js driver of decision 0177) returns `build task` with the batch brief after resuming a building batch. The deletion follows the retired line, so it is not a weakened test. But that path of the driver in use today is no longer covered.

**What I verified.** No other handler in the diff reads `prepare task: shop work batch resume` followed by `build task`.

### f2 Minor observation: the look at's prompt does not say where to commit the fix or which `Item:` to cite
- item: i1417
- where: plugin/scripts/langgraph_prompts.py:69
**The gap.** The `look at` template is batch.js's generic judge text. It tells the implementer to park, merge or abandon. It never says to commit the fix on the batch's branch or a task's branch, nor to cite an item, although the vocabulary entry for "look at" says that is what the implementer does.

**The risk.** A fix committed on the batch's branch with no `Item:` trailer would make the next submit (r371) be refused as `kept change citing no item` instead of passing. The batch.js path has the same gap today, so this is hardening.

**A related edge I checked.** In batch_refusals.py, the reason includes the sorted failed tests. So a look that only changes which tests fail starts the count again at one, and a second look is asked before r373 ends the run. That follows r340's "for one reason" rule.

**Fix (later).** Add to `PROMPTS["look at"]` where to commit and the `Item:` trailer to use.
