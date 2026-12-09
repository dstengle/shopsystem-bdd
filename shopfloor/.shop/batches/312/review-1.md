---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-312/review-1
kind: review
batch: batch-312
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/334
head: af97a9f50397b26eb130b499c52334a7133ba6e6
range: 8a548e1de47ad664dfe5f67c72baa0f86055934e..af97a9f50397b26eb130b499c52334a7133ba6e6
result: fix-now
---

# batch-312 review 1

## Verdict

The batch writes r289 and r290 and retires r260 properly. The advance counts a task's refused finishes and parks the item when the count reaches `PARK_AT`. But the reason it compares contains the test command that was run. A failing pytest suite changes that command between the first refusal and the second, so a real task is parked at its fourth refusal in a row, not its third. One finding to fix now.

## Findings

### f1 Important fix now: a pytest failure is parked at its fourth refusal in a row, not its third
- item: i1330
- where: plugin/scripts/batch_refusals.py:279
`reason` takes the refusal's first line. For a test failure, that line comes from `batch_tasks.tests_pass`:
```
"%s: the tests `%s` failed in %s (%s):\n%s" % (command_name, command, tree, outcome_read.why(done), tail)
```
Here `command` is `batch_command.said(words, ran)`, the words actually run. `run_tests` adds batch_rerun's kept ids to those words (`ran += list(args)`).

What happens to a task whose tests keep failing:
1. Its first refused `done` runs the whole suite, so the first line holds the bare command.
2. That run keeps the failed ids. `batch_rerun.ran` runs those ids first next time, and when they fail again it refuses with that focused run. The second refusal's first line therefore holds the command with the ids appended.

The second reason differs from the first, so `count` starts again at 1. The count goes 1, 1, 2, 3, and the item is parked at the fourth refusal in a row. r290 parks at the third, and the vocabulary's "refused finish" counts refusals for the same failure as one reason.

Under xdist the order can also vary. `batch_rerun.failed` keeps the ids in the order pytest's short summary prints them. When the change reaches more than ten test files, `done` runs in parallel (batch_serial) and that order can change between runs. The `; failed: a, b` suffix can then differ for the same failures and start the count again.

The scenario misses this because its `FAILING` command (`python3 -c "raise SystemExit(1)"`) prints no pytest summary. It keeps no ids, so the command it runs never changes.

Fix: build the reason without the words that were run. For example, drop the command from the first line or normalise it to `[batch] tests`, and sort the failed ids. Add a test where the first refusal keeps ids and the next refused run is the focused one.

### f2 Minor observation: the batch.js part of r290's test only searches the script's text
- item: i1330
- where: tests/scenarios/batches_handlers_driven_refused.py:558
The `names` Then only checks that `workflows/batch.js` contains `startsWith('park item: ')` and `parked`. It never runs the workflow or reads what it returns. A script that collected the parks and then left them out of its result would still pass. The advance's park and the item's question are checked directly, so r290 itself is covered.

### f3 Minor observation: the refusal count is forgotten only through advance
- item: i1330
- where: plugin/scripts/batch_advance.py:84
The kept count at `<git common dir>/shopsystem-bdd/refused/<key>` is forgotten only by advance's own `_done` and by its own park in `_refused`. It is not forgotten when:
- someone runs `shop work batch done` by hand;
- a task's item is parked with `--question`.

The code map says the count is "forgotten at a done or a park", which is wider than what the code does. A stale count could be added to a later refusal of the same task key. Moving `forget` into `batch_tasks.done` and `batch_tasks.park` would make the code match the code map.
