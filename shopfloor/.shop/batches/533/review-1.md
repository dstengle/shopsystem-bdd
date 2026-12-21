---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-533/review-1
kind: review
batch: batch-533
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/581
head: 751e77d7c4cb55248d537279df839d79c7e18f4e
range: bfbf5eccd2f3dcfcfac601b28fb5c7d576e0223d..751e77d7c4cb55248d537279df839d79c7e18f4e
result: clean
---

# batch-533 review 1

## Verdict

The batch builds the lines of i1807 and b1198 and the chore of i1827. Nothing needs fixing before the merge; there are three minor observations.

## Findings

### f1 Minor observation: the change is over the size limit
- item: -
- where: -
The brief's Size section gives 56 files, +1421 -113, which is 1534 changed lines against a limit of 1500. b1198 makes most of it: `check_results.py`, its scenario handlers, its script tests, and the edits to `batch_failures.py`, `work_items.py`, `features` and `model_decisions.py`. i1807 is second, with the logical form, the step generation and their handlers. i1827 is small.

### f2 Minor observation: a test that fails in the whole run and passes alone gets no check result
- item: b1198
- where: shopfloor/plugin/scripts/batch_failures.py:101
Only the whole run of a submit keeps verdicts (`submit and not args`). A submit may still succeed when a test fails in the whole run and then passes in the run alone (`batch_rerun.tried_alone`, called from `tests_pass`). That second run has `args`, so its pass is not kept, and the whole run lists the test as unpassed. Read literally, reviews#r43 covers this test too: a test run of the batch selects it with the verdict `passed`. I found this by reading `watched`, `tests_pass` and `batch_rerun.ran`; I did not reproduce it.

The effect is safe. `shop spec decisions --check` runs such a test again, so no wrong verdict is given and only the saving is lost. Either add the ids that passed alone to the kept result, or say in the docstring that they are left out on purpose.

### f3 Minor observation: a handler comment and two entries describe a feature that has since been rewritten
- item: i1807
- where: shopfloor/tests/scenarios/applying_handlers_values.py:18
The comment says `m6` and `m7` name the two model values "in the feature as it is until the batch's submit writes it again". The submit has now written it: in `features/applying.feature`, the r80 scenario names the values `m9` and `m10`, and `m6` and `m7` are member lines. The `m6` and `m7` entries of `KEPT` are therefore unused, and the comment is no longer true. Remove both in a later change.
