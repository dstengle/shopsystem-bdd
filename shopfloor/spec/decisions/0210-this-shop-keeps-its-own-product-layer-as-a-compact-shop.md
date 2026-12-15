---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/this-shop-keeps-its-own-product-layer-as-a-compact-shop
kind: design-decision
summary: "The product file, jobs, actors, domain map and features of shopsystem are kept in this shop as a compact shop (b602), shopfloor/.shop/product/product.toml, not in a separate product repository."
date: 2026-12-15
status: superseded
tier: judgement
supersedes: [design-decision/missingmass.io/shopsystem/shopsystem-bdd/the-product-shop-shopsystem-holds-configuration-and-the-product-level-spec-only-and-is-where-the-person-works-with-the-product]
source: [quote-327]
---

# 0210. This shop keeps its own product layer, as a compact shop

## Context

Handoff-13's next step, declaring the shop browser's features with spec feature, needs a declared product and job; this repository keeps no product file, as decision 0161 moved the product layer to a separate repository shopsystem. The person (quote-327): a shop was to hold all functions in one repository; the compact shop that keeps the product layer (b602) is built.

## Decision

The product of shopsystem is declared in this shop with the plugin's own product commands (spec product, actor, job, subdomain, context, assign, feature) and kept in shopfloor's product file. No separate product repository is made for it. The user experience context of 0161 still runs where the product layer is: here.

## Alternatives

A separate product shop shopsystem (0161): every product declaration a change in another repository, and the shop browser's features wait on it. Declaring here for now and moving later: a move nobody has asked for.
