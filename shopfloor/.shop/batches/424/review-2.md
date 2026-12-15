---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-424/review-2
kind: review
batch: batch-424
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/444
head: cb7e6f1a5fa7c8e12fab68b96ecf4c11dda36471
range: 64cf6213816db11e9f5bd10b25de047aee613428..cb7e6f1a5fa7c8e12fab68b96ecf4c11dda36471
result: clean
---

# batch-424 review 2

## Verdict

The fix resolves f1. r76 and r79 now name an item as the holder of the mention list, so their readings tie the link back and the page opened to `x1`, the item. The regenerated scenarios name `the item i1`, and the handler opens what each scenario's artifact name identifies, with nothing substituted. One observation: the item file still holds the old wording.

## Findings

### f3 Minor observation: i1582's item file still holds r76 and r79 in their old wording
- item: i1582
- where: -
The fix rewords r76 and r79 in `spec/capabilities/pages.md` and in their readings. The item file `.shop/backlog/i1582.md` (left out of the change) still gives the old lines. At line 26, r76 begins "While a text holds a mention list" and ends "a link back for the text". At line 34, g79 reads "The page of an artifact links each quote that a range or a list of quotes in its text names", and at line 35, r79 reads "While a text holds a mention list … identifies the text". The lines were new in this batch and are not on `main`; `main`'s `spec/capabilities/pages.md` ends its live lines before g76. So rewording them in place breaks no requirements-retired-never-edited rule. But the item now gives lines the capability no longer holds. Anyone tracing r76 or r79 from the item reads the wording f1 found wrong. Fix: bring the item's g76/r76 and g79/r79 into step with the capability, through `work`'s command for item lines.

## Earlier findings
- f1: fixed
