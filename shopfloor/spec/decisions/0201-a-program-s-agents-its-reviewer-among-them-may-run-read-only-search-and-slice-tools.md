---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/a-program-s-agents-its-reviewer-among-them-may-run-read-only-search-and-slice-tools
kind: design-decision
summary: "A compiled program's agents, its reviewer too, are granted the read-only shell tools grep, sed -n and head, never one that writes; only its implementer and fixer agents also have python3, git, Edit and Write."
date: 2026-12-12
status: superseded
tier: judgement
supersedes: [design-decision/missingmass.io/shopsystem/shopsystem-bdd/a-program-s-agents-may-run-read-only-search-and-slice-tools]
source: [quote-266]
by: "the session, 2026-12-12, under the person's go-ahead for the night's plan"
---

# 0201. A program's agents, its reviewer among them, may run read-only search and slice tools

## Context

Decision 0199 granted the three lookups to the implementer and fixer nodes and left the reviewer's tools unchanged. In the next paired run (i1451 pair 2, 2026-12-11) the program's reviewer read 14 whole files and cost 0.82 dollars where the usual reviewer read 4 for 0.55: it was the one agent node left without slices.

## Decision

The allowed tools of every agent node of a compiled program (spec/adapters/graph.toml) hold Bash(grep:*), Bash(sed -n:*) and Bash(head:*) beside Read, Glob and Grep, a sed -n that writes refused. The nodes that build, repair, correct or look at a task also hold Edit, Write, Bash(python3:*) and Bash(git:*); the reviewer's node holds none of these four. No grant is added for another tool that writes, moves or deletes a file, or reaches the network. The agents' prompts name the three as read-only lookups to combine in one call. The reviewer the batch workflow dispatches keeps Read, Glob and Grep and no shell.

## Alternatives

Leave the reviewer at Read, Glob and Grep and only tell it to read with offset and limit: no shell at all, but one lookup a call, the cost 0199 removed for the others. Grant it python3 and git as the implementers have: a reviewer could then change what it reviews.
