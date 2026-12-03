---
id: bounded-context/example.org/acme/checklists
kind: bounded-context
title: checklists
language: codified-2
imports: [request]
---
# checklists

The context of docs/recipes.md's "One verb for several operations": a checklist that holds notes, a note's characters
and its length, and the verbs list and show, each naming two operations told apart by their frames.

## Composition

| module | kind | capabilities |
|---|---|---|
| checklists | core | checklists |
