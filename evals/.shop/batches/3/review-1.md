---
id: review/missingmass.io/shopsystem/evals/batch-3/review-1
kind: review
batch: batch-3
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/458
head: f67a9b13462d39725f2c42e1af8d7809328d1c4a
range: f25b7bd74e2a157a2051264b4a558960e7c3f253..f67a9b13462d39725f2c42e1af8d7809328d1c4a
result: clean
---

# batch-3 review 1

## Verdict

The batch builds i2: the range adds 210 new files, all under the chore's paths (`sample`, `tasks`, `checks`, `evaluations`, `scripts/gh_stub.py`), and nothing else. As the check says, the copy leaves out `checks/test_checks.py` and `checks/test_hard_checks.py`. It removes or weakens no test and changes no `.feature` file. No new Python file is over 300 lines; the longest is 192. The code map covers only `shopfloor/plugin/scripts/` and `shopfloor/tests/`, so these files need no rows in it. There are two observations and nothing to fix.

## Findings

### f1 Minor observation: the change is over the size limit
- item: i2
- where: -
The range changes 210 files, +8319 -0, and the limit is 1000 changed lines. All of it is i2's copy of shopfloor's evals folder. Because it is a verbatim copy that the chore's `diff -r` check confirms, the size does not make it harder to review. Splitting it would gain nothing.

### f2 Minor observation: the decisions check fails at the base and at Head
- item: -
- where: -
`shop spec decisions --check` says `spec/decisions/index.md is not what shop spec decisions writes: run it`. Its outcome is `failed` at Head and `failed` at the base too. This batch did not cause it and changes nothing under `spec/decisions/`. The index should be regenerated with `shop spec decisions` between batches.
