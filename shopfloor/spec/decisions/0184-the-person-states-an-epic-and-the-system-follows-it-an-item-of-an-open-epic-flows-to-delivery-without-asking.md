---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/the-person-states-an-epic-and-the-system-follows-it-an-item-of-an-open-epic-flows-to-delivery-without-asking
kind: design-decision
summary: "An epic, a goal with a finish, is stated by the person in conversation with a session, which ends with the epic and a core set of items; being in an open epic is the go-ahead for an item to be shaped, readied, batched and delivered without the session asking, and the system adds to an epic what it finds delivering it but opens no epic of its own."
date: 2026-12-06
status: superseded
tier: judgement
source: [quote-197, quote-198, quote-199, quote-200]
---

# 0184. The person states an epic, and the system follows it: an item of an open epic flows to delivery without asking

## Context

The person (2026-12-06): ideas are just ideas that may or may not be taken forward; once selected they should work through the system with the human questioned as necessary; if everything waits for the human this won't work. Epics come from conversations like this one, grounded by a core set of items; epics the system created on its own are not seen yet, so the system follows the person's epics. Today the session asks before shaping each idea, and an idea that is rated and noted can sit unshaped indefinitely (b1097).

## Decision

An epic is a goal with a finish that the person states in conversation with a session; the session ends with the epic and the core set of items that ground it. An item of an open epic is shaped, readied, batched and delivered without the session asking; the person is asked only for a choice between real alternatives that changes what is built, or a sign the goal is wrong. A finding made delivering an epic's item (a bug, a review finding, a follow-up) joins that epic; the system opens no epic of its own. An idea outside every epic stays an idea until the person places it in one or asks for it. The commitment is the epic's: no item status is added for it. An epic is broken down widely but delivered in vertical slices, foundations first, ports simple and adapters minimal until needs grow, and its remaining items are read again after each slice merges.

## Alternatives

A commitment status on each item that only the person sets: the person decides item by item, which is what makes the flow wait. The system opening epics from its own findings: not yet seen to produce large chunks of functionality; revisit when it is.
