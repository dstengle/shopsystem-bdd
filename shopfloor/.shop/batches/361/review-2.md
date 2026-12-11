---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-361/review-2
kind: review
batch: batch-361
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/382
head: 2d49d28646bd620c38ff2cfae4fc8ec2db83760b
range: 8d736fbbe3bde599192173bc5a0ee84db55bb17b..2d49d28646bd620c38ff2cfae4fc8ec2db83760b
result: clean
---

# batch-361 review 2

## Verdict

The fix closes f1. `GUARD` now defines `QUIET` from the module's own tuple, so the guard on the PATH has every global that `sed_writes` reads. The test now runs the real guard on `--in-place`, which is denied with the "denied" message, and on `-n --posix 2p`, which runs. No new findings.

## Findings

None.

## Earlier findings
- f1: fixed
