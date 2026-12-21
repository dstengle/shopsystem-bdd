---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-527/review-1
kind: review
batch: batch-527
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/570
head: 4d784b2526676bafca72776e9c907b74f29b0183
range: dd7ac0c09c5780bea5507947e61243b33ee19ec0..4d784b2526676bafca72776e9c907b74f29b0183
result: clean
---

# batch-527 review 1

## Verdict

The batch builds i1797's chore. `_canon` now tells apart functions that read alike by what they say and then by their order among themselves, so no canonical name keeps a function's number. `spec_apply.apply` parses the lines it lays with `spec_prefetch`'s pool, sized by `shared` when several applies run side by side. A state's missing footprints are found by a pool once they are many (`slotted`). `batch_ahead` prepares the states the pick checks side by side, before the pick in `batch_start` and after a merge in `batch_warm`, timed as the new `AHEAD` phase. The pool is now half the processors, at most 16.

The item asks for these tests, and each one is there: two functions that read alike keep a line's parse when a relation is added before them; the apply parses with the pool; the states a pick checks; a failing state stops nothing; and the warming after a merge prepares the states, so the next pick compiles and parses nothing. The pinned pool size in `test_readiness_speed` is updated to the new figures. Every commit touches only the chore's files, apart from the batch's own changelog commit. Every run passed, as it did at the base. The change is 470 lines against a limit of 1500.

Commit 5cedcaf75 replaced the real worker processes in `test_spec_apply` with in-process stand-ins. That test is new in this batch, so no existing test was weakened, and the real pool is still exercised by `test_readiness_speed`. No `fix now` finding.

## Findings

### f1 Minor observation: batch_ahead keeps its own copy of the pick's loop, which can drift from batch_pick
- item: i1797
- where: plugin/scripts/batch_ahead.py:49
The risk: `_likely` copies `batch_pick.pick`'s loop instead of sharing it. That covers the epic order, the go-ahead split, the batch size, the dependency check, the review limit and the stop when a pass adds nothing. It also calls the private `batch_pick._blocked`. I checked it against `batch_pick.pick` and `_tried` (batch_pick.py:105-157), and today they agree. A later change to the pick's order or limits would quietly make `batch_ahead` prepare the wrong states.

That is not wrong, because `batch_ahead` decides nothing, but the opening would go back to its old slowness with no test failing. `test_batch_ahead` pins the states only for today's rules.

The two also differ in renumbering. `prepare` renumbers starting from `taken = {}`, while the pick starts from `_waiting` (the ids of batches awaiting merge). When such a batch exists, the prepared state's requirement ids can differ from the ones the pick lays. I did not verify whether the grammar's sha depends on those ids.

Hardening: have `batch_pick` expose its loop as one function that both callers use, and start `prepare`'s `taken` from `batch_pick._waiting`.

### f2 Minor observation: the code map's row for spec_parse_cache.py does not name the new `slotted`
- item: i1797
- where: plugin/scripts/spec_parse_cache.py:97
The batch adds `spec_parse_cache.slotted`, which says whether the cache holds a text's footprint. Line 76 of `docs/reference/code-map.md` lists that file's functions (`key`, `get`, `put`, `lookup`, `keep`), and the batch left the row unchanged, so it does not name `slotted`. The `spec_prefetch.py` row does name its own `slotted`.

Fix when next editing the map: add `slotted` to the `spec_parse_cache.py` row.

### f3 Minor observation: the lock files of prepared states are never removed
- item: i1797
- where: plugin/scripts/batch_ahead.py:102
`prepare` opens `spec_gf.cache() / (".ahead-" + sha)` as its lock and never removes it. Each state prepared before a pick, and after each merge, leaves one empty file in the grammar cache. These files pile up for as long as the cache lives. They are harmless, but nothing clears them.
