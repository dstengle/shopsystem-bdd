---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-13-the-product-as-an-aggregate-its-first-slice-shaped
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-13
---

# The product as an aggregate: its first slice shaped

The first slice of i1545 shaped on paper (quote-282 to quote-288); the item is left `shaped`, nothing is built, the person reads it first.

## The lines, each parses and the item passed its readiness

- U21: A job never depends on the job.
- U22: A job always has a product actor.
- U23: While a product holds a job that has a product actor, the product always holds the product actor.
- U24: While a product holds a job that needs a need, the product always holds the need.
- r105: If the product service keeps a product that has a fault that this product does not have, then the product service shall refuse the request and name the invariant of the fault and every part of the fault.
- r106: While this product has a fault, when the product service keeps a product that has the fault, the product service shall complete the request.

"This product" is the product before the request. A fault is one invariant that does not hold of one job, its parts the job and the actor or need that is missing.

## What they replace

Retired: r53 and r57. Kept: r92 and r93, which name bounded contexts and subdomains too, whose invariants are not in this slice. Kept for now: r5, r6, r7, r62, whose one case not covered is a job already faulty from a hand edit that is declared again with the same fault: refused today, let through by r105.

## What the language lacks

A word for the state a request would lead to; the link from "the person drops a job" to "the product service keeps a product"; a word that a request itself caused a fault; and the meaning of fault, said only in the vocabulary, which the logic does not read.

## Why not to build it as it stands

The retirements rest on reading, not on proof: the logic does not find r53 and r57 redundant beside the new lines. r105 and r106 generate a scenario each, of an abstract fault, and the universal conditions generate none, so retiring r53 and r57 loses two concrete tests. The check of the invariants on the saved state after every scenario is to come first or together. The fixed path (load, change, check the invariants, save or refuse) is not in the lines and needs a design-decision.

## Questions for the person

1. Is a job that is already faulty from a hand edit, declared again with the same fault, to be refused? If not, r5, r6, r7 and r62 can go too.
2. May r53 and r57 be retired before the invariants are checked after every scenario? The session's recommendation: no, build that check first.
