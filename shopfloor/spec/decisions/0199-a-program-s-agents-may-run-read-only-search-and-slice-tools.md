---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/a-program-s-agents-may-run-read-only-search-and-slice-tools
kind: design-decision
summary: "A compiled program's implementer and fixer agents are granted the read-only shell tools grep, sed -n and head beside python3 and git, never one that writes, so a lookup costs no more requests than the usual workflow's."
date: 2026-12-11
status: superseded
tier: judgement
by: "the person and the session, 2026-12-11"
---

# 0199. A program's agents may run read-only search and slice tools

## Context

i1451 pair 1 (2026-12-11): on the same item, i1450, the program's builder took 77 requests and the usual implementer 47, at the same cost per request; cache reads were 2.65 times, the square of the request ratio. The program's builder looked up one thing per call (33 Grep, 17 Read, 31 Bash calls) where the usual implementer, whose shell is not narrowed, made 45 Bash calls that each combined several lookups. The narrow grants of i1419 were set so no denied call recurs and nothing outside the shop and git runs.

## Decision

The allowed tools of a compiled program's agent nodes that build, repair, correct or look at a task (spec/adapters/graph.toml) add Bash(grep:*), Bash(sed -n:*) and Bash(head:*) to Read, Glob, Grep, Edit, Write, Bash(python3:*) and Bash(git:*). No grant is added for a tool that writes, moves or deletes a file, or reaches the network. The agents' tool rules name these three as read-only lookups to combine in one call. The reviewer's tools are unchanged.

## Alternatives

Keep the narrow grants and teach the build prompt to make several Grep and Read calls in one turn: keeps the isolation, but depends on the agent following it and was not measured. Grant Bash without limit as the usual subagent has: matches the usual workflow exactly but drops i1419's isolation.
