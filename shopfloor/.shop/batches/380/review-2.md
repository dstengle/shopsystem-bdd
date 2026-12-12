---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-380/review-2
kind: review
batch: batch-380
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/401
head: ac44b41390488d9977ff85fdd44795aafd763e0d
range: a625479901b0dfbefa383daed461fda707425195..ac44b41390488d9977ff85fdd44795aafd763e0d
result: clean
---

# batch-380 review 2

## Verdict

The fix resolves f1. An "is not" on a closed list is now split into one state for each value left, and each state must be met. I read the code and ran nothing. One cosmetic finding, nothing to fix before the merge.

## Findings

### f4 Minor drop: the module docstring's edited line is not wrapped
- item: i1522
- where: shopfloor/plugin/scripts/spec_solve_cover.py:5
The fix added a clause to line 5 of the docstring without rewrapping it, so that line runs well past the roughly 120 columns the rest of the file keeps to. The code map's row for this file also still names only the `or` boxes as the source of a line's states. It is true but leaves out the new split. Neither changes behaviour, and ruff passes. Fix, if the file is touched again: rewrap the paragraph and add the split to the row.

## Earlier findings
- f1: fixed
