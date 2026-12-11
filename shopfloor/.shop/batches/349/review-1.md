---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-349/review-1
kind: review
batch: batch-349
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/370
head: bd5158eafbf6d58af61dc74163d49d359cce2167
range: fb2dd98e84a79f33e12c8376fd78bddb3a63d464..bd5158eafbf6d58af61dc74163d49d359cce2167
result: clean
---

# batch-349 review 1

## Verdict

The batch builds both items. drafting r141, r142 and r143 are met: `work line --remove` takes the graph pair out when it empties its group, `--remove-graph` takes a pair out on its own, and removing a pair the item does not hold is refused naming `<cap>#g<n>`. b918 is met: the abandon subject leaves out an empty `-> ready` part and names each parked item as `needs-input`, and its chore test checks that. The new scenario handler has its row in the code map. Every run passed at `Head:` as at the base, and the change is well under the size limit. No test was removed or weakened. Two observations, nothing to fix now.

## Findings

### f1 Minor observation: `--remove-graph` can leave an empty capability block in the item
- item: i1430
- where: plugin/scripts/backlog_graph.py:179
`unjoin` takes the group's pairs out and calls `render(blocks)` straight away. It does not drop a block that has nothing left. `backlog_reword.remove` sends its result through `_written` (backlog_reword.py:100), which deletes a block with no groups, terms, relations, retired ids, language or new declaration. If an item's block of a capability holds only a graph line for a live group, `--remove-graph` leaves that capability's heading in the item with nothing under it. No line asks about this case and no scenario covers it. Hardening: send `unjoin`'s blocks through the same emptiness check.

### f2 Minor observation: `--remove-graph` does not refuse being given with `--remove` or `--reword`
- item: i1430
- where: plugin/scripts/backlog_graph.py:188
`_removed` refuses `--graph`, a line text and `--into` beside `--remove-graph`, but it does not check `args.remove` or `args.reword`. Whether `work line b<n> --remove-graph cap#g1 --remove cap#r1` runs only the graph removal, or the `--remove` path first, depends on the dispatch order in backlog_cli.py. That order is outside the change and I did not follow it. No client sends this combination today. Hardening: add `remove` and `reword` to the refusal at line 188.
