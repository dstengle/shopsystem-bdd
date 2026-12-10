---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-326/review-2
kind: review
batch: batch-326
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/347
head: 6e5b284ee3f3c9398866a911b952d297522a0d07
range: 4c830c26ce7efc2cd46ea5240a368e78181c811f..6e5b284ee3f3c9398866a911b952d297522a0d07
result: clean
---

# batch-326 review 2

## Verdict

Commit 34ecd60e3 fixes f1. The scenarios of all seven lines now go through `work batch route`. Each Then reads the route's request or end, and checks that the request's `lines` hold exactly the scenario's own line:

- r284 and r285 in `batches_handlers_driven_brief.py`, from `batches.submit` and `batches.brief`.
- r311 in `batches_handlers_driven_conflict.py`, a refused submit.
- r267, r269 and r312 in `batches_handlers_driven_review.py` and `batches_handlers_driven_fans.py`.
- r287 in `batches_handlers_run_exit.py`. It reads `ends` as done with no requests, and checks against `route --lines` that r287 is the only exit of `reviews.conclude`/`done`.

The Thens read the fields that `batch_route_review.py`'s requests carry: `change`, `review`, `review finding`, `item`, `branch` and `file`. In the feature file each of the three scenarios that pick their line from tags has a single `g` tag (`batches.feature:2090`, `:2097`, `:2537`). No assertion was loosened:

- Where a Then used to read the advance step's `merge branch`, it now checks that branch on the plan's task row, and checks it again on each repair request.
- The checks on how `batch.js` dispatches each request are kept.

The code-map rows of the five moved scenario modules were updated. All runs passed, the same as at the base. The size is well under the limit.

## Findings

None.

## Earlier findings
- f1: fixed
