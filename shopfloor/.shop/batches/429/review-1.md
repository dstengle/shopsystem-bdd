---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-429/review-1
kind: review
batch: batch-429
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/447
head: ae2f0017a27a71eff52c047dbd40f142b722da8a
range: 0a6fcc6849bd9f7c8462e835c376eefe67be2a71..ae2f0017a27a71eff52c047dbd40f142b722da8a
result: clean
---

# batch-429 review 1

## Verdict

The batch builds i1630. It retires batches r211-r215, r218-r222, r226, r248-r256 and r368, their groups and scenarios, the `advance` vocabulary entry, the `operation advance(batch)` model line and cli.toml's `batches.advance` table. It removes `batch_advance.py`, `workflows/batch.js`, the advance handlers and their tests. It moves `work batch run`'s own path into a new `batch_run.py`, which has its code-map row and keeps r282, r325, r326, r337, r354 and r423. It rewrites the batch brief so the driver makes one background run of `shop work batch run <batch> --graph-runner --json` and follows its outcome, as the item's answer asks. Every check passed, at the head and at the base. I found nothing to fix now: three observations follow.

## Findings

### f1 Important observation: decision 0177 is still accepted but describes the batch workflow this batch removes
- item: i1630
- where: -
`spec/decisions/0177-a-batch-is-driven-by-a-workflow-script-in-place-of-a-driver-agent-the-seed-of-the-execution-graph.md` is a `judgement` decision in force. It says a batch is run by `plugin/workflows/batch.js`, "a deterministic loop over work batch advance". This batch deletes both, so the change goes against that decision.

The LangGraph adapter's decisions are also left stale:
- `adapters/langgraph/adr/0009-an-agent-is-prompted-from-a-template-of-its-operation.md` line 10 still names `workflows/batch.js` as live.
- `adapters/langgraph/adr/0012-...md` line 27 still says "the template of an operation is batch.js's text".

Every agent that reads these decisions is told about a driver that no longer exists. Fix: write a design-decision that supersedes 0177 (`shop work decision ...`), saying a batch is run by the graph runner alone. Do this between batches, since decisions are not hand-edited. Supersede the two adapter decisions the same way.

### f2 Minor observation: the tests of carrying a batch on after a stopped graph run are deleted with nothing in their place
- item: i1630
- where: -
`tests/scripts/test_batches_run_carried_on.py` (298 lines) is deleted, along with `test_a_run_killed_at_a_mend_is_carried_on` in `tests/scripts/test_batches_run_mend.py`. They stopped the compiled graph at every bound node (refused, broken, killed and failed) and checked that the batch was then carried to `awaiting-merge`, or to abandoned, through advance.

The item does not name this file among its removals, but its subject is advance's carrying on, which this item retires, so removing it is consistent. Still, no test now checks that a new `work batch run --graph-runner` takes over after a graph run stops part-way and finishes the batch.

What I checked: r417's takeover of a lost driving run is still covered by `tests/scenarios/batches_handlers_driving.py` and `tests/scripts/test_batch_driving.py`. Recovery after the graph stops at each node is no longer tested. A follow-up item could add that recovery test against the graph runner.

### f3 Minor observation: the change is over the review size limit
- item: i1630
- where: -
`## Size` gives 44 files, +326 -3365, against a limit of 1000 changed lines. Nearly all of it is i1630's deletions: `batch_advance.py`, `workflows/batch.js`, the `batches_handlers_advance*`, `_driven*` and `_agent_models` handlers, `test_batch_workflow.py`, `test_batches_run_carried_on.py`, and the retired scenarios in `features/batches.feature` and `grammar/corpus/spec/batches.md`. The code added, mostly `batch_run.py` at 69 lines and the brief's new run section, is small.
