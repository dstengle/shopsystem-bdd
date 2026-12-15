---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/a-shop-s-product-file-is-kept-at-the-shop-s-top-level-beside-its-shop-file
kind: design-decision
summary: "In a shop of bounded contexts, the product is the shop's, not one context's: its product file is .shop/product/product.toml at the top level of the repository beside shop.toml, and every product command and reader finds it there from any context of the shop."
date: 2026-12-15
status: accepted
tier: judgement
supersedes: [design-decision/missingmass.io/shopsystem/shopsystem-bdd/this-shop-keeps-its-own-product-layer-as-a-compact-shop]
source: [quote-328]
---

# 0211. A shop's product file is kept at the shop's top level, beside its shop file

## Context

Decision 0210 kept this shop's product layer in the shop, but the plugin keeps a product file only in a context's own .shop, so it was written under shopfloor/. The person (quote-328): the product belongs at the top level of this repository, not inside the shopfloor context.

## Decision

A shop whose shop file lists its bounded contexts keeps one product file, .shop/product/product.toml at the shop's top level. spec product, actor, job, subdomain, context, assign, reassign, plays, unassign, feature and drop write it there and commit it, and every reader (spec check, spec trace, work feature, the pages) reads it there, from any context folder of the shop. A repository that is one context with no shop file keeps the product file in its own .shop, as today. This changes 0170 only for the product: no bounded context sits at the shop's root, and the product is no bounded context.

## Alternatives

The product file in one context's .shop (0210 as built): the product looks like shopfloor's own. A product file per context: one product said several times.
