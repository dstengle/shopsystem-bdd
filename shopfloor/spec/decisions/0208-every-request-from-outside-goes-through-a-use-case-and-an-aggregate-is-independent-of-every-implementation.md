---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/every-request-from-outside-goes-through-a-use-case-and-an-aggregate-is-independent-of-every-implementation
kind: design-decision
summary: "A use case loads an aggregate through a driven port, asks it to act and saves it; the aggregate knows no port, no storage and no caller."
date: 2026-12-14
status: accepted
tier: judgement
source: [quote-322, quote-323]
---

# 0208. Every request from outside goes through a use case, and an aggregate is independent of every implementation

## Context

Domain operations and application services are to be told apart. Letting an aggregate's operation be offered directly, with no use case, was proposed; but loading and saving an aggregate is already coordination, and something has to do it. In the code today the product's command-line files do it, and an epic writes and commits its own file.

## Decision

Every request that changes something goes through a use case, behind a driving port. The use case loads the aggregates it needs through driven ports, asks them to act, and saves them. An aggregate holds its state, its rules and its domain operations, and knows no port, adapter, storage or caller. A use case depends on ports, which adapters implement, and holds no domain rule. A query changes nothing and reads through driven ports.

## Alternatives

An aggregate's operation offered directly, a use case existing only where several aggregates are coordinated: either the aggregate then knows its storage, or the command line does the use case's work and each further interface repeats it.
