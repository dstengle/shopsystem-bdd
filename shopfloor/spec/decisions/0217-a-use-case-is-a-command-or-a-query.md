---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/a-use-case-is-a-command-or-a-query
kind: design-decision
summary: "A use case is a single, concrete business action or workflow at a bounded context's application boundary that coordinates domain objects and ports to fulfil a user's or a system's goal, and is either a command or a query."
date: 2026-12-16
status: accepted
tier: judgement
source: [quote-383, quote-384]
---

# 0217. A use case is a command or a query

## Context

Decision 0216 made the use case what a context's work moves forward, and wrote the contract as its use cases and, beside them, its queries. The vocabulary defines a use case as carrying out one operation of a driving port that loads an aggregate, asks it for the change and saves it, a command only, and the product feature declared use cases and queries apart. The person defined it (quote-383, quote-384).

## Decision

A use case is a single, concrete business action or workflow, typically exposed at the application boundary, that coordinates domain objects and external ports to fulfil a user's or a system's goal (quote-384). It is either a command, which changes what the context holds, or a query, which reads it (quote-383). A bounded context's contract is its use cases, commands and queries alike; an item moves forward one use case of either kind; a slice requires use cases of either kind across the contexts it spans. Where decision 0216 names use cases and queries side by side, queries are use cases.

## Alternatives

A use case a command only, queries apart (the vocabulary's definition, the product feature's two lists): rejected, a query is as much a goal of a user at the boundary as a command, and work moves it forward the same way.
