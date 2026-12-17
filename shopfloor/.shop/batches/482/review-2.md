---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-482/review-2
kind: review
batch: batch-482
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/527
head: 5e530ad306355081e0a90d659b8b4269424238a6
range: 56500665531d98b67620ac644cdb610b424c1d05..5e530ad306355081e0a90d659b8b4269424238a6
result: clean
---

# batch-482 review 2

## Verdict

The fix answers f1 correctly. Under the language's R9, an If line's response replaces a When line's on the same trigger wherever the If line's state holds. So r48 and r49 do not contradict each other, and they leave one find, r50's, from the person's answer. The code's "ask and not tell" behaviour and the Then handler's "not told" assertion are therefore what the lines say. The fix changes only a docstring and a comment, and every run passes. No new findings.

## Findings

None.

## Earlier findings
- f1: fixed
