---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/a-session-merges-a-batch-s-clean-pull-request-itself-a-page-s-change-as-any-other
kind: design-decision
summary: "Once a batch's review leaves it awaiting-merge, the session merges its pull request and records the merge without waiting for the person, whatever the batch changes; behaviour of its own for pages is the person's to give as a directive."
date: 2026-12-20
status: accepted
tier: judgement
supersedes: [design-decision/missingmass.io/shopsystem/shopsystem-bdd/a-session-merges-a-batch-s-clean-pull-request-itself]
source: [quote-421, quote-425]
---

# 0226. A session merges a batch's clean pull request itself, a page's change as any other

## Context

0225 joined the merge rule with a browser look before merging a batch that changes a page, taken from the risk the architect's timing of batches 479-486 named; the person asked that interface changes not be confused with code changes (quote-425). It rests on 0195.

## Decision

A batch whose review leaves it awaiting-merge is merged by the session itself, then work batch merged, measure batch and spec check run, as decision 0195 allows. A batch that changes what a page or screen draws is merged the same way: the merge rule is one rule for every change. A look in a browser before the merge (reviewing-an-interface) is a review step of its own, never a condition of the merge; any different handling of pages is the person's to give as a directive (quote-425).
