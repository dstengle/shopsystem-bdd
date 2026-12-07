---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-273/review-2
kind: review
batch: batch-273
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/295
head: 724186dfcfaa5c786f0d264dc6cc379a3dc141ec
range: 6baaced201159608ed00cd9e02876e391799a3ad..724186dfcfaa5c786f0d264dc6cc379a3dc141ec
result: clean
---

# batch-273 review 2

## Verdict

The fix for f1 is correct. The catalogue now reads `item_status` from every backlog file named `i<n>` or `b<n>`, so v_c4 fires for an `i<n>` item that is not delivered. A new test checks this. One small observation; nothing to fix now.

## Findings

### f4 Minor observation: the module docstring still says an entry's items are `b<n>`
- item: b1097
- where: plugin/scripts/model_catalogue.py:6
The module docstring still says `entry_item(E, I)` is made for each item the `Since:` and `Changed:` lines name as "(`b<n>`, an item of the context ...)". Since this batch, `items()` (line 40) reads `i<n>` too, and the `item_status` loop (lines 76-78) reads both id forms. This does not change behaviour; only the description is out of date. Fix: write "`i<n>`, or `b<n>` of the earlier id form" in the docstring, as `items()`'s own docstring already does.

## Earlier findings
- f1: fixed
