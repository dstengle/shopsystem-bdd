---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/the-word-program-is-retired-for-a-compiled-graph-a-graph-is-run-by-the-graph-runner-realised-by-the-langgraph-adapter
kind: design-decision
summary: "No line, item, code name or document calls a compiled graph or its run a program: the model says a graph, a run and the graph runner, and how a run is realised is the LangGraph adapter's (its target, its runtime); new text uses these words and the spec_program code is renamed by i1348."
date: 2026-12-09
status: accepted
tier: judgement
audience: any code
---

# 0192. The word program is retired for a compiled graph: a graph is run by the graph runner, realised by the LangGraph adapter

## Context

i1318 and decision 0189 took program out of the graphs capability's lines, but item titles, code names, code-map rows and session talk kept it. The person asked how the term program is going to be fixed; batch-315's review (f5, f7) found new text still using it and no decision in force retiring it.

## Decision

A compiled execution graph is a graph, its execution is a run, and the port that runs it is the graph runner (decision 0189); the LangGraph adapter realises the graph runner, and its own parts are named as the adapter's (the langgraph target, the adapter's runtime). The word program is not used for any of them in a requirement line, an item, a code or test file name, a code-map row or a document. A review raises a new use of it as a finding. Code already named for it (plugin/scripts/spec_program*.py and their tests) is renamed by i1348; a decision record is never edited, so older decisions keep the word.

## Alternatives

Keep program as the LangGraph adapter's own word for what its target writes: rejected, it leaks back into items and talk about the port, as it did; the adapter's parts have names of their own.
