---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/an-epic-flows-only-once-the-person-starts-it-a-draft-epic-groups-ideas-a-started-epic-s-items-flow-to-delivery-without-asking
kind: design-decision
summary: "An epic, a goal with a finish stated by the person, is a draft that groups ideas and may be partly specified until the person starts it; an item of a started epic is shaped, readied, batched and delivered without the session asking, and the system adds to an epic what it finds delivering it but opens or starts no epic of its own."
date: 2026-12-06
status: accepted
tier: judgement
supersedes: [design-decision/missingmass.io/shopsystem/shopsystem-bdd/the-person-states-an-epic-and-the-system-follows-it-an-item-of-an-open-epic-flows-to-delivery-without-asking]
source: [quote-197, quote-198, quote-199, quote-200, quote-201]
---

# 0185. An epic flows only once the person starts it: a draft epic groups ideas, a started epic's items flow to delivery without asking

## Context

Decision 0184 made being in an open epic the go-ahead. The person (quote-201): an epic needs some form of go-ahead; an epic may be only partially specified and not ready to start work, and without it ideas cannot be grouped without looking as if they are ready to go. The rest of 0184 stands: ideas are just ideas until selected (quote-197); if everything waits for the human the flow won't work (quote-199); epics come from conversations with the person, grounded by a core set of items (quote-200).

## Decision

An epic is a goal with a finish that the person states in conversation with a session, which ends with the epic and the core set of items that ground it. An epic is a draft when stated: it groups ideas and may be partly specified, and its items do not flow. Only the person starts an epic; an item of a started epic is shaped, readied, batched and delivered without the session asking, and the person is asked only for a choice between real alternatives that changes what is built, or a sign the goal is wrong. An epic is closed when its goal is met or it is given up. A finding made delivering a started epic's item (a bug, a review finding, a follow-up) joins that epic; the system opens and starts no epic of its own. An idea outside every started epic stays an idea until the person places it in one or asks for it. The commitment is the epic's: no item status is added for it. An epic is broken down widely but delivered in vertical slices, foundations first, ports simple and adapters minimal until needs grow, and its remaining items are read again after each slice merges.

## Alternatives

Being in an open epic as the go-ahead (0184): grouping ideas would make them look ready to go. A commitment status on each item that only the person sets: the person decides item by item, which is what makes the flow wait.
