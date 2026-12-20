---
id: capability/missingmass.io/shopsystem/shopsystem-bdd/scenarios
kind: capability
title: Scenarios
narrator: the person
group: service
module: specification
specifies: service scenarios
language: codified-2
retired: [g14, r14, g26, r26, g27, r27, g33, r33, g34, r34, g35, r35, g2, r2, g59, r59]
unbuilt: []
---

# Scenarios

## Purpose
The scenarios generated from the requirements of a capability, each group's, with the counter-examples and boundaries
that let them fail, and their steps audited for a handler.

## Behaviour

### [r1] `features generate --check` names a feature with a scenario that no requirement group of its capability has
While the feature of a capability has a scenario that no requirement group has, if the person generates the feature of the capability with the audit, then the scenarios service shall fail the check, name the feature and change no file.

```given
the capability `shelf` holds:
  ---
  id: capability/ex.com/prod/ctx/shelf
  title: shelf
  narrator: a client
  group: service
  language: codified-2
  rests_on: []
  retired: []
  ---
  # shelf
  ## Purpose
  Something.
  ## Terms
  - **book** (noun): a thing.
  ## Behaviour
  ## Not yet
  ## Dropped
the feature file `features/shelf.feature` holds:
  Feature: Shelf
    Scenario: Edited by hand
      Given a step
```

### [r3] generation writes a scenario of every requirement group of a capability in the language reference
While the language of a capability is `codified-2` and every requirement of the capability conforms to the language reference and every requirement of the capability uses the `shall` construct, when the person generates the feature of the capability, the scenarios service shall keep the scenario of every requirement group of the capability.

### [r4] generation leaves out a step that a universal condition entails
While the language of a capability is `codified-2`, when the person generates the feature of the capability, the scenarios service shall not keep a step that a universal condition entails.

### [r5] generation writes the feature of a codified service capability
While the group of a capability is `service` and the language of the capability is `codified-2`, when the person generates the feature of the capability, the scenarios service shall keep the feature of the capability and return the feature.

```given
the capability `shelf` holds:
  ---
  id: capability/ex.com/prod/ctx/shelf
  title: shelf
  narrator: a client
  group: service
  language: codified-2
  rests_on: []
  retired: []
  ---
  # shelf
  ## Purpose
  Something.
  ## Terms
  - **book** (noun): a thing.
  ## Behaviour
  ## Not yet
  ## Dropped
```

### [r6] generation writes what a requirement says of a referent after the act that brings it in
While an act of a requirement of a capability brings in a referent, when the person generates the feature of the capability, the scenarios service shall keep a description of the referent that follows the act and not keep a description of the referent that precedes the act.

```given
the capability `shelf` holds:
  ---
  id: capability/ex.com/prod/ctx/shelf
  title: shelf
  narrator: a client
  group: service
  language: codified-2
  rests_on: []
  retired: []
  ---
  # shelf
  ## Purpose
  Something.
  ## Terms
  - **book** (noun): a thing. Kind of: thing.
  - **status** (attribute of book): where a book is. Values (adjective): `shelved`, `lent`.
  - **lend** (verb, action): a client gives a book to a reader. Forms: lends, lent. Frame: client lends book.
  ## Behaviour
  ### [g1] Lending
  - [r1] When the person runs `shelf add`, `shelf` shall write a book whose status is `shelved` and print the book.
  ## Not yet
  ## Dropped
```

### [r7] generation writes only over a relation in a response
While a requirement of a capability uses `only` and the requirement uses `holds-relation`, when the person generates the feature of the capability, the scenarios service shall keep a scenario that uses `only`.

### [r8] generation writes a count over a relation in a response
While a requirement of a capability uses `count` and the requirement uses `holds-relation`, when the person generates the feature of the capability, the scenarios service shall keep a scenario that uses `count`.

### [r9] generation writes a counter-example of every
While a requirement of a requirement group of a capability uses `every` and the requirement has a restriction, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement group that has a counter-example.

### [r10] generation writes a counter-example of only and asserts no act that only allows
While a requirement of a requirement group of a capability uses `only` and the requirement has a restriction, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement group that has a counter-example and not keep a step that asserts an act that the requirement allows.

### [r11] generation writes a counter-example of an upper bound
While a requirement of a requirement group of a capability has an upper bound, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement group that has a counter-example.

### [r12] generation writes Givens that satisfy a precondition that uses every
While the precondition of a requirement of a requirement group of a capability uses `every`, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement group that satisfies the precondition.

### [r13] generation gives a count in a precondition at its boundary
While the precondition of a requirement of a requirement group of a capability holds a count, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement group that has the boundary of the count.

### [r15] generation writes the member a collection must not hold
While a requirement of a capability uses `holds-exactly`, when the person generates the feature of the capability, the scenarios service shall keep a scenario whose step uses `not-condition`.

### [r16] generation writes `nothing` in a precondition
While the precondition of a requirement of a capability uses `nothing`, when the person generates the feature of the capability, the scenarios service shall keep a scenario whose step uses `nothing`.

