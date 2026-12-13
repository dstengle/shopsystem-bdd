---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-386/review-2
kind: review
batch: batch-386
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/407
head: 353b95a9cf84283aef49097ec575e4c4ae1a8a7d
range: 32a79b227846bfa28198c666bd9a46d8eea372e6..353b95a9cf84283aef49097ec575e4c4ae1a8a7d
result: clean
---

# batch-386 review 2

## Verdict

The fix builds what f1 asked for, and nothing in the fix's own change is wrong. A joint state whose two While clauses contradict each other is now left out. `contra` needs at least one joint state that can exist, and every such state must break an invariant. I checked this by reading and ran nothing. The runs in the brief are all `passed`, but none of them is the pytest run of the new cases.

## Findings

None.

## Earlier findings
- f1: fixed
