---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-350/review-2
kind: review
batch: batch-350
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/371
head: a6b76d0f685946af0f59f8fbb76dff53f4a00a35
range: 1cac224ccd8ed75bb56e14674eb7943caf86cf92..a6b76d0f685946af0f59f8fbb76dff53f4a00a35
result: clean
---

# batch-350 review 2

## Verdict

The fix builds items#r133 as written. `unoffered` now refuses whenever the item's model lines add an operation that the domain model did not hold and that the item neither tables nor withholds, whatever the CLI contract holds and whether or not there is one. A new test covers three cases: no contract, a contract that already tables the operation, and a contract that lists it under `[unexposed]`. The code map row and the docstring now match the code. The readiness test and the tutorial give their items `--withhold` and `--expose`, which is what the earlier finding asked for. All runs passed at `Head:` and at the base.

## Findings

None.

## Earlier findings
- f1: fixed
