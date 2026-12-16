---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-454/review-1
kind: review
batch: batch-454
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/485
head: 45cba4841b08b5786ab2ebde1ba040516dcba5e3
range: 93e32383cd16fd174d80f259e4aa2bdf9313be94..45cba4841b08b5786ab2ebde1ba040516dcba5e3
result: clean
---

# batch-454 review 1

## Verdict

The batch builds r169 and r170 of i1685. `work ready` now runs the readiness bar on the item as it first read it. It then reads the item again inside `move` and commits that fresh copy, so a change another request committed while the bar ran is kept. Before, the commit wrote back the copy read before the bar. The new scenario's sitecustomize commits a note to the item's file once `readiness_bar.check` returns, and the Then reads the item at `HEAD`. Against the old code that read fails for r169, because the stale copy was committed over the note. The scenarios were generated (`features generate --check` passed), the code map has a row for the new test file, and no test was removed or weakened. All runs passed at `Head:` as at the base, and the change is well under the size limit. There are two hardening observations and nothing to fix now.

## Findings

### f1 Minor observation: the re-run of the bar when the intervening change touched the requirement lines has no scenario
- item: i1685
- where: plugin/scripts/backlog_moves.py:191
In `again`, the bar runs a second time when the fresh item's `Requirements` section differs from the one checked. No line of the batch names this path and no scenario reaches it. The new scenario's intervening change only adds a line under `## Notes`, so `again` never calls `check`. The path is sound defence for items#r1: a shaped item is set to `ready` only if it meets the bar. A test where the intervening change adds a failing line to `## Requirements` would show that the refusal path holds. Reproduction: in the scenario's sitecustomize, write a requirement line that breaks the bar in place of the note; `work ready` should then refuse and commit nothing. Nothing in the batch checks this today.

### f2 Minor observation: on a `ready` item, the reply names the item as it was read before the bar
- item: i1685
- where: plugin/scripts/backlog_moves.py:187
When the item is `ready`, `ready` returns the `item` read before the bar ran. `backlog_cli.py:268-271` passes that item to `moved(item)` for the reply. Suppose the intervening change was `work withdraw` or `work reopen` on the same item. Nothing is written, so the file keeps that change and r170 holds. The reply, though, still reports the old status. Reading the item again before returning (`find(root, name)`) would make the reply match the file. I checked the CLI caller to confirm the returned item is what gets printed.
