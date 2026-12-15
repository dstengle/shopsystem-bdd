---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-421/review-2
kind: review
batch: batch-421
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/441
head: 93c805e861637c44db497f2fb16ccb9e8a8ef030
range: 6509d1a033d6a845742475314cae5e84ac19b751..93c805e861637c44db497f2fb16ccb9e8a8ef030
result: clean
---

# batch-421 review 2

## Verdict

The fix commit fixes f1. A requirement page's "Brought by" now gives `item.shown`, and so does the tooltip on a code page. The r72 scenario now opens `kitchen#r2` and checks its HTML as well as its JSON. A new unit test checks that the code page's tooltip uses the plain title and drops the long one. All runs pass at `Head:` as they did at the base. I found nothing new.

## Findings

None.

## Earlier findings
- f1: fixed
