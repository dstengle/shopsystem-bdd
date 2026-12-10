---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-10-i1358-s-28-defects-in-two-classes-run-time-data-flow-inference-and-the-batches-lines-incomplete-as-a-graph-because-they-were-checked-only-as-advance-s-steps
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-10
---

# i1358's 28 defects in two classes: run-time data-flow inference, and the batches lines incomplete as a graph because they were checked only as advance's steps

This follows the earlier record of 2026-12-10 on i1358's defects so far, which read D1-D21 from the spike clone's commits and found the graph's shape held. The spike's full report (D1-D28) changes that reading: there are two classes, not one.

## The two classes

| Class | Defects | What it is |
|---|---|---|
| Data flow inferred at run time | D1, D2, D4, D5, D6, D7, D8, D16, D18, D19, D28 | the runtime working out what a node is handed, or what a read returns, from a line's logic: the earlier record's finding |
| The lines as a graph's definition | D3, D10, D12, D13, D15, D20, D21, D24, D26, D27 | transitions missing (a submit refused by failing tests, D10; nothing submits after a park, D15; no outcome at an exit, D13; an in-review batch not carried on, D12), or lines that, run as written, loop or do the wrong thing (r289 repairs bad usage, D3; r311 repairs both sides per file, D20; r261 finishes a done task again, D21; r310 tells both holders of one commit to amend it, D27; r310 and review r25 read "cites no item" apart, D24) |
| The shop's commands | D9, D11, D14, D17, D22, D23, D25 | refusals and reads of the shop the graph reaches and the workflow never does in that order (two finishes side by side, D23; another task's merged commit, D22) |

## Why the workflow never met the second class

The batches lines of batches.run (r259-r312) are checked by scenarios whose When runs `shop work batch advance --json` (batches_handlers_driven*, batches_handlers_advance*): each line is checked as one step of batch_next's hand-written poll, never as a transition of a graph run whole. batch_next holds knowledge no line holds: it polls the batch's whole state each time, so after a park it finds the other tasks done and submits (D15); it has r161/r162 for a submit refused by failing tests (D10); it runs one step at a time, so two finishes never race (D23). The lines pass their scenarios because batch_next makes up what they leave out. Compiled into a graph, the lines are the whole definition, and their gaps show.

## Reading, revised

Two things are true at once. The runtime's binding inference is a defect generator (the first class), which a state-centric graph (ids on edges, each node reading the shop, fan-outs from a shop query) removes. And the lines are not yet a complete definition of batches.run: they were written and checked as steps of advance, not as a graph, so a graph from them misses transitions whatever the runtime. Either way on, the second class is line work (new and retired lines in batches), and a graph's lines are checked as a graph, by a run of the compiled graph over the paths (i1360's simulation layers), not only by advance's one-step scenarios.
