---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-264/review-2
kind: review
batch: batch-264
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/286
head: c28fd3b30d8e64b1e6e4317e9c86eac2bfedaeea
range: 4ef79ac0e505ad82736da0e5672998f5342076c4..c28fd3b30d8e64b1e6e4317e9c86eac2bfedaeea
result: clean
---

# batch-264 review 2

## Verdict

The fix commit 781fb3dcd puts back the 5 s CPU budget, the original docstring and the `cpu_budget.holds`/`limit`/`said` arguments in `test_check_on_the_live_repo_is_fast_and_clean`. Those lines now match the same lines on `main` (lines 243, 249 and 252 there). The range changes nothing else: `change.diff` touches only `tests/scripts/test_features_generate.py`, with +4 -4. Every check in `## Runs` passed at `Head:` and at the base, `features generate --check` included. f1 is fixed and there is nothing new to fix.

## Findings

None.

## Earlier findings
- f1: fixed
