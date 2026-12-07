---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-270/review-2
kind: review
batch: batch-270
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/292
head: 5d73b6ba3ff06dca4d742ce56430ca02f83554ef
range: 3cfccf354cfd4987bd7603d8fbec8f70c9550674..5d73b6ba3ff06dca4d742ce56430ca02f83554ef
result: clean
---

# batch-270 review 2

## Verdict

The fix for f1 is correct. `epic.ordered` now uses Kahn's algorithm: at each step it places the item that `key` ranks first among the items whose prerequisites in the list are all placed. When a cycle leaves no item ready, it places the first remaining item by `key`. The new test takes the reproduction's three items and expects b2, b3, b1, which meets both r24 and r25.

The older test changed b3 from `medium-value` to `low-value`. This does not weaken it: it still checks that a prerequisite goes before a dependent of higher value (r24). Its old expected order put a `low-value` item with no dependency before a `medium-value` one, which by-value ordering would not do.

`epic show` calls `epic.ordered` with the number key, so its order changes for some inputs too. It is still a dependency order and meets r15.

The spec rebuild commit 78a49eb4f renamed the epics commands in `spec/adapters/cli.toml`. The head commit undoes that: the tree keeps `work epic rank` and `work epic roadmap`, and `change.diff` holds no `cli.toml` change.

All the given checks passed at `Head:` and at the base, and the change is well under the size limit.

## Findings

None.

## Earlier findings
- f1: fixed
