---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-467/review-2
kind: review
batch: batch-467
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/505
head: 397cbf4e1e1a8169de74d04c9985cd9749e45f22
range: 5c5ae0c07470cc4aa4e37bf82a9a81b75c4ebbec..397cbf4e1e1a8169de74d04c9985cd9749e45f22
result: clean
---

# batch-467 review 2

## Verdict

The fix makes `integrate` read the outcome `shop features test` reports instead of its exit code. That closes f1. One observation; nothing to fix now.

## Findings

### f4 Minor observation: a run that collects no scenario is reported as a defect of the item
- item: i1693
- where: plugin/scripts/context_integration.py:40
`_passes` now reads the outcome through `outcome_read.said`. In `features_test.py`, `OUTCOMES` maps pytest's exit 5 (no test collected) to `failed`. So when an item's `-m r<n> or ...` selects no scenario, `integrate` refuses naming `item:<name>`. `context_run._defective` then reports a defect against that item and remedies it, even though no scenario failed. That case is closer to an integration that could not run, which the fix already handles for `broken`.

Reproduction: an item serving the transaction whose requirement ids have no generated scenario in their capability's test. The run exits 5 and prints `outcome: failed`, and the refusal names the item.

I checked `features_test.py:19` and `context_run.py:165-181`. The mapping of exit 5 belongs to `features test`, not to this batch, so this does not hold the merge.

## Earlier findings
- f1: fixed
