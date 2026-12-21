---
id: capability/example.org/fixture/logic-cluster/supervision
title: Supervision
narrator: the person
group: service
language: codified-2
retired: []
---

# Supervision

## Purpose

The spike's cluster of supervision lines, in grammar 4, for the tests of `model logic` on fixed ids. g11 and g12 say
opposite things of one trigger (L1, each naming the other). g1, g2 and g5-g8 run stages and take initiatives (no
finding). g3 and g4 say one thing twice (L2, and L8 each by the other). g9 sets a status off the transition table
(L3), and g10's pre-state cannot be reached (L4).

## Behaviour

### [r1] `work run` takes the started initiatives
When the person runs `work run`, `work` shall take every initiative whose status is `started`.
Restates: r66@0.29.

### [r2] `work run` starts the waiting stages
When the person runs `work run`, `work` shall start every stage whose status is `waiting`.
Restates: r66@0.29.

### [r3] `work next` starts the waiting stages
When the person runs `work next`, `work` shall start every stage whose status is `waiting`.
Restates: r66@0.29.

### [r4] `work next` starts the waiting stages, said again
When the person runs `work next`, `work` shall start every stage whose status is `waiting`.
Restates: r95@0.29.

### [r5] the stages of an initiative start together
When the person runs `work start` on an initiative, `work` shall start every stage for the initiative.
Restates: r59@0.29.

### [r6] an ended stage leaves a result
When a session ends a stage, `work` shall print the stage.
Restates: r95@0.29.

### [r7] `work take` takes an initiative
When the person runs `work take` on an initiative, `work` shall take the initiative.
Restates: r66@0.29.

### [r8] `work stage` exits successfully
When the person runs `work stage`, `work` shall exit successfully.
Restates: r20@0.29.

### [r9] `work abandon` abandons a proposed initiative
When the person runs `work abandon` on an initiative whose status is `proposed`, `work` shall set the status of the initiative to `abandoned`.

### [r10] a question for a request awaiting its asker
While a request is `awaiting-asker`, when the person runs `work ask`, `work` shall write a question.

### [r11] `work start` starts a proposed initiative
When the person runs `work start` on an initiative whose status is `proposed`, `work` shall set the status of the initiative to `started`.

### [r12] `work start` leaves a proposed initiative as it is
When the person runs `work start` on an initiative whose status is `proposed`, `work` shall not set the status of the initiative to `started`.

## Dropped
