---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-247/review-1
kind: review
batch: batch-247
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/269
head: 9b52164c3e31a2ba2dd4682506b03280551536f9
range: 1f81920b01d126ddd34357e24a935810f6dcceae..9b52164c3e31a2ba2dd4682506b03280551536f9
result: fix-now
---

# batch-247 review 1

## Verdict

The batch builds all three items: b1107 (directives r11 to r13), b1108 (the reviewing-directives chore) and b737 (scenarios r50). One finding to fix: the batch broke the `tools check` run.

## Findings

### f1 Important fix now: ruff ISC004 fails `tools check` in the new hook-output assertion
- item: b1107
- where: tests/scripts/test_directive.py:112
At `Head:`, `python3 plugin/scripts/tools check --base 1f81920b0` gives `failed`. At the base it gave `passed`. Ruff gives the reason:
```
tests/scripts/test_directive.py:112:53: ISC004 Unparenthesized implicit string concatenation in collection
```
The cause is the line b1107 added to the expected list in `test_the_hook_prints_the_live_directives_under_its_line`:
```
"1 directive is live: tell the person this number in your first "
"reply."], done.stdout
```
These are two string literals joined without parentheses inside a list. This is the batch's own regression in a check that passed at the base, so it holds the merge. Fix: put the two literals in parentheses or write them as one literal, then run `tools check` again until it passes.
