---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/every-file-path-of-a-context-is-got-from-the-context-s-one-layout-module-and-tools-check-refuses-a-change-that-adds-one-elsewhere
kind: design-decision
summary: "Any code of a context that reads or writes a file gets its path from the layout module or the plugin's home module; tools check refuses a change that adds a hard-coded layout path outside them (b1022)."
date: 2026-12-03
status: superseded
tier: requirement
enforced_by: [code-analysis#r19, code-analysis#r20, code-analysis#r21]
verified_by: [scenario]
supersedes: [design-decision/missingmass.io/shopsystem/shopsystem-bdd/every-file-path-of-a-context-is-got-from-the-context-s-one-layout-module-never-written-in-the-code-that-uses-it]
source: [quote-156]
---

# 0169. Every file path of a context is got from the context's one layout module, and tools check refuses a change that adds one elsewhere

## Context

Decision 0168 held this rule by judgement until b1022 built its check; batch-215 delivered it.

## Decision

In every context, any code that reads, writes or lists a file of the context gets the path from the context's layout module (scripts/plumbing/layout.py), and the plugin's own files from the plugin's home module (scripts/plumbing/plugin_home.py). No other code joins a literal layout folder name onto a root, nor takes a root from the current directory or from __file__; a new path kind is added to the layout module. tools check refuses a change that adds such a path in a Python file under scripts, hooks or tests outside the two modules, reading only the lines the change adds; the paths already in the code are the debt b1023 to b1026 pay.
