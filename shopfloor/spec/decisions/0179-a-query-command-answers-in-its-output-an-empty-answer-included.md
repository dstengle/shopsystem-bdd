---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/a-query-command-answers-in-its-output-an-empty-answer-included
kind: design-decision
summary: "A query command answers in its output; an empty answer is an answer, and --json prints the whole result as one JSON object."
date: 2026-12-06
status: accepted
tier: judgement
audience: any code
supersedes: [design-decision/missingmass.io/shopsystem/shopsystem-bdd/query-commands-answer-in-their-output]
by: "the session, before b3's batch, at the person's directive-24 (quote-187)"
---

# 0179. A query command answers in its output, an empty answer included

## Context

b3 makes every command exit 0 but on a crash (decision 0156); 0058's exit clauses no longer hold.

## Decision

A Behaviour line, and the scenario that formulates it, never names an exit code. A query command answers in its output: a query that finds nothing prints an empty result, and one that cannot answer (a missing map, a missing tool, an argument it cannot read) says so in its outcome. Where --json is given, a query command prints its whole result as one JSON object, and without it prints text, so the skills that read the text keep working. The keys of the JSON object are Implementation. Exits are decision 0156's.
