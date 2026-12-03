---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/plans-carry-intent-not-code
kind: design-decision
summary: "A plan says which scenarios go green, why they are red today and what was decided; it contains no code, file contents or diffs."
date: 2026-09-27
status: superseded
source: [decision-argument/2026-09-22-bdd-workflow-design]
by: "0.6.0 (0b18857)"
---

# 0005. Plans give intent, not code

## Decision

The planner plans and the implementer implements. A task gives the scenarios or check, why each is red today, where the change lands, the decisions the spec left open, reusable steps and fixtures, and verification commands with counts from the tags. No code blocks, file contents, diffs or step-definition bodies.

## Context

Plans that contained code made red a performance: the implementer pasted what had gone green elsewhere and hand-backs stopped happening.

## Alternatives

superpowers:writing-plans' own template, which shows code in every step.

## Consequences

Under the pull model the work-item, filled in stages, takes the task's place; the rule applies to the item.
