---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/the-plugin-s-rules-for-its-own-code-hold-in-the-plugin-s-own-context-and-in-another-context-only-where-that-context-names-them
kind: design-decision
summary: "A rule about how the plugin's own code is written (paths got from plumbing/layout, the 300-line size limit, the code map) is applied to the plugin's own context; the plugin applies it to another context's code only where that context's .shop/delivery.toml names it, so a context's tests may locate its program by __file__."
date: 2026-12-06
status: accepted
tier: requirement
enforced_by: [code-analysis#r19, code-analysis#r20, code-analysis#r21]
verified_by: [scenario]
supersedes: [design-decision/missingmass.io/shopsystem/shopsystem-bdd/every-file-path-of-a-context-is-got-from-the-context-s-one-layout-module-and-tools-check-refuses-a-change-that-adds-one-elsewhere]
source: [quote-195]
---

# 0183. The plugin's rules for its own code hold in the plugin's own context, and in another context only where that context names them

## Context

Decision 0169 said every context gets its file paths from the plugin's layout module (scripts/plumbing/layout.py), and work batch done refuses a kept change that adds a layout path (batches r228). A context other than the plugin has no plumbing/layout, so done refused a context's test that located its program by __file__, the implementers fell back to a path relative to the current folder, and the review then flagged that test as fragile (report dstengle/shopfloor#2). The person (quote-195): the plugin specifies code behaviour assuming the repository is the plugin's codebase. The default [review] checks likewise run tools size --limit 300 and tools check's layout rule in every context, while this repository names its own checks in .shop/delivery.toml.

## Decision

In the plugin's own context, any code that reads, writes or lists a file of the context gets the path from the layout module (scripts/plumbing/layout.py), and the plugin's own files from the plugin's home module (scripts/plumbing/plugin_home.py); no other code joins a literal layout folder name onto a root, nor takes a root from the current directory or from __file__, and tools check refuses a change that adds one (code-analysis r19-r21). The plugin applies this rule, the 300-line size limit and any other rule about how its own code is written to another context's code only where that context's .shop/delivery.toml names the rule: work batch done does not refuse a layout path in such a context, and the default [review] checks hold no rule of the plugin's own code. A rule the plugin holds about specifications, features and their bindings (features generate --check, features bindings, spec decisions --check) still applies in every context.
