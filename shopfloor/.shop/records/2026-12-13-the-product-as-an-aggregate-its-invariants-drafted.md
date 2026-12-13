---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-13-the-product-as-an-aggregate-its-invariants-drafted
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-13
---

# The product as an aggregate: its invariants drafted

Asked by i1545 (quote-284 to quote-287). A draft on paper; no requirement was changed.

## The path

Decided by the person: one fixed path for every aggregate. Load the aggregate, make the change, check its invariants, save it or refuse.

## The invariants drafted

Each parses today as a necessity (`spec parse`). The requirements of the capability product each would replace are matched by reading, not by a tool.

| Invariant | Refusals it covers |
|---|---|
| A job never depends on the job. | r7 |
| A job always has a product actor. | r62 |
| While a product holds a job that has a product actor, the product always holds the product actor. | r5, r57, r93 |
| While a product holds a job that needs a need, the product always holds the need. | r6, r53, r92 |
| While a bounded context holds a job, a product always holds the job. | r54, r59, r92 |
| While a subdomain serves a job, a product always holds the job. | r55, r99, r92 |
| While a bounded context addresses a subdomain, a product always holds the subdomain. | r94, r101 |
| While a bounded context holds a product actor, a product always holds the product actor. | r25, r45, r93 |
| While a bounded context holds a job, another bounded context never holds the job. | r23 |
| A bounded context always addresses a subdomain. | r102 |
| While a job statement of a job mentions a product actor, the job always has the product actor. | r42, r60 |
| The id of a job always conforms to the job id form. | r89 |
| The job statement of a job always conforms to the job statement form. | r4 |
| The id of a product always conforms to the product id form. | r71 |
| A product actor always conforms to the product actor form. | r103 |
| The id of a subdomain always conforms to the subdomain id form. | r104 |
| The subdomain type of a subdomain always conforms to the subdomain type form. | r98 |
| The id of a bounded context always conforms to the context id form. | r100 |
| While a product holds a product actor, the product always has an id. | r74 |
| While a product holds a subdomain, the product always has an id. | r88 |
| While a product holds a bounded context, the product always has an id. | r87 |
| A product always conforms to the product form. | r11, r12, r13 |

The capability product has 89 live requirements, 56 of them refusals. The 22 invariants cover 33 of the 56.

## What is left, 23 refusals

- The request names a thing that is not there, or an id of no valid form: r38, r39, r41, r51, r63-r67, r69, r80-r82, r86, r97.
- A rule of the change itself, not of the state: r70 (a product's id does not change), r79, r95 (a bounded context holding a job is not dropped).
- It reaches beyond the product: r61 (the domain model's actors).
- r78, an id the product's id covers, may be an invariant; its wording was not tried.
- Tracing, a query: r30, r68, r91.

## Found while drafting

A file edited by hand can already break an invariant, and r96 unassigns a job that is not in the product so that it can be mended. A path that refuses whenever any invariant is broken after the change would refuse a mend that leaves another fault. It must refuse only a violation the change brings in.

## Not shown

That the logic reads these statements (b542), that one check names what is wrong as well as today's refusals do (r92 to r95 name everything at once), and that spec check can tell which operations change an aggregate.
