---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-334/review-1
kind: review
batch: batch-334
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/355
head: 3aedd30075ab4969074f8215a2fc59fad6a17114
range: 5ade428fb7b6a9a2c914adbb01cab20cdbaf5814..3aedd30075ab4969074f8215a2fc59fad6a17114
result: clean
---

# batch-334 review 1

## Verdict

The batch builds all six requirement lines (r347 to r351) and the i1400 chore. The i1400 change is the same test as before, run once per call instead of once per path. All four checks in `## Runs` pass, as they did at the base, and the change is within the size limit. Nothing needs fixing before merge. The findings below are observations: two hardening gaps in how the routes look up the kept change, and two code-map rows that the change left out of date.

## Findings

### f1 Minor observation: r348's repair finds the kept change by a different query than the one `done` refused on
- item: i1394
- where: plugin/scripts/batch_route_build.py:201
`repair_uncited` looks up the kept change again with `batch_queries.uncited`. That query only sees commits on the task branch's own first-parent line. `work batch done` refuses using `batch_commits.unmergeable`, which also refuses a commit merged in from elsewhere that cites a parked item. In that case the route finds no kept change, so r348 makes no request. The run then ends refused by the new r349 instead of repairing the task. The refusal already names `kept change:<sha>`, and `Run.kept_change` reads it. Using that name would keep the repair on the commit the refusal was about. No line covers the parked-item case today.

### f2 Minor observation: a task can get two repairs, or its item two parks, from one refused submit
- item: i1397
- where: plugin/scripts/batch_route_review.py:140
r342/r350 (repairs) and r339/r351 (parks) all react to the same `kept change citing no item` reason, and each pair can apply in the same run. Suppose a task's branch holds both a commit of its own that cites no item and one merged in from a side branch. Then r342 and r350 each return an `implementers.repair` for that task, with different kept changes. At the third refused submit, r339 and r351 each return a `batches.park` for the same item. `_park` removes duplicate items only within one call. The run would dispatch two repairers, or park the item twice. No scenario sets up both cases, so this is hardening.

### f3 Minor observation: held_uncited's item list differs from the one the submit refuses on
- item: i1397
- where: plugin/scripts/batch_queries.py:100
`held_uncited` decides whether a commit cites an item using every task's item, parked ones included. `work batch review` refuses using `citable`, which holds only the task's item and earlier in-batch items. A merged-in commit that cites a later in-batch item, or a parked one, is refused at submit, but neither r342 nor r350 finds it. That case falls outside r350's wording, so the run now ends refused under r349 instead of `run ending with no exit`. Also, a task whose `lines_commit` raises is skipped without adding its own commits to `own`. A kept change that is that task's own could then be reported as merged into another task. This is an edge no line names.

### f4 Minor observation: the code-map rows for batch_route.py and batches_handlers_route.py leave out r349
- item: i1396
- where: docs/reference/code-map.md:325
The change gives `batch_route.py` a second refusal, `graph node refused with no next request` (r349). The row for `scripts/batch_route.py` still lists only `graph node outcome no graph transition takes`. The row for `tests/scenarios/batches_handlers_route.py` (line 497) still says r318, r319, r333. It mentions neither g349 nor the new binding of `replied reason` and `operation outcome`. Both rows should name r349 so the code map stays accurate.
