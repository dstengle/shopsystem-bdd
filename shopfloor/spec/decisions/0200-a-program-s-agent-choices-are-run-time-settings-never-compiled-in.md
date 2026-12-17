---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/a-program-s-agent-choices-are-run-time-settings-never-compiled-in
kind: design-decision
summary: "Each agent node of a compiled program takes its agent, agent model and effort from the settings at the moment it runs, so tuning them for an experiment needs no new compile."
date: 2026-12-11
status: superseded
tier: judgement
by: "the person, 2026-12-11"
---

# 0200. A program's agent choices are run-time settings, never compiled in

## Context

The person, 2026-12-11, while i1451 measures what a program's batch costs: 'The graph nodes should be able to specify the agent, model and effort. These should be tunable options to be able to run experiments and optimize usage without requiring a recompile of the program.' i1453 had compiled each node's model in from the settings at compile time.

## Decision

The agent, the agent model and the effort an agent node runs with are read from the shop's settings each time the node runs, never written into the compiled program. The graph adapter contract names a node's default agent and agent role; the settings may override any of the three per agent role or per node. Each node run keeps the three it ran with, and a batch's measurement names them.

## Alternatives

Keep the values compiled in and compile again for each experiment: simple, but every change of a knob is a new program, and a run cannot be compared with the one before by its settings alone.
