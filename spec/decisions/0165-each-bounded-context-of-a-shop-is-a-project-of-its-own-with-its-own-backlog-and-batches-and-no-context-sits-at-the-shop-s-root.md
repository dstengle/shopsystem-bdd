---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/each-bounded-context-of-a-shop-is-a-project-of-its-own-with-its-own-backlog-and-batches-and-no-context-sits-at-the-shop-s-root
kind: design-decision
summary: "Every context, shopfloor too, is a folder of the shop holding its own spec, code, tests, backlog, batches and records; batches run per context in parallel; the plugin finds a context's files from configuration, never from a fixed layout, and that decoupling comes first."
date: 2026-12-02
status: superseded
tier: judgement
supersedes: [design-decision/missingmass.io/shopsystem/shopsystem-bdd/a-shop-keeps-one-shop-and-hosts-each-bounded-context-in-a-project-folder-the-root-being-a-project]
source: [quote-152, quote-153, quote-154, quote-155]
---

# 0165. Each bounded context of a shop is a project of its own, with its own backlog and batches, and no context sits at the shop's root

## Context

The person (quote-152, quote-153, quote-154, quote-155), on 0164: one batch across all contexts limits parallelism and points to too much coupling; each context keeps its own backlog, and the agent helps the person manage several, which makes a dependency that reaches across contexts visible; separate backlogs and batches keep the code an agent must read small; shopfloor moves like every other context, and the plugin's tie to a layout is dealt with first.

## Decision

Each bounded context of a shop is a folder of its own, shopfloor included: its spec, features, code, tests and its own .shop (backlog, batches, records, quotes and directives of its work). A batch belongs to one context and runs in that context's project; batches of different contexts run at the same time. An item that needs another context's change depends on that context's item, named across backlogs, and the session helps the person work several backlogs. The shop's root holds no context: only the list of its contexts and what ships for all of them (the plugin's packaging). The plugin finds every file of a context (its spec, features, tests, code, .shop) from the context's configuration, never from a path fixed in the code; that decoupling is the first step of the change, before any context moves.

## Alternatives

One .shop and one batch for the shop (0164): it limits parallelism, couples contexts and grows what an agent reads. Shopfloor kept at the root: it keeps the plugin tied to one layout.
