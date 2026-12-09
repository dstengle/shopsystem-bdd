---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-312/review-2
kind: review
batch: batch-312
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/334
head: dc58f5e7422fb909a737a22f698e39a9cd62b717
range: af97a9f50397b26eb130b499c52334a7133ba6e6..dc58f5e7422fb909a737a22f698e39a9cd62b717
result: clean
---

# batch-312 review 2

## Verdict

The fix builds i1330 as r290 asks, and a failing suite is now parked at its third refusal in a row. `reason` now removes the run's command from the first line of `batch_tasks.tests_pass`'s refusal and sorts the failed ids. The whole run and the focused rerun of batch_rerun's kept ids therefore give the same reason, in whatever order xdist kept the ids.

I checked one risk: the bracket `(outcome_read.why(done))` might hold test counts, which would still differ between the whole run and the focused run. It does not. `why` gives only the exit and the unread outcome, so it is the same for both runs. The new `tests/scripts/test_batch_refusals.py` covers this with a real pytest suite: one test passes and one fails, and the count reaches `PARK_AT` at the third refusal.

The code map has a row for the new test, and its `batch_refusals.py` row is updated. The size is +48 -3, inside the limit, and every run passed at `Head:` and at the base.

## Findings

None.

## Earlier findings
- f1: fixed
