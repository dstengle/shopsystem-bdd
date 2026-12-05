---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-235/review-1
kind: review
batch: batch-235
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/257
head: 8104d0a03a0576ab716ebe968999f53e5bbd96f2
range: 82f0168719c753ed7c513ccc8ecc760599ddb8ea..8104d0a03a0576ab716ebe968999f53e5bbd96f2
result: clean
---

# batch-235 review 1

## Verdict

All five items are built: b1127, b1130, b1123, b1132 and b1092. Each change stays inside its chore's files. New Python files have code-map rows, `.shop/modules.toml`'s `scripts/model_*.py` covers `model_foreign.py`, and the change is under the size limit (+310 -12 of 1000). Every run passed at `Head:`.

b1132 skips the real record `.shop/records/measurements/2026-11-28-b906-tutorial-walk.md` (id and about both `example.org/notes/notes-cli`), and its tests check the notice and both counter-cases. b1130's `names_hook` takes the status from the `item_fields` that `given_item_is` writes. The negated Then now looks for a names-table row's id, and the title counter-example is kept for non-item names.

The b1092 skill posts with `gh` directly. Decision 0175 says the reporting skill files the issue, and only the backlog's reading of reports must go through the issue host port, so the skill fits it. The skill dispatches no agent, so decision 0176 does not apply. The README line in b1092's notes is outside its chore files and is kept as idea b1133. No test was removed or weakened, and no `.feature` file changed.

## Findings

### f1 Minor observation: a measurement record of an example's context with no `about` is skipped unchecked
- item: b1132
- where: plugin/scripts/model_foreign.py:180
`example_context` turns a record down only when one of its `about` values names something outside the example's path. With no `about` the loop never runs, so a record whose id is `measurement/example.org/notes/notes-cli/<name>` and that has no `about:` line still gets a notice and is not checked. Line 17 of the item's notes asks for a record that "says it measures another context". This record says so only in its id.

Reproduction: write the fixture of `test_foreign_measurement.py` without its `about:` line. `spec check` gives a notice and no file problem.

Hardening: make an empty `about` list return None.

### f2 Minor observation: the example contexts are read again for every record
- item: b1132
- where: plugin/scripts/model_foreign.py:178
`example_context` calls `contexts(examples)` for each measurement record whose id passes the first checks. That call globs and parses every example's `spec/index.md` each time. Only records named `measurement/...` with a path outside this context get that far, so the cost is small today. Reading the set once per `read_records` would avoid it.
