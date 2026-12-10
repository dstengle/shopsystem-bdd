---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-338/review-1
kind: review
batch: batch-338
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/359
head: bdab6015b4bc54b7b12a88baa61275d210dc3033
range: efd99df8e2e3785b5caf700e548cb66716670f49..bdab6015b4bc54b7b12a88baa61275d210dc3033
result: clean
---

# batch-338 review 1

## Verdict

The batch builds both items. i1406's compile no longer names the entry operation's own outcomes and names each gap in the gap form. i1407's repair requests carry the count of refused finishes, the batch brief, and the scenario with its failure. `work batch done` names each failure. The tests are not weakened: the dropped scenarios belong to retired lines and come back under their successors. Nothing holds the merge. There are four observations.

## Findings

### f1 Important observation: implementers.repair loses its `failed` outcome while batches r357 still routes on it
- item: i1407
- where: shopfloor/spec/modules/agents.md:16
i1407's model block declares `operation repair(...) outcomes: done → the fix | refused: open question`. It drops `| failed`, and the batch applies it as written. But batches r357 is still live: "If the implementers service fails the request to repair a task of a batch, then the batches service shall refuse the request to run the batch and name the task." Its routing decision in batch_route_build is still registered on `implementers.repair` / `failed`. So the model no longer declares an outcome that a live line and its decision handle. The Notes say nothing about the removal, so it looks like it came from copying the `build` line badly. `spec check` is not among the runs, so nothing here confirms whether it flags this. Fix in a follow-up item: put `| failed` back in the repair signature, or retire r357 and its decision.

### f2 Minor observation: a failure's "last lines" take in captured output and same-named tests
- item: i1407
- where: shopfloor/plugin/scripts/batch_rerun.py:34
`failure` keeps every non-blank line from the matching `____ <name> ____` header up to the next header or `===` line. It matches on the bare function name only.
- **Captured output:** pytest prints `--- Captured stdout call ---` sections inside the same report section, after the traceback. For a test that prints, the last 15 lines are its captured output, not "its assertion and the end of its traceback" as the vocabulary defines failure.
- **Same name:** two failed tests with the same function name in different files both match. Their sections run together, and each test can be given the other's lines.
- **Parametrized ids:** an id with a space (`test_x[a b]`) never matches its header, so it falls back to the summary line.

Reproduction: put a section with a `--- Captured stdout call ---` block of 20 lines into `failure`'s input; the result is those 20 printed lines. Hardening: stop at a `- Captured ` line, and match the header against the whole `Class.test` path.

### f3 Minor observation: the text output still lists missing exits by `<operation>: <outcome>`
- item: i1406
- where: shopfloor/plugin/scripts/spec_graph_render.py:90
r75 says the compile does "not name the operation outcome". The notice for missing exits is gone. But the text output (the content without `--json`) still prints the MISSING header with `  <operation>: <outcome>` for each missing exit. One reading is that this only shows the graph's missing exits (r37), so it is not a finding against the line. Still, a person reading the text sees the entry operation's outcomes listed as a gap. The scenario checks only the JSON notices. Consider leaving them out of the text too, or marking them as graph content.

### f4 Minor observation: the change is over the size limit
- item: -
- where: -
`## Size` gives 30 files, +900 −436 (1336 lines changed) against a limit of 1000. Most of it is i1407: seven retired batches lines and their successors in `features/batches.feature`, `grammar/corpus/spec/batches.md` and `spec/capabilities/batches.md`, the repair handlers, and `batch_rerun`'s failure. i1406's graphs lines and handlers are the smaller part.
