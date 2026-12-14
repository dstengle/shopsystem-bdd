---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-14-aggregate-trial-on-paper
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-14
---

# The product and opening a batch regrouped on paper: what aggregates, invariants and policies save

A trial on paper, asked for by the person's word on 2026-12-14 (quote-319, quote-320), who expects that organising requirements around aggregates and invariants will drastically reduce their number and settle where an invariant goes without complicating the code and the tests. No requirement was changed. The sorting is by reading; the drafts for opening a batch have not been parsed.

## Short answer

The prediction holds where a thing keeps state, and more so when the structural rules are declared in the model than when they are written as invariants. It does not hold for the parts that read, check or translate, which are nearly half of this specification.

## The product: 89 requirements

| What they say | Now | Invariants as requirements | Structural rules in the model |
|---|---|---|---|
| What a request does | 18 | 18 | 18 |
| A change keeps everything else | 5 | 1 | shared |
| A rule of the product's state | 33 | 22 | 2 |
| The thing named is not there | 15 | 2 | shared |
| A rule of the change itself | 3 | 3 | 3 |
| Reaches outside the product | 1 | 1 | 1 |
| An id the product's id does not cover | 1 | 1 | 1 |
| Tracing a job, a query | 13 | 13 | 13 |
| How a broken rule is refused, and a fault that was there before | 0 | 2 | shared |
| **Total** | **89** | **63** | **38** |

"Shared" is five rules stated once for every aggregate, not once for the product.

Written as invariants only, the count falls 29%. With structure in the model it falls 57%.

## Why the model matters

Of the 22 drafted invariants, 20 say one of three things:

- what a part refers to is in the aggregate (6: a job's actor, a job's need, and so on);
- how many there are (6: a job has at least one actor, a product has one id, a job is held by at most one bounded context);
- a text has a form (8: the job id, the job statement, and so on).

These are facts of structure. The two that are rules of the domain: a job never depends on itself, and a job has each actor that its statement mentions. The model's syntax has references and some cardinalities already (one; many; one, optional). It lacks "one or more", a form for an attribute, and the aggregate's boundary.

The reference says today that the model "holds no rules" and every rule is a requirement. This would change that.

## Four capabilities that keep state

The refusals of drafting, items and epics were read too. A lifecycle gives a fourth kind: a request refused because of the thing's status, such as starting an epic that is not a draft, follows from the transitions the model already declares where the request makes one.

| Capability | Requirements | That would go | Share |
|---|---|---|---|
| product | 89 | 51 | 57% |
| epics | 39 | 11 | 28% |
| drafting | 130 | 30 | 23% |
| items | 124 | 16 | 13% |
| **Together** | **382** | **108** | **28%** |

- Epics: all 11 of its refusals are structural (a title and a goal are there, 2; the status, 4; not there, 4; one epic an item, 1).
- Drafting: 26 name a thing that is not there, 4 retire a thing still in use.
- Items: 14 are the status, 2 name a thing that is not there. Some of the status refusals are on requests that make no transition (annotating, retitling) and need "a closed item does not change" said once.
- Not counted: the requirements for readying an item that name a single check. "Names every bar check that the item does not meet" may cover several of them.

108 is 7% of all 1483. The other capabilities were not read line by line. Those that keep state, 13 in all, hold 796 requirements; the remaining 687 (validating, parsing, scenarios, graphs, analysis and others) are functions and queries, where an aggregate has little to remove.

## Opening a batch, the hard case: 39 requirements

| Where they would go | Now | After |
|---|---|---|
| Policy: which items a batch takes, and in what order | 10 | 7 |
| Policy: what is turned back to shaping | 4 | 3 |
| What the batch brief holds | 7 | 6 |
| Policy: what drives the batch | 4 | 3 |
| Applying an item to the specification | 6 | 3 |
| Workspaces and the test run | 5 | 4 |
| The shared store and the issue host | 3 | 3 |
| **Total** | **39** | **29** |

The "after" figures are a reading, not checked drafts.

- The gain is in size and reading, more than in number: the largest group goes from 39 to 7. The ten requirements on picking take 765 words, as each repeats what makes an item eligible; eligibility named once takes that out.
- Three are duplicates: batches r190, r191 and r206 say what applying r8, r13 and r55 already say.
- A policy needs a name a requirement can use, such as "eligible", with a definition the logic reads. The vocabulary cannot give one today.

## Code and tests

- Code: one guard, where an aggregate is saved, reads the rules. No operation checks them itself.
- Tests: from each structural rule and each operation that changes the aggregate, a test that tries to break it can be generated. Nobody writes or reviews those, but they exist and run. Dropping a requirement without this would lose the concrete test it has now.
- A fault that was already in a file edited by hand must not stop the request that mends it; the guard refuses only a new fault.

## What has to be built before any requirement goes

1. The model declares an aggregate: its root, what is in it, "one or more" and forms.
2. The generated tests for those declarations.
3. The guard on saving, for the product first.
4. Then the product's requirements are retired, as i1545.

## Not shown

That the generated tests name the same parts in a refusal as today's requirements ask (r92 to r95 name everything that refers to the thing dropped); that a refusal worded from the model reads as well as a written one; and the saving in the nine other capabilities that keep state.
