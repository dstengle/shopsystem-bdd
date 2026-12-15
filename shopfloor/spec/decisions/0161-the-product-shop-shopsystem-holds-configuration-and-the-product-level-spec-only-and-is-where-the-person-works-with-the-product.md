---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/the-product-shop-shopsystem-holds-configuration-and-the-product-level-spec-only-and-is-where-the-person-works-with-the-product
kind: design-decision
summary: "The product's shop is a repository named shopsystem with no code: its domain map, jobs, actors and product-level spec, made from an empty repository by the plugin as any new product is; the user experience is a context of its own whose application services run there over messaging and observation."
date: 2026-12-02
status: superseded
tier: judgement
source: [quote-151, quote-142]
---

# 0161. The product shop shopsystem holds configuration and the product-level spec only, and is where the person works with the product

## Context

The person (quote-151, quote-142): the product layer moves to a shop repository named shopsystem; a product shop holds no code, only configuration and product-level spec; it holds the domain map and so is the glue between the product's shops, and the place the user interacts with the system. A new user starts from an empty product shop and initialises it with the plugin.

## Decision

The product shop of shopsystem is the repository shopsystem, holding its product file, domain map, actors, jobs and product-level spec, and no code. It is made from an empty repository with the plugin's own commands, as a new user's product is, so a gap the plugin has in making a product shop is found here first. The domain map names each bounded context with its host: the repository and the project within it, so moving a context to another repository changes one entry. The user experience is a context of its own: application services over messaging and observation, shipped in the plugin and run in the product shop.

## Alternatives

The product layer kept in this repository (the compact shop of the 2026-11-28 report): the recursion of shopsystem making itself as a new user would is never tested. A product repository named shopsystem-product: the suffix is not needed.
