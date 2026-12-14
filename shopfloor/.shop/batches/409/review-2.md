---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-409/review-2
kind: review
batch: batch-409
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/429
head: 8e062c5278f914a7fa1a43b3b51a83602ad48638
range: cb0349af995d678f13be2e233da4add18f17dab1..8e062c5278f914a7fa1a43b3b51a83602ad48638
result: clean
---

# batch-409 review 2

## Verdict

The fix is right: a retired capability owns no derived requirement's scenario, so the live capability of its service holds them and the retired one's feature is not written. The new test covers both effects. The existing test keeps its assertions, and the range leaves `plugin/grammar/rules.md` unchanged. No new findings.

## Findings

None.

## Earlier findings
- f1: fixed
