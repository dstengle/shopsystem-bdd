---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-216/review-2
kind: review
batch: batch-216
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/237
head: 5f3c4b7307f7d54bd1da840b19398d09208b25f1
range: 22a53526a4a68a56aa24468db554995b8bdd8519..5f3c4b7307f7d54bd1da840b19398d09208b25f1
result: clean
---

# batch-216 review 2

## Verdict

f1 is fixed. Commit 1983078c1 changes the three test lines so they name the index file through the layout resolver, and `tools check` now passes at Head (`== layout ==` reports `clean`). The fix brings in nothing new.

## Findings

None.

## Earlier findings
- f1: fixed
