---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-525/review-2
kind: review
batch: batch-525
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/568
head: 50bb3fc94c7b9ae252e235f73af0932ca9906e93
range: 837b697359a668736520b7bb9b47dbf68239ac59..50bb3fc94c7b9ae252e235f73af0932ca9906e93
result: clean
---

# batch-525 review 2

## Verdict

The fix closes f1. A layout or shop file out of its form is now refused by name, with exit 0 and no traceback, and a script test covers it. There is one minor observation and nothing to fix before the merge.

## Findings

### f4 Minor observation: the command's help and its code-map row do not name the refused outcome
- item: i1791
- where: shopfloor/plugin/scripts/features_test.py:107
The fix gives `shop features test` a fourth outcome, `refused`, and updates only `run`'s docstring. Three other texts still give the outcomes as passed, failed or broken: the module docstring, the `HELP` text and the row for `scripts/features_test.py` in `docs/reference/code-map.md`. I read all three in the tree. A caller that reads the help is not told the run can be refused before pytest starts. Nothing behaves wrongly. Fix: add `refused`, for a layout or shop file that cannot be read, to those three texts.

## Earlier findings
- f1: fixed
