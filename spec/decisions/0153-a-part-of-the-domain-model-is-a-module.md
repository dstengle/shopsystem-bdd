---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/a-part-of-the-domain-model-is-a-module
kind: design-decision
summary: "The word area is retired: a named part of one bounded context's domain model is a module (DDD), its kind leaves the model files for the product's subdomain types, and a driven port is named a port."
date: 2026-11-28
status: accepted
tier: judgement
verified_by: [judgement]
source: [quote-126, quote-102]
by: "person"
---

# 0153. A part of the domain model is a module

## Context

The person expected area replaced everywhere (quote-102); b790 waited on the word. Asked which DDD name fits (quote-127): Evans names a cohesive part of one bounded context's model a module, reflected in the code as a package, as .shop/modules.toml already maps each part to its Python files. Area's kind core/supporting/generic is a subdomain type (strategic, the product's problem space; decision 0128 already moves it out of the model files), and kind port is hexagonal architecture, not a model building block.

## Decision

Area is replaced by module in the model, the vocabulary, the requirement lines (retired and re-worded under new ids), the commands and their options (e.g. --retire-area becomes --retire-module), the files' frontmatter (area: becomes module:), .shop/modules.toml's tables, the code and the docs; an upgrade step migrates existing repositories. A model file carries no kind: core, supporting and generic are the product's subdomain types. A driven port is a port, not a module.

## Alternatives

context/port (candidate decision 10 of the 2026-11-24 disentangling analysis): one repository would hold several contexts in one spec before the split. subdomain: blurs the problem space with the model's parts.
