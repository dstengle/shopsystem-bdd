---
id: capability/missingmass.io/shopsystem/shopsystem-bdd/planning
kind: capability
title: Planning
narrator: the script `work run`, which started the planner
group: guarantees
rests_on: [design-decision/plans-carry-intent-not-code, design-decision/plans-list-the-tests-they-break, design-decision/worker-results-are-files, design-decision/the-file-set-is-the-claim, design-decision/workflow-capabilities-are-guarantees]
language: codified-2
retired: [r1, r2, r3, r4, r5, r6, r7]
---

# Planning

## Purpose
**Retired in plugin 0.31.0** (design-decision/missingmass.io/shopsystem/shopsystem-bdd/the-old-workflow-retired): every requirement of this capability is retired, and the file is kept as the record of its ids and of where its 0.29 lines went.

Turns one researched work-item into a plan an implementer can follow alone: the decisions the spec leaves open,
the tests they break, and the final file set. It is `bdd-planner`, started by `work run` on a `researched`
work-item; it plans from the researcher's notes and gives intent, never code. A walking skeleton
(design-decision/behaviour-lines-are-ears): it grows from what running it shows.

## Terms
- **plan** (noun): the file `plan.md` a planner writes in its stage directory: intent, never code.

## Behaviour

## Implementation, may change
- None: retired in plugin 0.31.0.

## Not yet
- None.

## Dropped
- r1@0.29: retired with planning#r1 in 0.31.0 (the-old-workflow-retired).
- r2@0.29: retired with planning#r2 in 0.31.0 (the-old-workflow-retired).
- r3@0.29: retired with planning#r2 in 0.31.0 (the-old-workflow-retired).
- r4@0.29: retired with planning#r3 in 0.31.0 (the-old-workflow-retired).
- r5@0.29: retired with planning#r4 in 0.31.0 (the-old-workflow-retired).
- r6@0.29: retired with planning#r5 in 0.31.0 (the-old-workflow-retired).
- r7@0.29: retired with planning#r6 in 0.31.0 (the-old-workflow-retired).
- r8@0.29: retired with planning#r7 in 0.31.0 (the-old-workflow-retired).
