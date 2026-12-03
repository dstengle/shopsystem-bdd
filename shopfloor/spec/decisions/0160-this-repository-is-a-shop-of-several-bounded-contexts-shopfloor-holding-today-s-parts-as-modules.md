---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/this-repository-is-a-shop-of-several-bounded-contexts-shopfloor-holding-today-s-parts-as-modules
kind: design-decision
summary: "shopsystem-bdd is a shop, not a context: one top-level project per bounded context, shopfloor the large context whose modules are today's parts, and a new bounded context only for an infrastructure service such as execution or messaging."
date: 2026-12-02
status: accepted
tier: judgement
supersedes: [design-decision/missingmass.io/shopsystem/shopsystem-bdd/tracking-and-execution-are-one-work-management-context-with-two-modules, design-decision/missingmass.io/shopsystem/shopsystem-bdd/the-first-disentangling-keeps-packs-measurement-batches-and-the-flat-spec-as-they-are, design-decision/missingmass.io/shopsystem/shopsystem-bdd/the-language-toolchain-is-a-bounded-context-of-a-supporting-subdomain]
source: [quote-140, quote-141, quote-149]
---

# 0160. This repository is a shop of several bounded contexts, shopfloor holding today's parts as modules

## Context

The person (quote-140, quote-141, quote-149): shopsystem-bdd has not been one context for a while; it is a shop with the contexts it needs; a larger context with modules holds the existing parts until they are worth splitting, since none of them is deployed on its own; an infrastructure service such as messaging or execution is a new bounded context. The tracking module held four things under one name: an item's lifecycle, the drafting of lines onto items, the person's words, and requests between contexts.

## Decision

This repository is the shop of several bounded contexts, each a top-level project with its own spec, code and tests. Shopfloor is the large context: its modules are specification (with the drafting of lines onto items), backlog (an item's lifecycle, formerly tracking), activities (the definitions of the batch, review and brainstorming activities, formerly the execution module), record (quotes, directives, decisions' sources, records), analysis, measurement, upgrades and registry; the language toolchain is a module of it, not a context. Execution (the engine that runs a graph of activities, knowing no item or spec) and messaging (mailboxes and typed messages) are new bounded contexts. A module becomes a context of its own only when it is deployed or replaced on its own. Kept from 0131: the plugin's packs are a published language every context may import, and a batch stays one commit.

## Alternatives

Each context in a repository of its own: every boundary change a request between repositories and a release gathered from several, before distribution exists. Everything in one context with a flat spec/: the boundaries of execution and messaging stay unenforced. Keeping tracking and execution as one work management context (0133): execution is now an engine for any activity, not batches.
