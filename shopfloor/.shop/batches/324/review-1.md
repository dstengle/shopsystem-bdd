---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-324/review-1
kind: review
batch: batch-324
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/345
head: c50c74ab61cdeac72817698a23f08c7ddb49e123
range: d3748d8852016371e9626feafa524dc2f4d2afbe..c50c74ab61cdeac72817698a23f08c7ddb49e123
result: clean
---

# batch-324 review 1

## Verdict

The batch builds all three items in `work batch route`'s routing decisions: r320-r324 as one repair decision for each finish reason, r325 and r326 as the run's entry split by the batch's status, and r327-r329 as the submit after a finish, a park or a resume, reading only tasks of items still `in-batch`. The code map, the size (904 changed lines against a limit of 1000) and every run are clean. Nothing needs fixing before the merge. There are three observations, about the workflow driver and about failing tests.

## Findings

### f1 Minor observation: the workflow driver still repairs every refused finish and cites retired r289
- item: i1366
- where: plugin/workflows/batch.js:105
`batch.js` still sends every `finish task` step with a refusal to `repair()`, whatever the reason:
```
else if (step.instruction === 'finish task' && step.refused) questions = await repair(step)
```
Its comment at line 105 still cites `batches r289`. So does `batch_advance.py`, in its module docstring (line 20) and in `_refused`'s docstring (line 89). r289 is now retired. I read `batch_advance.advance` and `_refused` (lines 88-106, 154-180): the advance returns any refusal with fewer than three in a row, with no check of the reason. So the r320-r324 restriction holds only in `work batch route`, the graph's routing, which is what the item's notes aim at. The near-term driver of decision 0177 still repairs a refusal for bad usage or a broken command. Its loop is bounded only by the "same step three times" break and the 40-round cap.

The `repairs` Then handler deleted from `tests/scenarios/batches_handlers_driven.py` was the one check that `batch.js` dispatches a refused finish as a repair. It went with g289's scenario. No scenario now covers that dispatch.

What to do: correct the stale citations. Then record an item that either filters the workflow's repair by the r320-r324 reasons or moves the workflow onto `work batch route`.

### f2 Minor observation: a finish refused for failing tests takes no transition in the graph
- item: i1366
- where: plugin/scripts/batch_route_build.py:682
`REPAIRED` names only the five reasons that come from `backlog_chore` and `batch_tasks`. A `work batch done` refused because the task's tests fail has its own reason (`batch_refusals.reason`: the refusal's first line with the failed ids), and that reason is none of the five. Under r320-r324, then, a failing-tests refusal at a count of one or two is not repaired. It reaches no transition, so `work batch route` refuses it under r319, and r290 can never reach its third refusal to park the item.

This is what the lines say. Before this batch, r289 repaired it, and `batch.js` still does (the first observation). So the gap is in the requirement lines, not in this code.

Reproduction: `work batch route <batch> --from batches.finish --outcome refused --reply <envelope whose reason is a failing-tests refusal> --task t1`, with a count of 1, returns refused, not a repair. What to do: record an item for a line that repairs a finish refused for failing tests.

### f3 Minor observation: the submit and entry scenarios now check the route only, not the advance
- item: i1370
- where: tests/scenarios/batches_handlers_route_join.py:1
The scenarios of the retired r265 and r294 used to check that `work batch advance` actually took `work batch review` after a finish or a resume. That check was the `submits` handler deleted from `batches_handlers_driven.py`. The new r327-r329 scenarios check only `work batch route`'s requests. So nothing now checks that the advance submits after a park when every other in-batch item's tasks are done.

I read `batch_queries.tasks` and `all_done`. Both `batch_next`'s pick and the route read the same in-batch filter, so the behaviour should hold. The r325 and r326 scenarios do still check `work batch run` as well as the route. This is not a weakened test of a live line, but the advance's park-then-submit path is left unchecked.
