---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/a-condition-a-transition-depends-on-is-in-its-line-never-in-an-adapter-s-read-a-review-finding-is-open-or-corrected
kind: design-decision
summary: "A While a transition depends on names the state it needs in the model's words, as a review finding's status, open or corrected, and an adapter reads that state whole, never filtering it to make a line hold."
date: 2026-12-09
status: accepted
tier: judgement
source: [quote-237, quote-238]
---

# 0190. A condition a transition depends on is in its line, never in an adapter's read: a review finding is open or corrected

## Context

In the batch graph's review loop, batches r281 has the driver correct each review finding on the proposed change whose triage is fix now when a review of the batch is concluded. A finding's triage is set once, by the reviewer who raises it, so after a correction and a second review the same finding still holds and would be corrected again on every round. The first answer, recorded on i1285, had the adapter read only the findings still open, as work batch resume lists them: the line said a finding whose triage is fix now, while the adapter quietly meant an open one. The person asked for more explanation of this (quote-237), and it is the same leak as the runtime's words in the graphs lines, in the other direction.

## Decision

A condition a transition depends on is written in its line, and the model has the words for it; an adapter reads the state a line names and never narrows it. A review finding has a status, open or corrected: it is open when raised, an implementer's correction sets it to corrected, the line that corrects a finding reads that it is open and fix now, and the line that ends a run done reads that no open finding to fix now is on the proposed change. The read of findings returns every finding with its status.

## Alternatives

- The adapter reads only the open findings (i1285's first answer): the loop ends, but the line no longer says when a finding is corrected and a second adapter would have to rediscover it. - A correction changes the finding's triage: triage is the reviewer's judgement of what the finding asks, not whether it has been dealt with. - Derive it from a kept change for the finding: a commit citing the finding is not the finding corrected, and the line would read a mechanism of the branch.
