---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-478/review-2
kind: review
batch: batch-478
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/521
head: 48912757ce1a3df223ae5e6d48ff65d70d3c1950
range: 710549fa0cd6f92fbea0af9d6a648dec6c7d75bb..48912757ce1a3df223ae5e6d48ff65d70d3c1950
result: clean
---

# batch-478 review 2

## Verdict

The fix renames the stand-in's unused `says` parameter to `_says`, and `tools check --base` now passes with vulture clean. That resolves f1. The rebuild commit 12c067794 takes the `designers.design slice` node out of `spec/adapters/graph.toml`, and the item commit 48912757c puts it back. The net change is just the one line in `tests/scenarios/product_handlers_run.py`, and the node is at line 112 at `Head:`. One risk was that a caller passes `says` by keyword, so the rename would break it. I grepped `plugin/scripts` and `tests` and found no `says=` passed to `report`, so nothing breaks.

## Findings

None.

## Earlier findings
- f1: fixed
