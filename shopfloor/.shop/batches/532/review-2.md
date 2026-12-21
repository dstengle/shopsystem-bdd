---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-532/review-2
kind: review
batch: batch-532
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/579
head: 1db1a74568cc1aff1eed23a2a64107085475f5a7
range: 5089de804e813d271fcadc16f772525de2d9b84d..1db1a74568cc1aff1eed23a2a64107085475f5a7
result: clean
---

# batch-532 review 2

## Verdict

The fix settles f1. The finish and the submit now name the violated rule before the generator's own failure. One observation, nothing to fix now.

## Findings

### f6 Minor observation: a generator's failure is left out of the refusal when another check refuses
- item: b893
- where: shopfloor/plugin/scripts/batch_tasks.py:252
The risk I checked was whether the generator's failure can be lost. It can. `finishing` holds the `Unwritten` refusal, and `_done` raises it only after `checked` returns. When `batch_finish.held` refuses, `checked` raises first and the generator's failure is never said.

An example is a task whose own generator is broken in itself. Its features stay as the base's generator wrote them, so a test, or `v_s3` for a line only the new grammar parses, can refuse the finish. The refusal then names that symptom and not the generator that caused it. At a submit, `batch_violations.check` in the `except` of `batch_review.py` hides it in the same way.

I read this in the code and did not run it. No requirement line asks for the generator's failure to be named, and the rule and its reason are the ones r526, r504 and r37 want, so it does not hold the merge. A later change could add the generator's failure to the refusal's text and leave its reason as it is.

## Earlier findings
- f1: fixed
