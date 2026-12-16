---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/an-item-goes-from-idea-through-refinement-and-shaping-and-is-built-only-once-the-person-has-given-it-the-go-ahead
kind: design-decision
summary: "An idea is refined with the person until a cold reader could write its lines, then shaped by an agent alone into passing lines; a ready item is built only under a product feature the person marked for implementation, or by its own go-ahead, a batch's review findings always."
date: 2026-12-15
status: superseded
tier: judgement
source: [quote-340, quote-341, quote-342]
---

# 0213. An item goes from idea through refinement and shaping, and is built only once the person has given it the go-ahead

## Context

The person asked what triggers the move from idea to shaping and from ready to building, as the system is introduced to other people (quote-340, quote-341); shaping was an unclear word overlapping brainstorming. Batch start built every ready item, started epics first; the person said epics are too large and long running to start as a go-ahead (quote-342) and chose the product feature as the unit (2026-12-15).

## Decision

Three steps. (1) Idea: what was said, kept as said in the same turn, a one-liner allowed. (2) Refinement: the context the person holds is brought into the item, by a brainstorming, a question or nothing; it begins when the item comes up by priority, and it ends when the item passes the cold-reader test: one who never saw the conversation could write its lines from the item and the spec alone, with no question to the person. The item is then refined. (3) Shaping: an agent translates the refined item into lines that pass the readiness bar, adding no information of its own; a question to the person during shaping sends the item back to refinement with the question on it, never leaves it shaped with a question. Shaping is automated; what to prepare next goes by priority and refined state, and the ideas of priority go through refinement with the person. Go-ahead: a ready item is built only when the product feature it moves forward is marked for implementation by the person; a finding or a bug takes the feature of the item it came from; an item that moves no product feature forward is built on its own go-ahead from the person; a batch's own review findings always go through. Starting an epic is no go-ahead to build: an epic is too large and long running to give granular control.

## Alternatives

The started epic as the go-ahead: rejected, too coarse (quote-342). A slice of an epic: a new thing to name and manage. A go-ahead per item for all work: the most asking.
