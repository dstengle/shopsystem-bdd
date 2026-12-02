---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/a-quote-or-directive-said-at-the-shop-s-root-is-kept-in-shopfloor-s-record
kind: design-decision
summary: "The shop's root holds no context, so the words the person says there are kept in the record of the context shop.toml names as record, shopfloor; words said inside a context's folder stay in that context's record."
date: 2026-12-02
status: accepted
tier: judgement
source: [quote-157]
---

# 0167. A quote or directive said at the shop's root is kept in shopfloor's record

## Context

Decision 0165 leaves the shop's root with no context and so no .shop of its own; decision 0163 puts quotes and directives in shopfloor's record module. The person (quote-157): use shopfloor's record.

## Decision

shop.toml names the context whose record keeps what is said at the shop's root: record = "shopfloor". work quote and work directive run at the root write there; run inside a context's folder they write to that context's record.