### [r17] generation writes an order's Then and Givens that can fail it
While a requirement of a requirement group of a capability uses an order, when the person generates the feature of the capability, the scenarios service shall keep a scenario that has an order counter-example.

### [r18] generation writes the scenario of `order-by` on a term of two senses
While a term has two senses and a requirement of a requirement group of a capability uses the term and `order-by`, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement group that has an order counter-example.

### [r19] generation writes the scenario of `order-by-every` on a term of two senses
While a term has two senses and a requirement of a requirement group of a capability uses the term and `order-by-every`, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement group that has an order counter-example.

### [r20] generation writes the member outside a relative clause's restriction
While a requirement of a capability uses `holds-exactly` and `rc-object`, when the person generates the feature of the capability, the scenarios service shall keep a scenario whose step uses `not-condition`.

### [r21] generation writes `nothing` on a response's object
While a requirement of a capability uses `nothing` and `rc-subject`, when the person generates the feature of the capability, the scenarios service shall keep a scenario whose step uses `nothing`.

### [r22] generation writes the scenario of `order-by` on the object of a verb whose frames name its kind
While a requirement of a requirement group of a capability uses `order-by` and the requirement uses a verb that has no frame that takes `thing`, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement group that has an order counter-example.

### [r23] generation writes the Then of a response's object that holds no K
While a requirement of a requirement group of a capability uses `no-noun` and `holds-relation` and the precondition of the requirement does not use `no-noun`, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement group that has a counter-example.

### [r24] generation satisfies every over a negated value in a precondition
While the precondition of a requirement of a requirement group of a capability uses `every` and `not-condition`, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement group that satisfies the precondition.

### [r25] generation writes the scenario of `order-by-every` on the object of a verb whose frames name its kind
While a requirement of a requirement group of a capability uses `order-by-every` and the requirement uses a verb that has no frame that takes `thing`, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement group that has an order counter-example.

### [r28] generation writes the scenario of `order-by-every` on every K in a collection
While a requirement of a requirement group of a capability uses `order-by-every` and `of-relation`, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement group that has an order counter-example.

### [r29] generation writes a counter-example of a count over a relation in a response
While a requirement of a requirement group of a capability uses `count` and `holds-relation` and the requirement has an upper bound, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement group that has a counter-example.

### [r30] generation writes the member outside a restriction that reaches a second thing
While a requirement of a capability uses `holds-exactly` and `of-relation`, when the person generates the feature of the capability, the scenarios service shall keep a scenario whose step uses `not-condition`.

### [r31] holds-exactly in a precondition
While the precondition of a requirement of a capability uses `holds-exactly`, when the person generates the feature of the capability, the scenarios service shall keep a scenario whose step uses `not-condition`.

### [r32] holds-exactly with a subject relative clause in a precondition
While the precondition of a requirement of a capability uses `holds-exactly` and `rc-subject`, when the person generates the feature of the capability, the scenarios service shall keep a scenario whose step uses `not-condition`.

### [r36] generation gives a value in use to a given step and to the when step
While a requirement of a requirement group of a capability uses `param-of`, when the person generates the feature of the capability, the scenarios service shall keep a given step that mentions a code and keep a when step that mentions the code.

### [r37] generation introduces the thing an operation makes in the when step
While a requirement of a requirement group of a capability governs an operation that makes a referent, when the person generates the feature of the capability, the scenarios service shall keep a when step that introduces the instance of the referent and not keep a given step that introduces the instance of the referent.

### [r38] generation introduces each instance of two Ks
While a requirement of a requirement group of a capability uses `two`, when the person generates the feature of the capability, the scenarios service shall not keep a step that mentions an instance that no given step and no when step introduce.

### [r39] generation introduces the thing a printed thing holds
While a requirement of a requirement group of a capability uses `holds-relation` and `rc-subject`, when the person generates the feature of the capability, the scenarios service shall not keep a step that mentions an instance that no given step and no when step introduce.

### [r40] generation introduces each instance of an order
While a requirement of a requirement group of a capability uses `order-by`, when the person generates the feature of the capability, the scenarios service shall not keep a step that mentions an instance that no given step and no when step introduce.

### [r41] generation introduces the thing a response names by its owner
While a requirement of a requirement group of a capability uses `of-relation` and the precondition of the requirement does not use `of-relation`, when the person generates the feature of the capability, the scenarios service shall not keep a step that mentions an instance that no given step and no when step introduce.

### [r42] generation introduces the thing a response names by an indexical owner
While a requirement of a requirement group of a capability uses `of-relation` and `this`, when the person generates the feature of the capability, the scenarios service shall not keep a step that mentions an instance that no given step and no when step introduce.

### [r43] generation introduces the thing a response names by a While part's owner
While a requirement of a requirement group of a capability uses `of-relation` and `while`, when the person generates the feature of the capability, the scenarios service shall not keep a step that mentions an instance that no given step and no when step introduce.

### [r44] generation introduces the thing a reply trigger's request is on
While a requirement of a requirement group of a capability uses `reply-trigger`, when the person generates the feature of the capability, the scenarios service shall not keep a step that mentions an instance that no given step and no when step introduce.

