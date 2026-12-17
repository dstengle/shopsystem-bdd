---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-470/review-2
kind: review
batch: batch-470
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/508
head: 1179c94742866eb1fc3f1c19b3ccfacd4c413877
range: 43c0c748c102bb6cd6658402781cfb506ce21905..1179c94742866eb1fc3f1c19b3ccfacd4c413877
result: clean
---

# batch-470 review 2

## Verdict

The fix for f1 is correct. `_item_cites` now counts a design-decision id in an item's text as a citation only when it ends at an id boundary (`(?![A-Za-z0-9-])`), so an item that names only a longer id starting with it is no longer counted. `re` is already imported. The new test covers both the longer id and the exact id. Every run passes, as it did at the base. No new findings.

## Findings

None.

## Earlier findings
- f1: fixed
