---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/claude-md-is-edited-only-between-batches
kind: design-decision
summary: "CLAUDE.md is edited between batches, never while a batch is open, so every agent of a batch works under the same CLAUDE.md."
date: 2026-12-11
status: accepted
tier: judgement
source: [quote-100]
---

# 0198. CLAUDE.md is edited only between batches

## Context

Promoted from directive-17 (quote-100: Keep CLAUDE.md edits between batches.), which had stood as a rule of CLAUDE.md only.

## Decision

CLAUDE.md is changed only while no batch is open. A change it needs that comes up during a batch, such as a code-map row for a new concern, waits until the batch has merged or is abandoned.
