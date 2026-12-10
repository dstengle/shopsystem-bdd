---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-340/review-1
kind: review
batch: batch-340
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/361
head: abc3f4b1805d68b6391865bbe2607b4a8519e8af
range: 7fa18a1120a78d77760c96228f0c1aae0d993855..abc3f4b1805d68b6391865bbe2607b4a8519e8af
result: clean
---

# batch-340 review 1

## Verdict

The batch builds both items. I found nothing to fix now. The rules, the code map, the size and every run are met. There are two observations about edges that no line names.

i1281 (batches#r368): `batch_queries.built` now counts a running task as built when its item holds no requirement and no chore (`nothing_to_build`: no ids from `batch_tasks.item_ids` and `backlog_chore.read` is None). So `batch_next.pick` gives `finish task` for that task instead of `build task`. `batch_advance` takes the pending task through `prepare task` (resume) and then `finish task` (`work batch done`), which leaves it `done`, as the line says. I checked `batch_tasks.checked` (plugin/scripts/batch_tasks.py:178-235) for this risk: does `done` refuse a task whose branch has no commit citing its item? It does not. It checks the worktree, uncommitted files, uncited or feature-touching commits, layout, size, chore scope, unbuilt ids and tests, and it asks for no citing commit. So the finish goes through. The scenario was generated (the `features generate --check` run passed), its handler is in a new file, and that file has a code-map row.

i1282: the model line gives `implementers.repair` its `failed` outcome back, and the `the implementers service` entry is written again as the item gives it. No code is needed.

No test was removed or weakened. Size is 12 files, +97 -8, under the limit of 1000.

## Findings

### f1 Minor observation: the graph's resume still sends a nothing-to-build task to an implementer
- item: i1281
- where: plugin/scripts/batch_route_build.py:121
r368 is built only on `work batch advance`'s path (`batch_next.pick` through `batch_queries.built`). The graph's routing decision `build_running` (r293) still sends `implementers.build` for every running task, including one whose item holds no requirement and no chore. A run of `batches.run` through `work batch route` would still dispatch an implementer that has nothing to commit, and that is the stall i1281 describes. No line of this batch asks for this, so it does not hold the merge. A later line could give r293 the same condition.

### f2 Minor observation: an item that only retires lines, or only changes an adapter contract, is finished with no build
- item: i1281
- where: plugin/scripts/batch_queries.py:56
`nothing_to_build` treats "holds no requirement" as "`item_ids` is empty". So an item whose `## Requirements` holds only retirements, relation rows or an adapter contract's entries (cli.toml operations) is also finished with no build. Such an item can need code: handlers of a retired scenario taken out, or a new CLI operation. Its task would go `done` untouched, and the gap would only show at submit (bindings, or the whole-suite run). This matches the line's wording, and no client sends such an item today. If it happens, the reproduction is: an item with only a `- r<n>` retirement in a batch, then `work batch advance`, and its task goes `done` with no `build task`.
