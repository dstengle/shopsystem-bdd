---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/a-program-s-agent-choices-are-settled-when-its-graph-is-written
kind: design-decision
summary: "Each agent node of a graph takes its agent, agent model and effort from the settings when the graph is written, which a batch run does once at its start, so the program it runs holds them."
date: 2026-12-17
status: superseded
tier: judgement
supersedes: [design-decision/missingmass.io/shopsystem/shopsystem-bdd/a-program-s-agent-choices-are-run-time-settings-never-compiled-in]
source: [quote-408, quote-409, quote-410]
by: "the person, 2026-12-17"
---

# 0222. A program's agent choices are settled when its graph is written

## Context

Design-decision 0200 had agent choices read from the settings each time a node runs. While i1724 reworded the graph-runner lines, the person (quote-408, quote-409) asked that a node setting have one line that it is loaded properly where the graph is compiled and one that the graph runner runs what it is given, and (quote-410) to do whatever is simplest for now.

## Decision

When the compiler writes a graph, each agent node takes its agent, agent model and effort from the settings, by precedence: a node setting, else its agent role's setting, else the default. They are written into the compiled program, and the graph runner runs each node with what it holds, reading no settings. Each batch run writes its graph once, at its start, so a change of the settings takes effect at the next batch run, with no compile by hand.

## Alternatives

Read the settings each time a node runs (design-decision 0200): a change takes effect within a run, but the graph runner then needs the settings and the program alone does not say what it ran with.