### [r45] generation says the value a no box restricts its things by
While a requirement of a requirement group of a capability uses `no-noun`, `of-relation` and a code, when the person generates the feature of the capability, the scenarios service shall keep a given step that uses the code.

### [r46] generation names the requester of the request a reply trigger is on
While a requirement of a requirement group of a capability uses `reply-trigger` and the requirement has a requester, when the person generates the feature of the capability, the scenarios service shall complete the request and keep a given step that mentions the requester.

### [r48] generation writes a step of one parse where a code names a thing
While a requirement of a requirement group of a capability uses `no-noun`, `rc-object` and `named`, when the person generates the feature of the capability, the scenarios service shall not keep a step that has an ambiguous text.

### [r47] generation writes a counter-example of every that the no box of the precondition does not deny
While a requirement of a requirement group of a capability uses `every` and the requirement has a restriction and the precondition of the requirement uses `no-noun` and a code, when the person generates the feature of the capability, the scenarios service shall keep a counter-example that does not use the code.

### [r49] generation writes a counter-example with no value of the attribute when the no boxes of the precondition deny every other value
While a requirement of a requirement group of a capability uses `every` and the requirement has a restriction and the precondition of the requirement uses `no-noun` and `and-condition`, when the person generates the feature of the capability, the scenarios service shall keep a counter-example that uses `has-no-value`.

### [r50] generation keeps the scenario of a group whose code names things of two kinds
While a requirement of a requirement group of a capability uses `no-noun`, `rc-object`, `named` and a code and another requirement of the requirement group uses `named` and the code, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement group.

### [r51] generation satisfies every over a comparison of two things' values in a precondition
While the precondition of a requirement of a requirement group of a capability uses `every` and `value-compare`, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement group that satisfies the precondition.

### [r52] Generating a feature with a term of no part of speech names the two verb parts of speech
While a term has no part of speech, if the person generates the feature of a capability, then the scenarios service shall refuse the request and name the term, `(verb, state)` and `(verb, action)`.

### [r53] Auditing a feature of a workspace reads the handlers the workspace holds
While a step of a feature has a handler and a workspace holds the feature and the workspace holds the handler and the base checkout holds no handler, when the person audits the feature, the scenarios service shall complete the request.

### [r54] Auditing a feature in a context with no step vocabulary, its own or the plugin's, is refused
While no step vocabulary exists, if the person audits a feature, then the scenarios service shall refuse the request and name this bounded context and the `bounded context with no step vocabulary` reason.

```given
the capability `shelf` holds:
  ---
  id: capability/ex.com/prod/ctx/shelf
  title: shelf
  narrator: a client
  group: service
  language: codified-2
  rests_on: []
  retired: []
  ---
  # shelf
  ## Purpose
  Something.
  ## Terms
  - **book** (noun): a thing.
  ## Behaviour
  ## Not yet
  ## Dropped
the feature file `features/shelf.feature` holds:
  # generated from spec/capabilities/shelf.md by features generate; do not edit
  Feature: shelf
    Narrator: a client
    @g1 @r1
    Scenario: Lending
      When the person lends a book
```

### [r55] Auditing a feature that has a step with no handler names the step and the feature
While a step of a feature has no handler and a step vocabulary exists, if the person audits the feature, then the scenarios service shall fail the check, name the step, name the feature and change no file.

```given
the capability `shelf` holds:
  ---
  id: capability/ex.com/prod/ctx/shelf
  title: shelf
  narrator: a client
  group: service
  language: codified-2
  rests_on: []
  retired: []
  ---
  # shelf
  ## Purpose
  Something.
  ## Terms
  - **book** (noun): a thing.
  ## Behaviour
  ## Not yet
  ## Dropped
the feature file `features/shelf.feature` holds:
  # generated from spec/capabilities/shelf.md by features generate; do not edit
  Feature: shelf
    Narrator: a client
    @g1 @r1
    Scenario: Lending
      When the person lends a book
```

### [r56] A requirement an aggregate's structure gives has a scenario
While a capability has a derived requirement, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the derived requirement.

### [r57] generation writes the thing outside holds-exactly whose things have a relative clause and a whose clause
While a requirement of a capability uses `holds-exactly`, `rc-object` and `rc-whose`, when the person generates the feature of the capability, the scenarios service shall keep a scenario whose step uses `not-condition`.

### [r58] generation writes a scenario of a group whose always line holds every thing of a thing
While a requirement of a requirement group of a capability uses `always-never` and `every`, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement group.

### [r60] A capability holding both a requirement a group has and one no group has is refused by generation, named
While a requirement group has a requirement of a capability and the capability has another requirement that no requirement group has, if the person generates the feature of the capability, then the scenarios service shall refuse the request and name the capability.

### [r61] A requirement no group has is generated as a scenario tagged with its id and titled with its own title, with no group tag
While a capability has a requirement and no requirement group has the requirement, when the person generates the feature of the capability, the scenarios service shall keep a scenario that has the requirement title of the requirement and the requirement tag of the requirement and keep no scenario that has a group tag.
