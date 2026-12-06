---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-247/review-2
kind: review
batch: batch-247
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/269
head: 932eed9415b36e22bfec57a141e755a9584fcd57
range: 9b52164c3e31a2ba2dd4682506b03280551536f9..932eed9415b36e22bfec57a141e755a9584fcd57
result: clean
---

# batch-247 review 2

## Verdict

The fix closes f1. Commit 5e05a5c03 puts the two joined literals in parentheses. The expected string is unchanged, so the assertion is no weaker. `tools check` now passes at `Head:`, as it did at the base. All the other runs pass. No new findings.

## Findings

None.

## Earlier findings
- f1: fixed
