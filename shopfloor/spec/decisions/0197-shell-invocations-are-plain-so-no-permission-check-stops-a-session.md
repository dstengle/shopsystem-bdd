---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/shell-invocations-are-plain-so-no-permission-check-stops-a-session
kind: design-decision
summary: "A session's shell invocations are plain, one per call where it can be, with no inline variables a scanner cannot read and never cp chained with rm, so no permission check stops execution."
date: 2026-12-11
status: accepted
tier: judgement
source: [quote-47, quote-159]
---

# 0197. Shell invocations are plain so no permission check stops a session

## Context

Promoted from directive-4 (quote-47: No, it is the cp combined with rm that is the problem) and directive-21 (quote-159: Please simplify shell command so that execution does not get stopped for permission checks.), which had stood as a rule of CLAUDE.md only.

## Decision

Each shell invocation a session or an agent runs is plain: one program a call where it can be, no inline variables or substitutions a permission scanner cannot read, and never cp chained with rm. A shop operation that needs several steps is one shop invocation, not a shell chain.
