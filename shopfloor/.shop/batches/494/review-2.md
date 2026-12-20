---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-494/review-2
kind: review
batch: batch-494
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/539
head: 305447e8a25c30be3c0077081381164c25734b4e
range: f9a1678e43d82ab2a8949544cba1030c32b895f4..305447e8a25c30be3c0077081381164c25734b4e
result: clean
---

# batch-494 review 2

## Verdict

The fix closes f1. An owner slot beside a verb that takes no object is now refused, naming the slot, whether it holds a list, `[null]`, an empty list or plain text. The range adds nothing else, and the checks the brief gives all passed. I read the code and the new test and ran neither.

## Findings

None.

## Earlier findings
- f1: fixed
