---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-558/review-2
kind: review
batch: batch-558
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/612
head: 5790ebccff958d8a7535f2760803f3db09dfb91e
range: bd25eb00e00eda54922236acdc398139d7d3105f..5790ebccff958d8a7535f2760803f3db09dfb91e
result: clean
---

# batch-558 review 2

## Verdict

The fix settles f1. A word before an apostrophe is now a context name only when the shop file lists it, and the batch is otherwise read as named alone. The slash form of an unlisted name still has no label. No new finding.

## Findings

None.

## Earlier findings
- f1: fixed
