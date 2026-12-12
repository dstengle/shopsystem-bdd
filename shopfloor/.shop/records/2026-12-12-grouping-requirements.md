---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-12-grouping-requirements
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-12
---

# Whether the specification's graph can group its requirements: by operation, by object, by shared objects and by clingo

The person asked (quote-282) whether the larger parts of the specification, such as validating it, group logically, by DDD first, and whether the graph we have can say so. Read on 2026-12-12 from the logical form of all 1430 live requirement lines (2 s) and the domain model's 507 objects. Nothing here is decided.

## By the operation that a line's trigger requests

196 operations trigger lines, a median of 3 lines each. 14 of them have more than 15: specification.check 120, specification.examine 52, language.parse 51, specification.apply 47, scenarios.generate 45, backlog.ready 41, specification.compile 40, batches.open 38, batches.finish 32, upgrades.upgrade 30, drafting.draft 28, batches.submit 26, batches.advance 21, graph runner.run 18. 99 lines request none. An earlier count of 87 for validating took one wording of the trigger alone; by the operation it is 120.

## By the object a line is about (the first noun of its condition, else of its response)

- Validating, 120 lines, 35 objects. Put together by hand: what a product is made of (job, bounded context, subdomain, product, third-party provider) 17; adapters and ports (adapter spec, driven port, adapter contract, port line, provider) 25; vocabulary (term, frame, pack, verb, relation) 22; requirements (capability, requirement, requirement group, core line, universal condition) 23; design-decisions 7; others 26.
- Readying an item, 40 lines: 39 about the item. Generating scenarios, 45 lines: 37 about the requirement. The object does not divide these.

## By objects shared

A community detection over lines that share objects, rare ones weighing more, takes 1 s for the whole specification: 10 clusters, modularity 0.41. Within generating scenarios 0.23 and within readying 0.27, both weak. The clusters cross capabilities: product (78 lines) sits with 50 lines of checking and 54 of context-requests.

## By clingo

Each validating line put under one of K objects it names, the choice of objects optimised, 60 s allowed: neither K=8 nor K=12 was proved best, 110 and 109 of 120 lines covered. The objects chosen agree with the reading above (term, job, adapter spec, capability, requirement, driven port or design-decision) and K=8 also chose `check`, which says nothing.

## The model as DDD

It declares objects, services and relations, and no aggregate. By its `has` and `holds` relations 193 objects have one owner, 200 none and 114 several, so an aggregate cannot be derived from them alone.
