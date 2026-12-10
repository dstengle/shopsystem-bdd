---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-337/review-1
kind: review
batch: batch-337
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/358
head: 1dbc40ef28dfc56337a49c73c26029b51a1ec6fb
range: ced78e4b318d516d46108ed78d22909d9c209f12..1dbc40ef28dfc56337a49c73c26029b51a1ec6fb
result: clean
---

# batch-337 review 1

## Verdict

The batch builds all three items. i1404's r355–r358 are built in `batch_route.reply` and as three `failed` exit decisions. i1403's r359 and r360 are built as two submit decisions split on `batch_queries.merged_task`, and r350 is retired properly. i1405's r73 and r74 are built as `langgraph_target.wired` giving `spec_graph_answers` notices. No test is weakened. The `.feature` files match what `features generate` writes, the code map rows are updated, and the change is within the size limit (913 of 1000 lines). Every run passed, as at the base. There is one hardening observation and nothing to fix now.

## Findings

### f1 Minor observation: batch.js's new r359 settle branch can never be reached
- item: i1403
- where: plugin/workflows/batch.js:828
The new branch in `settle` (`step['merge branch'] && kept`) runs only when one fix-task step carries both a `merge branch` and a `kept change`. The workflow gets its steps from `work batch next` (`batch_next.poll`). I read `poll`, and it never gives both at once:
- It gives `merge branch` only for a conflict (`clash`).
- It gives `kept change` only for a task's own uncited commit (`bare`, computed only when `clash is None`).
- It never calls `batch_queries.held_uncited` or `merged_task`.
So the workflow driver never gets an r359 (or r351/r360) step, and this message is never sent. It does no harm, since a conflict step still gets its old message. But it looks like batch.js has r359 when only the LangGraph route (`batch_route_review.repair_merged_uncited` and the `remerge` prompt) does. To reproduce: on a batch where a task holds another task's amended uncited commit only through a merge, `work batch next` returns `submit batch` or `look at failure`, never a `fix task` step with `merge branch` and `kept change`. Fix: either have `batch_next` fan out `held_uncited` and `merged_task` the same way the route does, or take the branch out until it does.
