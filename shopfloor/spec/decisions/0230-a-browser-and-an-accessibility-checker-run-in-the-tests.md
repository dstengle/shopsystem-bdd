---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/a-browser-and-an-accessibility-checker-run-in-the-tests
kind: design-decision
summary: "The tests may drive a browser and an accessibility checker, each behind an adapter; a definite failure stops a batch and an uncertain result becomes a backlog item."
date: 2026-12-21
status: accepted
tier: judgement
source: [quote-436]
by: "the person, 2026-12-21"
---

# 0230. A browser and an accessibility checker run in the tests, behind an adapter, and a definite failure of theirs stops a batch

## Context

Only a machine check stops a batch, a browser check that a place, control or state is there among them (decision 0212), but no browser is in the tests. A major external dependency is the person's to decide (decision 0220). The person said browser and accessibility checks can run in the tests (quote-436).

## Decision

The tests may drive a browser and an accessibility checker. Each stands behind an adapter, so that another can take its place. A definite failure stops a batch as any failed test does; a result the checker itself marks uncertain becomes a backlog item and stops nothing. Decision 0212 holds as before: a persona's or a model's judgement never stops a batch, nor does a comparison of screenshots.

## Alternatives

The browser kept to the review alone, as today: what is drawn is then held by no check that stops a batch.
