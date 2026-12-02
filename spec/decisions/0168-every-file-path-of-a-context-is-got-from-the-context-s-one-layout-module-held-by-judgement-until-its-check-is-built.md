---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/every-file-path-of-a-context-is-got-from-the-context-s-one-layout-module-held-by-judgement-until-its-check-is-built
kind: design-decision
summary: "As 0166, held by judgement until b1022 builds the check that enforces it, when a check decision replaces this one: any code of a context that reads or writes a file gets its path from the context's one layout module."
date: 2026-12-02
status: accepted
tier: judgement
supersedes: [design-decision/missingmass.io/shopsystem/shopsystem-bdd/every-file-path-of-a-context-is-got-from-the-context-s-one-layout-module-never-written-in-the-code-that-uses-it]
source: [quote-156]
---

# 0168. Every file path of a context is got from the context's one layout module, held by judgement until its check is built

## Context

The person (quote-156): a decision that carries forward, triggered by any code that accesses files, requiring every file path to be acquired from the same place across all code in a context: a piece of configuration code that gets or derives the path consistently for every caller. Decision 0165 makes a context's layout configuration; 146 scripts held about 420 literal layout paths when it was written. Written as a check decision (0166) before its test existed, which test_decision_checks refuses; held by judgement until b1022 is delivered.

## Decision

In every context, any code that reads, writes or lists a file of the context (its spec, features, tests, code, .shop and anything under them) gets the path from the context's layout module (the resolver of b1021: layout.of(root) and what derives from it), which reads the layout file or its defaults and derives every path the same way for every caller. The plugin's own files (grammar, packs, skills, scripts) are got the same way from the plugin's home module. No other code joins a literal layout folder name onto a root, nor takes a root from the current directory or from __file__. A new path kind is added to the layout module, not built at its call site. tools check refuses a change that adds such a literal outside the two modules (b1022), which then enforces this decision; until every call site has moved (b1023 to b1026), the code that still holds one is the debt those items pay.

## Alternatives

Each module building its paths from a root it is given: the layout stays implicit in hundreds of call sites and a move breaks them one by one. A convention in CLAUDE.md with no check: it is not carried forward to code an agent writes.
