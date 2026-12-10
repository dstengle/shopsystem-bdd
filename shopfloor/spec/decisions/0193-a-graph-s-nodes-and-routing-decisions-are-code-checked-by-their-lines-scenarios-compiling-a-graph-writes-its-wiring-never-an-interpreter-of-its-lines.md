---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/a-graph-s-nodes-and-routing-decisions-are-code-checked-by-their-lines-scenarios-compiling-a-graph-writes-its-wiring-never-an-interpreter-of-its-lines
kind: design-decision
summary: "A graph node wraps one model action and its routing decisions, each code checked by the scenarios its lines compile to; spec compile writes the graph's wiring (nodes, edges, the outcome each routes on) and no run evaluates a line's logic."
date: 2026-12-10
status: accepted
tier: judgement
supersedes: [design-decision/missingmass.io/shopsystem/shopsystem-bdd/running-an-operation-s-graph-is-a-driven-port-and-how-it-is-run-is-the-langgraph-adapter-spec-s]
---

# 0193. A graph's nodes and routing decisions are code checked by their lines' scenarios; compiling a graph writes its wiring, never an interpreter of its lines

## Context

i1358's simulation met 28 defects in batches.run's compiled graph. Eleven came from the runtime evaluating each transition line's logical form at run time to bind what a node is handed (forwarding, fan-out scopes, witnesses), code no scenario of those lines ever ran against; ten were lines incomplete as a graph, passed because their scenarios run work batch advance, whose batch_next makes up what they leave out. The person (quote-253, quote-254): nodes and edges are code objects, testable like any other code; the graph only orchestrates; a node wraps an action with its decisions on edge routing; this is how LangGraph was expected to be used, and the work got stuck on 'compile the graph'. Logic over collections stays the point of the specification language (r311's every task of the item, a check that every task is done).

## Decision

Running an operation's graph is a driven port of the core, the graph runner, whose lines say in the model's words what a run does (kept from the decision this supersedes). A graph's node wraps one action of the model (an operation: a shop command or a plugin agent) and its routing decisions: which node is requested next on each outcome, reason and precondition, and over which things a fan-out ranges. Each action and each routing decision is code, built in batches like any other code, and checked by the scenarios its requirement lines compile to, logic over collections included. spec compile --target langgraph writes the graph's wiring only: one node an operation calling its action, one conditional edge a node calling its routing decision, a fan-out a Send for each thing the decision returns, a join a routing decision of its own. The run carries the ids the run's request names, and a node reads what it needs through the shop. No run evaluates a line's logical form, and no adapter decides a precondition (decision 0115). A graph's lines are complete as a graph: an outcome with no transition, a join with no line, is a gap the compile reports.

## Alternatives

The compiled source embedding the lines' logical forms and a general runtime that evaluates them (the superseded decision and adapter decision 0001): what was built; its binding cases grow one line shape at a time and no line's scenario checks them (i1358 D1-D8, D16, D18-D20, D28). A routing decision named by its line with its logic left to code: refused, since logic is what the lines say and their scenarios check.
