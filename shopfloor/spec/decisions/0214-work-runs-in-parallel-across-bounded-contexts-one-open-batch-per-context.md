---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/work-runs-in-parallel-across-bounded-contexts-one-open-batch-per-context
kind: design-decision
summary: "More work runs at once by splitting the shop into more bounded contexts, each with its own batch, never by opening several batches in one context."
date: 2026-12-16
status: accepted
tier: judgement
source: [quote-355]
---

# 0214. Work runs in parallel across bounded contexts, one open batch per context

## Context

Asked how to scale to several batches in one shop (2026-12-16), the person answered that parallel work within the same context may take far more effort than it is worth and to focus on more contexts (quote-355). Batch start lays and renumbers lines on the spec and every batch merges to main, so two batches of one context would contend for ids and capability files.

## Decision

A context keeps one open batch at a time. Parallel work is gained by founding more bounded contexts, each building its own batch beside the others, and by batches of several items, whose tasks already build side by side. Several open batches in one context, with ids and capability files reserved between them, is not pursued.

## Alternatives

Several open batches in one context, each reserving the ids and capability files of its items at start: a lock and a merge order across batches, and decision 0198's rule widened; far more effort than the contexts it would stand in for.
