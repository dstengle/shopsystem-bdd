---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-321/review-1
kind: review
batch: batch-321
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/342
head: cf2d1ba1cbd5071a2b389ac1148be7f082f5efc3
range: f2d5449580f6d2ce82212e4c60471bab3156199d..cf2d1ba1cbd5071a2b389ac1148be7f082f5efc3
result: fix-now
---

# batch-321 review 1

## Verdict

The code and tests build r310, r311 and r312 as the lines say. The runs are clean, nothing in the range removes or weakens a test, and every Python file stays under the size limit. One finding to fix: the three new groups no longer belong to the `batches.run` graph, which i1342 set out to fix.

## Findings

### f1 Important fix now: g310, g311 and g312 joined no graph, so batches.run loses its repair and correct transitions
- item: i1342
- where: spec/capabilities/batches.md:488
The retired groups g272, g273 and g286 each had a `graph: batches.run` line (removed at spec/capabilities/batches.md:383, :387 and :423 in change.diff). The groups that replace them, g310, g311 and g312, have no `graph:` line. Their groups in .shop/backlog/i1342.md have no `graph: [g<n> batches.run]` pair either, so `work batch start` laid them with none.

Risk checked: spec_graph.py:55 picks a graph's lines only from groups whose `graph:` line names the operation. So after this change, the batches.run graph has no repair after a submit refused for an uncited or conflicting kept change, and no correct after a review concludes. Before, those transitions were in the graph, but without their task, file, branch or finding.

That defeats the item's own Notes: "so the compiled batches.run program cannot get past a refused submit or a review with findings". The i1265 experiment compiles exactly this graph. None of the runs in the brief compiles the graph, so nothing in them caught it.

Fix: give each of g310, g311 and g312 the `batches.run` graph pair through `shop work line --graph batches#g<n> batches.run` (backlog_graph). Then check that `batches.run`'s graph lists r310, r311 and r312 with their fan-outs.

### f2 Minor observation: the conflict repair's report names one task's branch while the step fans out over every task of the item
- item: i1342
- where: plugin/scripts/batch_next.py:164
`report()` for `fix task` with a clash still formats only `clash[0].branch`. `pick` returns every task of the later item (line 150), so the `tasks` list and `report` could disagree.

Today batch_tasks.py:2 makes one task for each item, so the fan-out over the item's tasks is always one task and nothing differs. If an item ever had two tasks, `report` would name one branch and `settle` would merge into both.

### f3 Minor observation: two tasks holding the same merged uncited commit are both told to amend it, side by side
- item: i1342
- where: plugin/workflows/batch.js:157
Under r310, a task that merged an earlier task's branch also holds that branch's uncited commit (the scenario's w2 and w3 holding k1). `_uncited` lists both tasks, and `settle` runs both implementers in parallel. Each rewrites the same commit on its own branch, one of them inside merged history, so the next `work batch review` can find a new conflict between the two branches.

This is what r310 asks for, and no line names an order for it. Recorded as hardening: amending on the earliest task first, then re-merging, would avoid the rewrite.

### f4 Minor observation: the test suite is not among the runs
- item: -
- where: -
`## Runs` gives size, check, features generate --check, bindings and decisions, but no pytest run of the batch's scenarios. So nothing given shows that the new handlers pass. That covers tests/scenarios/batches_handlers_driven_fans.py (the t4 task made one of i94 at line 57, and the r6 finding corrected through `_corrected` with f4) and the rewritten conflict handler. The review relies on `work batch done` having run the item's scenarios.
