---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-220/review-2
kind: review
batch: batch-220
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/241
head: 1bd445167a4520548ba46496c419ffa29273b9b4
range: fcec7a99ec9fb5838dfda7390c442364f62c1e39..1bd445167a4520548ba46496c419ffa29273b9b4
result: clean
---

# batch-220 review 2

## Verdict

All three fixes work, and each one only changes how a test builds its paths. The commits now build every path that `tools check` refused from the layout module. The tests still assert the same things, so none is weakened. Every check in `## Runs` passes at Head, including the `== layout ==` section of `tools check`, which now prints `clean`. I found nothing new.

## Findings

None.

## Earlier findings
- f1: fixed
- f2: fixed
- f3: fixed
