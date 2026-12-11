---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/no-session-keeps-anything-in-claude-code-s-memory
kind: design-decision
summary: "Nothing is kept in Claude Code's memory: a short-term direction is a directive, a lasting rule a design-decision, work an item, a session's state a handoff."
date: 2026-12-11
status: accepted
tier: judgement
source: [quote-38]
---

# 0196. No session keeps anything in Claude Code's memory

## Context

Promoted from directive-2 (quote-38: Memory MUST NOT BE USED. Claude.md should not be cluttered with ephemera either. There needs to be a way for shorter term directives to be recorded and then reviewed and promoted to backlog items.), which had stood as a rule of CLAUDE.md only.

## Decision

No session writes to Claude Code's memory. A short-term direction the person gives is written as a directive with work directive, shown to every session while live and reviewed by promoting or dropping it; a lasting rule is a design-decision; a stated intention is an item; what a session leaves for the next is a handoff. CLAUDE.md holds no ephemera.
