---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/jobs-sit-above-bounded-contexts-and-have-slices-a-bounded-context-s-use-cases-not-product-features-are-what-its-work-moves-forward
kind: design-decision
summary: "The product holds its bounded contexts and its jobs; a job has slices, increments of work that may span contexts; each context offers capabilities through its modules' services, its use cases and queries being its contract, and tracks its work through epics, use cases and items; the product feature is retired."
date: 2026-12-16
status: accepted
tier: judgement
supersedes: [design-decision/missingmass.io/shopsystem/shopsystem-bdd/a-feature-is-something-the-product-can-do-that-a-job-needs, design-decision/missingmass.io/shopsystem/shopsystem-bdd/a-product-feature-names-its-use-cases-and-queries-one-by-one-and-its-progress-is-worked-out-from-the-items-that-move-it-forward]
source: [quote-375, quote-376, quote-377, quote-378, quote-379, quote-380, quote-381]
---

# 0216. Jobs sit above bounded contexts and have slices; a bounded context's use cases, not product features, are what its work moves forward

## Context

Declaring product features for epic-17, epic-18 and messaging's epic-1 met two problems: the product file was held by one context (shopfloor), which messaging could not read, and the person asked whether a bounded context should own its features. Asked to define slice, the person said building shopfloor as a monolithic system was confusing these issues (quote-375), set out the layers (quote-378 to quote-381, quote-376) and found the term feature at odds with the adoption of domain-driven design (quote-377).

## Decision

The product has several bounded contexts and its jobs; jobs sit above contexts. A job has slices: a slice is an increment of work toward the job, and may span bounded contexts. A bounded context has modules whose services offer its capabilities; its use cases (and its queries, their read side) are its contract. The product feature is retired, and the use case takes its place as what a context's work moves forward: an item moves forward a use case of its own context, and a use case may be fleshed out across several slices to satisfy the job that led to it being created or changed, and may serve more than one job. A bounded context tracks its own work through its epics, its use cases and its items. A slice therefore names, for each context it spans, the use cases it creates or changes there; its part in a context is that context's items. An item that moves no use case forward (a skill, a document, a chore) is built on its own go-ahead, as decision 0213 has it.

## Alternatives

Product features owned by the product (decisions 0206, 0209): rejected, the term sits outside domain-driven design's layers and needs a product file every context reads. Product features owned by each bounded context: rejected, a feature is what a use case already is in a context's contract, under another name. A slice confined to one context: rejected, a slice is an increment of a job, and a job sits above contexts (quote-376).
