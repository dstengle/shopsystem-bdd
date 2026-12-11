---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-346/review-2
kind: review
batch: batch-346
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/367
head: b808fa65abf30ff48e82594752fb69cfbbcf2436
range: 9f6d2339f7e632104d1fd3dc4369bb6a67972455..b808fa65abf30ff48e82594752fb69cfbbcf2436
result: clean
---

# batch-346 review 2

## Verdict

The fix for f1 is correct. Commit a375cae05 puts parentheses around each implicitly concatenated item line in `WORLDS`. The string values are unchanged: r132's split point moved, but the joined text is the same. `tools check` now passes, and it passed at the base too. The rebuild commits 9f5edbf66 and d4f0d8b22 cancel each other out in `plugin/grammar/rules.md`, so the net change is only the fix.

## Findings

None.

## Earlier findings
- f1: fixed
