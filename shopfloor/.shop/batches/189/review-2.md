---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-189/review-2
kind: review
batch: batch-189
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/210
head: 2917c63a1212348e9094e890b1883887e58be870
range: ec4495db71ea7b17605d263e6aeaeb9ed5d14e65..2917c63a1212348e9094e890b1883887e58be870
result: clean
---

# batch-189 review 2

## Verdict

The fix closes f1. Both stored forms of an earlier release (a new capability's old field, with or without `kind: port`, and the old retirement bullet) are read through `upgrades.module_field`. Only `module` is written back. The fix's tests read each old form and check the rewrite. The net change to the specification rebuild and to `grammar/rules.md` is none. No suite run is among the brief's runs, so the tests were read, not run.

## Findings

None.

## Earlier findings
- f1: fixed
