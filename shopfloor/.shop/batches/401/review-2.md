---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-401/review-2
kind: review
batch: batch-401
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/422
head: 97fc73c2bbcb4036419135d04057d2d036c9e411
range: 1a0cd8f2c1c79d1f43ab7f35f68c24a075947a79..97fc73c2bbcb4036419135d04057d2d036c9e411
result: clean
---

# batch-401 review 2

## Verdict

The fix for f1 is right. An id, a full id and a link in a table are now kept on one line at any length, and a table too wide for the page scrolls in its own box. The tests assert this, the changelog entry says it, and every check in the brief passed. I read this in the code and did not see it in a browser. I found nothing new to fix.

## Findings

None.

## Earlier findings
- f1: fixed
