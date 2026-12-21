---
id: review/missingmass.io/shopsystem/interfaces/batch-1/review-2
kind: review
batch: batch-1
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/572
head: 9a7dd5a42078aa9b77fd2cce48a6af4748e7854f
range: dcf1090f2ae5496eb73cacd4c7d6c9e417386dda..9a7dd5a42078aa9b77fd2cce48a6af4748e7854f
result: clean
---

# batch-1 review 2

## Verdict

The fix for f1 is right, and nothing new needs fixing. The check now holds only the operations a surface state offers to the domain model, as r4 says, and a new test covers an absent operation that is only concerned. The specification rebuild commit takes the header out of `spec/adapters/cli.toml`, but the merge at the head has it whole, so the range leaves that file unchanged. The one failed run, `shop spec decisions --check`, failed at the base too.

## Findings

None.

## Earlier findings
- f1: fixed
