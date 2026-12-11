---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-346/review-1
kind: review
batch: batch-346
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/367
head: 9f6d2339f7e632104d1fd3dc4369bb6a67972455
range: 6e15acb175ef62d4e70804855a7fee754500ae4f..9f6d2339f7e632104d1fd3dc4369bb6a67972455
result: fix-now
---

# batch-346 review 1

## Verdict

The batch builds all four lines, but one fix is needed first: the `tools check` run fails at `Head:` and passed at the base, because ruff rejects the new test file of i1426.

## Findings

### f1 Important fix now: ruff ISC004 fails `tools check` on the new readiness_handlers_graph.py
- item: i1426
- where: tests/scenarios/readiness_handlers_graph.py:21
`## Runs` gives `python3 plugin/scripts/tools check --base 6e15acb17...` as `Outcome: failed (base: passed)`. The output shows why:
```
tests/scenarios/readiness_handlers_graph.py:21:33: ISC004 Unparenthesized implicit string concatenation in collection
tests/scenarios/readiness_handlers_graph.py:23:38: ISC004 Unparenthesized implicit string concatenation in collection
```
The `WORLDS` tuples split each item line into two string literals inside the tuple, with no parentheses around them. The batch broke the repository's lint gate. Fix: wrap each split literal in its own parentheses, e.g. `("If the notes service ... " "shall archive the note.")`, or put each on one line under 120 columns, then rerun `tools check` until it passes.

### f2 Minor observation: r131's "requests an operation" condition is not checked
- item: i1426
- where: plugin/scripts/readiness_graphs.py:404
In r131, the group's requirement must request an operation and also have a replied operation that a graph member requests. `unjoined` only looks at `line.replied`, so it never checks `line.requests`. An item line that replies to such an operation but requests nothing (for example "If the notes service refuses the request to file a note, then the notes service shall name the note.") would be refused. No line asks for that refusal. What I read: `spec_graph.Line` keeps `requests` separately from `replied` (spec_graph.py:117-128), and `unjoined` reads only `replied` and `reaches`. Hardening: add `and line.requests` to the r131 branch.
