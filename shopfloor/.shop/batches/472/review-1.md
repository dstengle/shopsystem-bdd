---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-472/review-1
kind: review
batch: batch-472
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/515
head: 10a39bb1671e989e246f0c4da363665425073b41
range: aa213a1531d9262d5cd85231f706387704cddb80..10a39bb1671e989e246f0c4da363665425073b41
result: fix-now
---

# batch-472 review 1

## Verdict

The batch builds both lines of i1705. `context.receive` runs the transaction under a context run kept as `running` and then `ended`, which builds r40. It refuses with the transaction named while a context run holding it is `running`, which builds r41. The retirement of r15, the scenarios, the model, the vocabulary and the code-map rows are consistent. One finding to fix: `tools check` passes at the base but fails at `Head:`.

## Findings

### f1 Important fix now: tools check fails at Head on a vulture finding in a file the batch changed
- item: i1705
- where: -
The check `python3 plugin/scripts/tools check --base aa213a1531d9262d5cd85231f706387704cddb80` gives `outcome: failed` at `Head:` but `passed` at the base. Its output shows why:

```
== vulture ==
tests/scenarios/context_runs_handlers.py:110: unused variable 'says' (100% confidence)
```

The unused parameter is in `Stand.report(self, root, item, says)` in `tests/scenarios/context_runs_handlers.py`, at line 110. That line is older than the batch and lies outside the batch's hunks. The check only looks at files the range changes, and the batch changed this one for r41, so the batch now owns the failure. The batch cannot reach `awaiting-merge` cleanly while this check fails. Fix: rename the parameter to `_says`, or use it, keeping the signature the port calls. Then run the check again.

### f2 Minor observation: a context run left `running` by a killed process blocks its transaction for good
- item: i1705
- where: shopfloor/plugin/scripts/context_runs.py:39
`held` writes `ended` in a `finally` block, so an exception still ends the context run. A process that is killed (SIGKILL, a lost machine) skips the `finally`, though, and leaves `<scratch>/context-runs/<transaction>.json` at `running`. After that, every later receive of that transaction is refused under r41. Nothing records which process holds the run, and nothing clears a stale one. No line covers this yet. Reproduction: write `{"status": "running"}` for t1 under the scratch folder's `context-runs/`, then call `context_run.receive(root, "t1")`. It is refused even though no run is alive.

### f3 Minor observation: the check and the write of a context run's status are not atomic
- item: i1705
- where: shopfloor/plugin/scripts/context_runs.py:39
`held` reads the status with `kept(...) == RUNNING` and then writes it with `keep(..., RUNNING)` as two separate steps on a plain file. Two watchers receiving the same transaction at the same moment can both pass the check and both run it, which is the double run r41 exists to prevent. Only one watcher runs today, and nothing sends two receives at once. If more watchers are added, an exclusive create (`open(path, "x")`) or a lock would close this gap.

### f4 Minor observation: nothing yet acts as the mailbox watcher
- item: i1705
- where: -
r40 and r41 name the mailbox watcher as the actor. The batch builds the context service's response to `context.receive`, which is all the two lines require. No code watches a mailbox and calls `context_run.receive` when a transaction arrives, so the item's title is not true end to end yet: a transaction does not start its run "by itself". The notes put this on messaging (i9, i12). Unless another item already covers the watcher, an item for it should be added to the backlog.
