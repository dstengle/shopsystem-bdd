---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-542/review-2
kind: review
batch: batch-542
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/593
head: 9c1fdd6a6ca11d0ae3887c18a9a6649e9801894b
range: dfbd4a98b26a8491a85bdc09875287c43f47f08e..9c1fdd6a6ca11d0ae3887c18a9a6649e9801894b
result: clean
---

# batch-542 review 2

## Verdict

The fix for f1 is right: the page's test now fails if the grid, its `lg` value or its `xs` value is taken out of `WorkColumns.tsx`, or if the three regions stop sharing one grid parent. The range's net change is that test alone. The specification rebuild commit drops `shop` from `spec/adapters/pages.toml`, but the item's merge after it restores it at the head. No listed run executes the front end's own check (`npm run check`, run by `tests/web/test_front_end.py`), so I judged the new assertions by reading them, not from a passing run.

## Findings

None.

## Earlier findings
- f1: fixed
