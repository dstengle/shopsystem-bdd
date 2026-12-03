---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/a-shop-keeps-one-shop-and-hosts-each-bounded-context-in-a-project-folder-the-root-being-a-project
kind: design-decision
summary: "A shop of several contexts keeps one .shop/ (backlog, batches, records) and hosts each context in a top-level folder with its own spec, features, tests and src/<name>, mapped in .shop/contexts.toml; the shop's root is the root project, so a single-context shop is unchanged; a command's project is the nearest spec/index.md at or above its root, its shop the nearest .shop/."
date: 2026-12-02
status: superseded
tier: judgement
---

# 0164. A shop keeps one .shop/ and hosts each bounded context in a project folder, the root being a project

## Context

Decision 0160 makes this repository a shop of several bounded contexts, each a top-level project with its own spec, code and tests; commands today take one root for both spec/ and .shop/, and every consumer repository is a shop of one context with spec/ at its top.

## Decision

A shop keeps one .shop/ at its root: one backlog numbered once, the quotes, directives, records and requests, and batches as today, one branch and one commit across the shop. Each hosted context is a top-level folder named for it with spec/, features/, tests/ and its code as a package src/<name>/; .shop/contexts.toml maps each context id to its folder and names the shop's path (shop), and a context with no folder is the root project, the shop's root, whose spec/ is at the top. A command's project is the nearest directory at or above its --root (default the current directory) holding spec/index.md, and its shop the nearest holding .shop/; a work command acting on an item takes the project from the item's context field, none meaning the root project. Ids of a project's requirements, capabilities, terms and decisions carry its context's path; ids of items, quotes, directives and records carry the shop's path, by default the root project's, so no existing id changes; a renamed context keeps its former path readable (formerly in contexts.toml). Shopfloor stays the root project; a batch runs features and tests per project its items touched.

## Alternatives

A .shop/ per project: a design touching two contexts split across two backlogs and batches, while the person works the shop in one session. Every context, shopfloor too, in a folder of its own now: every path of the plugin's scripts, hooks and skills moves, and a single-context shop would no longer be laid out as consumers' are. A --context option: a second way to say what the current directory, --root and the item already say. Item ids under each context's path: every existing id renamed, or two id forms at once.
