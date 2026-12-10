---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-328/review-2
kind: review
batch: batch-328
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/349
head: a3689c07163336d8dd0883781192b417c44f43fc
range: 372577f087219d5066d744082887062ddeda55b8..a3689c07163336d8dd0883781192b417c44f43fc
result: clean
---

# batch-328 review 2

## Verdict

Commit 843e1bba3 fixes f1. Every way a reply can break the findings form now goes through `_form`, which refuses it with the `reply outside the findings form` reason and names the reply (`file:<rel>`). `batch_reviewed.reviewed` keeps that reason and those names when it wraps the refusal. New tests check the reason in the envelope for eleven kinds of bad reply, and through `reviewed` for a reply with no `## Verdict`. All runs passed. There is nothing new to fix now.

## Findings

### f6 Minor observation: other refusals of parse_findings now carry the unprefixed message as their reason
- item: i1387
- where: plugin/scripts/batch_reviewed.py:82
`reviewed` now passes `reason=refused.reason` for every `Refused` that `parse_findings` raises, not only for form refusals. Some refusals are raised with no explicit reason: a fix now finding naming an item that is not in-batch, an earlier finding named that is not open, and an open finding left unanswered. For these, `plumbing/shop_refused.py:17` sets the inner exception's reason to its own message (`<rel>: ...`). The outer refusal's reason is therefore that inner message, without the `work batch reviewed: <batch>:` prefix its text carries. Before the fix the reason was the whole outer message. No line names these reasons, so this does not hold the merge. To keep the old behaviour, pass the reason only when it is `batch_findings.OUTSIDE`.

## Earlier findings
- f1: fixed
