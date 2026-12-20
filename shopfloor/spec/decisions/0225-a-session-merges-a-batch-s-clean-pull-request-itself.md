---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/a-session-merges-a-batch-s-clean-pull-request-itself
kind: design-decision
summary: "Once a batch's review leaves it awaiting-merge, the session merges its pull request and records the merge, without waiting for the person; a batch that changes a page has its browser look by the session before the merge."
date: 2026-12-18
status: superseded
tier: judgement
---

# 0225. A session merges a batch's clean pull request itself

## Decision

On the person's word (quote-421, on the architect's timing of batches 479-486, where the wait for the person's merge was 28% of wall time): a batch whose review leaves it awaiting-merge is merged by the session itself, then work batch merged, measure batch and spec check run, as decision 0195 already allows; building-a-batch step 7 says so in place of 'The person merges it'. A batch that changes what a page or screen draws has its look in a real browser (reviewing-an-interface) by the session before the merge, and the session reports what it saw with the merge.
