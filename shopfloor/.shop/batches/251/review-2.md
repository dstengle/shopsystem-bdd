---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-251/review-2
kind: review
batch: batch-251
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/273
head: 5a3ab8602147fd99169a29f2ce8fda86df26b447
range: ae5a580c861fa5f87eab5b0f068921bcd0944f27..5a3ab8602147fd99169a29f2ce8fda86df26b447
result: clean
---

# batch-251 review 2

## Verdict

The fix for f1 is right. `_counted` now uses a bare `return` on its two early paths and no longer has the trailing `return None`. The asserts it makes have not changed. The ruff step of `tools check` passes at Head ("All checks passed!"), and every run passes, as it did at the base. The range's net change is one file, +2 -3. The spec rebuild (5c5a4bf05) takes out the five `Remedy:` lines in `plugin/grammar/rules.md`, and b1170's commit (5a3ab8602) puts the same five lines back, so the rebuild changes nothing in the net diff. Nothing new to fix.

## Findings

None.

## Earlier findings
- f1: fixed
