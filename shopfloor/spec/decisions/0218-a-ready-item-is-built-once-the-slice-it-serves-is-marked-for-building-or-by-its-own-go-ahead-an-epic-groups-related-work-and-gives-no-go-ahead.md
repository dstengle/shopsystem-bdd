---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/a-ready-item-is-built-once-the-slice-it-serves-is-marked-for-building-or-by-its-own-go-ahead-an-epic-groups-related-work-and-gives-no-go-ahead
kind: design-decision
summary: "An idea is refined with the person until a cold reader could write its lines, then shaped by an agent alone into passing lines; a ready item is built once the person marks the slice it serves for building, or by its own go-ahead, a batch's review findings always; an epic groups conceptually related work, may serve several jobs, and gives no go-ahead."
date: 2026-12-16
status: superseded
tier: judgement
supersedes: [design-decision/missingmass.io/shopsystem/shopsystem-bdd/an-item-goes-from-idea-through-refinement-and-shaping-and-is-built-only-once-the-person-has-given-it-the-go-ahead]
source: [quote-385, quote-386, quote-340, quote-341, quote-342]
---

# 0218. A ready item is built once the slice it serves is marked for building, or by its own go-ahead; an epic groups related work and gives no go-ahead

## Context

Decision 0213 made the product feature the unit the person marks for implementation. Decisions 0216 and 0217 retired the product feature: a job has slices spanning bounded contexts, each requiring use cases there, and an item moves forward a use case of its own context. Asked what is marked in its place and how an epic relates to a slice, the person answered (quote-385, quote-386).

## Decision

Three steps, as 0213 had them. (1) Idea: what was said, kept as said in the same turn, a one-liner allowed. (2) Refinement: the context the person holds is brought into the item, by a brainstorming, a question or nothing; it begins when the item comes up by priority and ends when the item passes the cold-reader test (one who never saw the conversation could write its lines from the item and the spec alone); the item is then refined. (3) Shaping: an agent translates the refined item into lines that pass the readiness bar, adding no information of its own; a question to the person during shaping sends the item back to refinement with the question on it. Go-ahead: the slice is what the person marks for building (quote-385); a ready item is built once a slice it serves is marked, in whichever bounded context it is, so one mark lets every context's items of that increment be built; a finding or a bug takes the slice of the item it came from; an item that serves no slice is built on its own go-ahead from the person; a batch's own review findings always go through. An epic is a bounded context's grouping of conceptually related work, broader than a slice: it may serve several jobs and hold items of several slices, and it is kept for that grouping for now (quote-386); starting an epic is no go-ahead.

## Alternatives

The product feature marked (0213): retired with the product feature (decision 0216). The use case marked: a use case may be fleshed out over several slices, so a mark on it would let in work of increments not decided. Each item's own go-ahead only: the most asking. An epic as a context's part of one slice: rejected by the person, an epic is broader (quote-386).
