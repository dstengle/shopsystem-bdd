---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/the-domain-model-holds-structural-rules-and-requirements-hold-domain-rules
kind: design-decision
summary: "What a thing refers to, how many, of what form and which status may follow which are declared in the domain model as its schema; a rule that needs a sentence stays a requirement."
date: 2026-12-14
status: accepted
tier: judgement
source: [quote-321]
---

# 0207. The domain model holds structural rules, and requirements hold domain rules

## Context

The domain model holds no rules today, so one structural rule is repeated as a refusal for each operation that could break it. On paper, 20 of the 22 invariants drafted for the product are structure, and declaring them takes its 89 requirements to about 38.

## Decision

The domain model declares structural rules, as much of them as it can: references, counts, forms and status changes. A rule that those four do not say completely is a domain rule and stays a written invariant. The model is the one statement of a structural rule; its sentence in the grammar is generated from the model when the person wants to read it, and is never kept as a second statement. A requirement that says a structural rule is retired only once the declaration is enforced and tests generated from it run.

## Alternatives

Every rule a requirement line, each stated once as an invariant: about 63 requirements for the product in place of 38, with the domain rules still lost among the structural ones.
