---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/the-person-decides-a-slice-s-entry-use-case-and-any-design-that-adds-a-major-external-dependency-the-rest-of-a-run-is-delegated
kind: design-decision
summary: "A slice's entry use case's behaviour is the person's by default (refined with them up front, then delegated); a context's technical design is delegated unless it adds a major external dependency, which is put to them; the use cases contexts negotiate are never theirs."
date: 2026-12-17
status: accepted
tier: judgement
---

# 0220. The person decides a slice's entry use case and any design that adds a major external dependency; the rest of a run is delegated

## Decision

A slice's entry use case, the command or query its job's actor uses, is where the job's external behaviour is made, so its behaviour is the person's call by default: a slice run is involved unless the person delegates it, and the person may refine the entry use case's requirements up front and then delegate the run (quote-402, quote-403). A job statement alone is not enough to run on while little of the system is defined; as the system matures, delegating the entry use case by default may follow, by a later decision (quote-403). Use cases the contexts negotiate between themselves are internal contracts and never put to the person; a change they force on the entry use case's behaviour comes back to the person (quote-404). A bounded context's technical design is delegated, made and kept as a design-decision with its reasons and shown to the person, unless it adds a major external dependency, which is put to the person; an external dependency is reached through an adapter, so it can be switched (quote-405). Refines decision 0219's involved and delegated runs.
