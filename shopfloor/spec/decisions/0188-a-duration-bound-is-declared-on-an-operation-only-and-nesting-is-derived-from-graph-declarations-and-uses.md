---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/a-duration-bound-is-declared-on-an-operation-only-and-nesting-is-derived-from-graph-declarations-and-uses
kind: design-decision
summary: "A timing bound attaches to an operation, its contract; which operation runs inside which is derived from graph declarations and uses lists, with no part-of statement, and a stretch of a process that needs a bound becomes an operation with its own graph declaration."
date: 2026-12-09
status: accepted
tier: judgement
source: [quote-245]
---

# 0188. A duration bound is declared on an operation only, and nesting is derived from graph declarations and uses

## Context

Brainstorm of i1299 (report dstengle/shopfloor#6): a check of durations beyond pairs of lines needs to know which process runs inside which. The model already has graph declarations, r23's one-node view of an operation that has one, and uses lists.

## Decision

A duration bound is declared on an operation and is that operation's contract. Nesting is derived from the model, never stated: an operation is inside another when the other's graph holds a node for it (graphs r23) or names it in its uses list (0148). A caller is checked against the operation's bound alone, and the operation's own graph against its bound, so each is checked once and on its own. A stretch of a process that needs a bound (a phase, a loop) is made an operation with its own graph declaration; there is no named region of a graph. Nesting has no cycle.

## Alternatives

A part-of statement in the spec, or a named region of a graph: a second way to say nesting, with its own rules of overlap and bounds of a region.
