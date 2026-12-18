---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/a-graph-run-is-handed-a-whole-graph-with-its-agent-choices-settled-when-the-run-starts-never-changed-within-the-run
kind: design-decision
summary: "The agent, agent model and effort of each agent node are settled from the configuration when a graph run starts, by precedence (the node's own setting, else its agent role's, else the configuration's default), and the graph runner is handed the whole graph to run; a change to the graph or to a node's settings applies from one run to the next, never within a run."
date: 2026-12-18
status: accepted
tier: judgement
supersedes: [design-decision/missingmass.io/shopsystem/shopsystem-bdd/a-program-s-agent-choices-are-settled-when-its-graph-is-written]
by: "the person, 2026-12-18"
---

# 0223. A graph run is handed a whole graph with its agent choices settled when the run starts, never changed within the run

## Context

Decision 0200 had each agent node read its agent, model and effort each time it ran. Decision 0222, which superseded it, was written by batch-483's fix agent in answer to a review finding, not by the person. Reshaping i1724 to keep 0200 needed a configuration port the graph runner, itself a port, would ask at every node, which the architecture refuses. Asked who should ask it, the person answered on 2026-12-18: 'It seems like we're doing a lot to dynamically configure nodes at runtime. This is much simpler if we hand the runner an entire graph to execute, yes? We can then change either the graph or nodes run to run, which makes more sense than trying to swap nodes in a single run.'

## Decision

When a graph run starts, the core asks the configuration for each agent node's agent, agent model and effort, the node's own setting, else its agent role's, else the configuration's default, and hands the graph runner the whole graph with them settled. The graph runner runs what it is given and asks nothing. A change to the settings needs no compile by hand and applies at the next run; a run never changes them while it goes on.

## Alternatives

Read them at every node run (0200): a mid-run change nobody needs, and a port the runner would ask; 0222 as written, which settles them in the same place but whose provenance was an agent's.
