---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/a-product-feature-names-its-use-cases-and-queries-one-by-one-and-its-progress-is-worked-out-from-the-items-that-move-it-forward
kind: design-decision
summary: "A product feature lists each use case and query it is made of by name, and its progress is counted from the items placed under it, never said by hand."
date: 2026-12-15
status: superseded
tier: judgement
source: [quote-325, quote-326, design-decision/missingmass.io/shopsystem/shopsystem-bdd/a-feature-is-something-the-product-can-do-that-a-job-needs]
---

# 0209. A product feature names its use cases and queries one by one, and its progress is worked out from the items that move it forward

## Context

i1611 left two questions open: whether a feature's use cases are named one by one, and whether its progress is said by the person or worked out from delivered slices. The shop browser's first screens are designed from a job's features with their use cases and queries (quote-325), and show each feature's progress (quote-326). In the spec the element is called product feature, since feature already names the generated file of scenarios.

## Decision

A product feature is declared with its id, the jobs that need it, and each use case and query it is made of, by name, at least one of either; a name may be of another bounded context's, as a feature may cross contexts. An item names the one product feature it moves forward, by being placed under it. A feature's progress is worked out from the items placed under it, those delivered beside all of them, and is never kept as a status the person sets.

## Alternatives

Use cases left unnamed, a feature a title and a job only: a front-end could not be designed from the list, which is the reason to declare features. Progress said by the person in Use-Case 2.0's three steps (its simplest way works, enough to be useful, all of it): a judgement kept by hand drifts from the work; it can be added on top of the counted progress later if the counts mislead.
