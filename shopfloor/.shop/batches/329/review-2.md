---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-329/review-2
kind: review
batch: batch-329
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/350
head: 73f619f031fc4467798c81f8496dbf47b1f487b6
range: e1292d2adedacfb3e586252849bdb5106a33921f..73f619f031fc4467798c81f8496dbf47b1f487b6
result: fix-now
---

# batch-329 review 2

## Verdict

The fix for f1 is correct: `tasks_of` returns every task whose item has a broken scenario, and r344 now repairs every task of each of those items. The new test covers two items whose scenarios both break. One finding to fix: the commit makes `tools check` fail at Head, while it passed at the base.

## Findings

### f4 Important fix now: the fix makes `tools check` fail on vulture's unused `key`
- item: i1367
- where: shopfloor/tests/scripts/test_batch_route_review.py:41
`## Runs` gives `tools check --base dd07ef2…` as `Outcome: failed (base: passed)`. Its vulture section shows why:
```
tests/scripts/test_batch_route_review.py:41: unused variable 'key' (100% confidence)
tests/scripts/test_batch_route_review.py:54: unused variable 'key' (100% confidence)
tests/scripts/test_batch_route_review.py:75: unused variable 'key' (100% confidence)
tests/scripts/test_batch_route_review.py:79: unused variable 'key' (100% confidence)
```
Commit b18094f96 adds only a test at the end of this file (lines 99-112), so it did not write the flagged lambdas, `lambda root, key: {...}` at lines 41, 54, 75 and 79. But by changing the file it brings the file into the check's scope, and the batch cannot merge while the check fails. Fix: rename the unused parameter in those four lambdas to `_key`, and keep the stub signatures as they are so `batch_refusals.kept` is still replaced with the same arity. Then check that `tools check` passes.

## Earlier findings
- f1: fixed
