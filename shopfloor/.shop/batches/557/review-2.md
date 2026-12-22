---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-557/review-2
kind: review
batch: batch-557
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/611
head: 9d34b7bff7eec8ee54a0100abd9c6fa492eaedcf
range: e132ddf29c0f820545ebcf73129fb30565a683fa..9d34b7bff7eec8ee54a0100abd9c6fa492eaedcf
result: clean
---

# batch-557 review 2

## Verdict

The fix closes f1: `decision_write.write` now holds the context's lock of writes from before it reads the ids and the number until after the commit, and no new finding holds the merge. This is from reading the code; I ran nothing, and no run in the brief covers the new test.

## Findings

None.

## Earlier findings
- f1: fixed
