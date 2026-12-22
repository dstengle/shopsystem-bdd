---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-550/review-2
kind: review
batch: batch-550
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/602
head: 9753aa63bcff751feecb2095897e74ac6e015688
range: 2ef7514535c75ca449f5befa90b53f9db0472bf0..9753aa63bcff751feecb2095897e74ac6e015688
result: clean
---

# batch-550 review 2

## Verdict

The fix for f1 is right and changes nothing else: an item whose origin is itself now has that origin in its chain, and every other chain ends where it did before. There are no new findings. The brief's runs do not include `test_backlog_origin.py`, so I checked the new case by reading the code, not from a test result.

## Findings

None.

## Earlier findings
- f1: fixed
