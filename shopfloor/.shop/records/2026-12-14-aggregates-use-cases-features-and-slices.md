---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-14-aggregates-use-cases-features-and-slices
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-14
---

# Aggregates, use cases, features and slices: what DDD and hexagonal architecture say and where this system would change

Asked by the person (quote-318 and the message it is from): features and slices do not map one to one; capabilities are too large; look at domain-driven design and hexagonal architecture and say where the system can or should change. Nothing here is decided.

## Short answer

The specification has a use-case boundary already and calls it an operation. It has no aggregates. Rules about the state of a thing are therefore written again in each operation that touches it, and a capability, which is a service with all its operations, gathers everything. Proposed: a module holds aggregates (the rules that always hold), policies (a decision with a name) and use cases (what can be asked); a job needs features; a feature is made of use cases and is completed by slices.

## What the sources say

Read in the original unless marked.

- **Use case, Use-Case 2.0** (Jacobson, Spence, Bittner, 2011 guide, text extracted from https://static1.squarespace.com/static/50c9c50fe4b0a97682fac903/t/53e5dbf2e4b0b053add87200/1407572978732/Use-Case%2B2_0_Jan11.pdf): "all the ways of using a system to achieve a particular goal for a particular user"; "the context for a set of related requirements".
- **Slice**, same guide: "one or more stories selected from a use case to form a work item that is of clear value to the customer". "The first slice might just be the basic flow and one test case."
- **Progress of a use case**, same guide: goal established, story structure understood, simplest story fulfilled, sufficient stories fulfilled, all stories fulfilled. Sufficient is "enough of the stories to provide a usable solution". So a use case can be usable and not complete.
- **Work of no user's use case**, same guide: infrastructure use cases, "separate use cases focused on the technical usage of the system".
- **Hexagonal architecture** (Cockburn, https://alistair.cockburn.us/hexagonal-architecture): a primary actor drives the application; use cases are written "at the application boundary (the inner hexagon)". Garrido de Paz (https://jmgarridopaz.github.io/content/hexagonalarchitecture.html): driver ports are "the use case boundary of the application", driven ports are what the application requires; the pattern "says nothing about the structure of the inside of the hexagon". A use case is therefore behind a driving port and calls out through driven ports.
- **Cockburn's own worked example** is a tax calculator: a driving port "for calculating taxes", a driven port "for getting tax rates" (2025 talk, read only as a search excerpt).
- **Aggregate** (Vernon, Effective Aggregate Design, part I, https://www.dddcommunity.org/wp-content/uploads/files/pdf_articles/Vernon_2011_1.pdf): an invariant is "a business rule that must always be consistent"; an aggregate is "synonymous with transactional consistency boundary". Keep it small: one project had about 70% of its aggregates as a root entity with values only, the rest two or three entities.
- **Use cases over several aggregates**, same paper: "A user goal should not be viewed as synonymous with transaction". A use case that must change several at once deserves scepticism: it may show a missed invariant, or accept the second change happening later. Part II: ask whose job it is to make the data consistent.
- **Module** (Evans, DDD Reference 2015, p. 15): "Choose modules that tell the story of the system and contain a cohesive set of concepts." **Service** (p. 14): a process of the domain that is no natural responsibility of an entity or value.
- **Where logic goes** (Graca, https://herbertograca.com/2017/11/16/explicit-architecture-01-ddd-hexagonal-onion-clean-cqrs-how-i-put-it-all-together/, one practitioner): application services "unfold a use case"; logic over several entities is a domain service.
- **Feature has no agreed meaning**: in Gherkin it groups scenarios, in feature-driven development it is a function of at most two weeks (secondary source). **Slice** is a cut of a use case (Jacobson), a request through the layers (Bogard) or a release across a story map (Patton).
- No source read relates an aggregate to an epic or to planning. That part is the session's inference.

## This specification, measured 2026-12-14

From the adapter contract spec/adapters/cli.toml, which lists the requirements that govern each operation, and the live lines of spec/capabilities/.

- 1483 live requirements; 1292 are governed by one of 186 operations, each by exactly one; 191 by none listed there. 10 operations have requirements in more than one capability.
- Median 3 requirements an operation. 133 operations have 5 or fewer. 14 have more than 15 and hold 579, 45% of the 1292: checking the specification 120, examining it 57, parsing 51, readying an item 41, opening a batch 39 are among them.
- The capability batches has 236 live requirements, checking 165, drafting 130, items 124.
- The same conditions are written again: "the item meets the readiness bar" in 42 requirements, "the batch is building" in 31, "the item does not exceed the review limit" in 10.
- Opening a batch, by the words of its requirements: 15 of them are about which items are picked, 7 about what the brief holds, 4 about what drives the batch.
- The model has objects, services, operations, events and actors, and no aggregate, policy or use case. The objects with a lifecycle (batch, item, epic, directive, handoff, review finding, driving run) are the first candidates for aggregate roots; a finding may belong to a review or a batch.
- The product, drafted earlier: 22 invariants cover 33 of its 56 refusals.

## What each measure says

1. Grouping by operation alone makes most groups small, and needs no new knowledge: the link is already kept.
2. It does not help the 14 large operations. They are large because they hold rules that belong to something else: invariants of an item or a batch, and decisions such as which items go into a batch.
3. Not every operation is a use case. Drafting has 34; rewording a line or taking one out is a step of shaping an item, which is the person's goal. Which operations make one use case needs judgement.

## Proposed language

| Word | What it is | Side |
|---|---|---|
| Job | What an actor wants done | Product |
| Feature | Something the product can do that a job needs; one or more use cases, in one bounded context or several | Product |
| Use case | What an actor asks of one bounded context to reach a goal, with its ways of going right and wrong; behind a driving port | Bounded context |
| Aggregate | A thing that keeps its own invariants, changed as a whole | Bounded context |
| Policy | A named decision used by use cases, such as which items a batch takes | Bounded context |
| Module | A cohesive part of the domain holding the above | Bounded context |
| Slice | A step that makes a feature do more, end to end and usable | Work |
| Item, batch | What is built, and what is built together | Work |

A feature's progress is of three kinds: its simplest way works, enough works to be useful, all of it works.

## The pricing example

- Job: give a customer the right price.
- Feature: tax in the price.
- Use case: price an order.
- Aggregate: the order; its total always equals its lines plus its tax.
- Driven port: getting tax rates.
- Slices: one state; every state; exempt customers.

One state is a slice: the feature's simplest way works, and the feature is not complete.

## Aggregates and epics

They do not align. An aggregate is small and lasts; an epic is large and ends. Epic-2 reached 17 capabilities. An epic is nearer to bringing a job, or some of its features, to the point of being useful.

## Changes to the system this would call for

1. The model gains aggregate, policy and use case; an operation is then a request of a use case.
2. An invariant is written once, on its aggregate; a requirement of a use case says only what is particular to it.
3. The capability as a file is replaced by the module's aggregates, policies and use cases. Capability may remain as a word of the product or go.
4. The product gains features, each naming its job and its use cases.
5. A slice becomes addressable, names its feature, and holds items; a batch is filled from slices.
6. The generated file stops being called a feature.
7. A user experience attaches to use cases: a flow is a path through them, and a screen shows what a query returns, requests a use case and shows its refusals.

## Risks

- A large rewording: 1483 requirements. It should follow a trial, and then go a module at a time.
- An invariant written once is safe only when every change passes the check; the fixed path (load, change, check, save or refuse) is decided, and not built.
- More kinds of thing to learn. Policy is the one to drop if the trial does not need it.

## Recommended trial

The product service: 89 requirements, 14 operations, its invariants drafted and its fixed path decided. Regroup it on paper as an aggregate and use cases, and opening a batch beside it as the hard case. Compare the number of requirements, the largest group and what a reader must open to answer one question.

## Not read

The books of Evans, Vernon, Cockburn and Khononov in full; the ACM article on Use-Case 2.0 refused the fetch, so the 2011 guide was read in place of it.
