---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/operations-and-parameters-are-named-in-the-domain-s-business-words
kind: design-decision
summary: "An operation, a port's operation and a parameter are named in the business words of the domain they act on (a request, a response), never in the words of a mechanism."
date: 2026-12-06
status: accepted
tier: judgement
source: [quote-52, quote-53]
---

# 0182. Operations and parameters are named in the domain's business words

## Context

The person asked that operation and parameter names be in business terms for clarity, and that the words be those most appropriate for interacting with domain business logic, such as request/response (quote-52, quote-53).

## Decision

Every operation, port operation and parameter takes its name from the business words of the domain it acts on, as the glossary gives them: a request, a response, an item, a batch. A mechanism's word (an issue, a file, a command line flag, a transport) names only an adapter's part, behind its port.
