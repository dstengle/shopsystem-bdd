---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/evals-is-a-bounded-context-of-its-own-that-uses-shopfloor-only-through-its-graph-runner-and-run-log
kind: design-decision
summary: "The eval framework (its runs, standard tasks, hidden checks, sample, verdicts and their lines) moves from shopfloor into evals/, which runs graphs only through shopfloor's graph runner and reads their run log, and shopfloor keeps no evaluation of its own."
date: 2026-12-16
status: accepted
tier: judgement
source: [quote-357]
---

# 0215. Evals is a bounded context of its own that uses shopfloor only through its graph runner and run log

## Context

The person asked whether evals should be an independent context and to start with new contexts before breaking up shopfloor (quote-338, quote-339), and on 2026-12-16 named evals as a good one to break out (quote-357), after deciding that parallel work comes from more contexts (decision 0214). Evals has its own words (sample, standard task, arm, attempt, verdict) and its own data, and touches shopfloor only by running a graph and reading its log.

## Decision

evals/ holds the eval framework: the evaluation run, the standard tasks with their hidden checks, the sample product, the units node, review and graph, the report and its verdicts (today measure_evaluation in the plugin), their tests, and the capability evaluations' requirements under evals' own ids. evals runs a graph only through shopfloor's graph runner, the shop program as any user runs it, and reads what a run did only from its run log. Shopfloor retires the evaluations lines and removes evals/, tests/evals and measure_evaluation once evals holds them. epic-4's open items are read again against evals and kept in its backlog.

## Alternatives

Evals kept inside shopfloor as a module: it keeps sharing shopfloor's batches, so it never builds in parallel with it. A fresh redesigned framework in evals with the old one left in shopfloor: two frameworks until the old is retired, and the trial runs of i1527 have nowhere to live.
