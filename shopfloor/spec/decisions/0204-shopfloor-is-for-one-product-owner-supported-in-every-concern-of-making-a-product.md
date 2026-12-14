---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/shopfloor-is-for-one-product-owner-supported-in-every-concern-of-making-a-product
kind: design-decision
summary: "Shopfloor's user is currently a single person creating products as their product owner; the concerns other roles would take care of are the system's to support them in."
date: 2026-12-14
status: accepted
tier: judgement
source: [quote-305]
---

# 0204. Shopfloor is for one product owner, supported in every concern of making a product

## Context

The work on user experience (epic-17) listed thirteen roles and asked who wears those hats for the people who use shopfloor.

## Decision

Shopfloor is currently for one person, who creates products as their product owner. The work of the other roles of making a product (research, structure, interaction, look, words, accessibility, building, testing) is no user of shopfloor's: the system supports the product owner in each. A requirement is weighed by what it does for that one person.

## Alternatives

Teams of designers and developers, each role a user with its own handovers and tools: not who shopfloor is for now.
