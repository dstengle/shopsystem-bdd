---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/a-feature-is-something-the-product-can-do-that-a-job-needs
kind: design-decision
summary: "A feature is of the product, between a job and its use cases, and may cross bounded contexts; it is completed by slices, which with batches are what is executed."
date: 2026-12-14
status: superseded
tier: judgement
source: [quote-318, quote-319]
---

# 0206. A feature is something the product can do that a job needs, made of one or more use cases

## Context

Feature was used for a unit of work, for one slice and for the generated file of scenarios. The person set apart what a job needs from what is executed.

## Decision

A feature is something the product can do that a job needs, made of one or more use cases, in one bounded context or several. It is not a unit of execution: slices, and then batches, are. A feature may take several slices: a price calculator's tax for one state is a first slice of the feature, not the feature.

## Alternatives

A feature as the work that delivers one slice: rejected by the person, as a feature may take several slices. Feature as the generated file's name alone: people say a product has features and work on features.
