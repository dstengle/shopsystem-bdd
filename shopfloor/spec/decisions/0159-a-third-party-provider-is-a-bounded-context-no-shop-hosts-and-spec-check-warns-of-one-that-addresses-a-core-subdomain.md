---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/a-third-party-provider-is-a-bounded-context-no-shop-hosts-and-spec-check-warns-of-one-that-addresses-a-core-subdomain
kind: design-decision
summary: "An outside provider appears in the product's domain map as a bounded context that no shop hosts, its contract held in the adapter specs that use it, addressing a subdomain, generic as a rule; spec check warns of one that addresses a core subdomain."
date: 2026-12-01
status: accepted
tier: requirement
enforced_by: [checking#r181, product#r19]
supersedes: [design-decision/missingmass.io/shopsystem/shopsystem-bdd/a-third-party-provider-is-a-bounded-context-of-the-domain-map-that-no-shop-hosts]
source: [quote-95]
---

# 0159. A third-party provider is a bounded context no shop hosts, and spec check warns of one that addresses a core subdomain

## Context

b682 built the check; decision 0143 asked the item that checks it to write its successor. The provider listed with no shop (product#r19) was delivered before.

## Decision

The domain map lists each third-party provider a context depends on as a bounded context with no shop, with the subdomain it addresses, generic as a rule; its contract is the one its adapter specs hold (pinned or assumed, decision 0120), obtained through the contract registry port (0139). spec check warns of a third-party provider that addresses a core subdomain, naming the provider and the subdomain, and refuses nothing; one that addresses a supporting subdomain is not warned of, nor is a bounded context that a shop hosts.
