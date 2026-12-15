---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/only-a-machine-check-stops-a-batch
kind: design-decision
summary: "A batch is stopped only by a check a machine makes; a stand-in's or reviewer's judgement of usability never stops it, and each task a stand-in fails becomes an item."
date: 2026-12-15
status: accepted
tier: judgement
source: [quote-336]
---

# 0212. Only a machine check stops a batch

## Context

The UI and UX research of 2026-12-13 (i1592) asked what stops a batch that changes the pages. Stand-ins lean towards success, so their passes are weak evidence, while their failures are useful as work to do. The person answered: the stop should come only from a machine check.

## Decision

A batch is stopped only by a check a machine makes: a test, a lint, spec check, a browser check that a place, control or state is there. A stand-in agent playing a user, or any judgement of whether a page is easy or understood, never stops a batch; each task a stand-in fails, and each such finding, becomes a backlog item.

## Alternatives

A stand-in's failed task stops the batch: rejected, its passes and failures are not reliable enough to gate a merge.
