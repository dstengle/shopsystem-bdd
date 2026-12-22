---
id: capability/missingmass.io/shopsystem/shopsystem-bdd/scenarios
kind: capability
title: Scenarios
narrator: the person
group: service
module: specification
specifies: service scenarios
language: codified-2
retired: [g14, r14, g26, r26, g27, r27, g33, r33, g34, r34, g35, r35, g2, r2, g59, r59, r1, r3, r9, r10, r11, r12, r13, r17, r18, r19, r22, r23, r24, r25, r28, r29, r36, r37, r38, r39, r40, r41, r42, r43, r44, r45, r46, r48, r47, r49, r50, r51, r58, r61, r60, r56]
unbuilt: [r106, r107]
---

# Scenarios

## Purpose
The scenarios generated from the requirements of a capability, each group's, with the counter-examples and boundaries
that let them fail, and their steps audited for a handler.

## Behaviour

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

### [r15] generation writes the member a collection must not hold
While a requirement of a capability uses `holds-exactly`, when the person generates the feature of the capability, the scenarios service shall keep a scenario whose step uses `not-condition`.

### [r16] generation writes `nothing` in a precondition
While the precondition of a requirement of a capability uses `nothing`, when the person generates the feature of the capability, the scenarios service shall keep a scenario whose step uses `nothing`.

### [r20] generation writes the member outside a relative clause's restriction
While a requirement of a capability uses `holds-exactly` and `rc-object`, when the person generates the feature of the capability, the scenarios service shall keep a scenario whose step uses `not-condition`.

### [r21] generation writes `nothing` on a response's object
While a requirement of a capability uses `nothing` and `rc-subject`, when the person generates the feature of the capability, the scenarios service shall keep a scenario whose step uses `nothing`.

### [r30] generation writes the member outside a restriction that reaches a second thing
While a requirement of a capability uses `holds-exactly` and `of-relation`, when the person generates the feature of the capability, the scenarios service shall keep a scenario whose step uses `not-condition`.

### [r31] holds-exactly in a precondition
While the precondition of a requirement of a capability uses `holds-exactly`, when the person generates the feature of the capability, the scenarios service shall keep a scenario whose step uses `not-condition`.

### [r32] holds-exactly with a subject relative clause in a precondition
While the precondition of a requirement of a capability uses `holds-exactly` and `rc-subject`, when the person generates the feature of the capability, the scenarios service shall keep a scenario whose step uses `not-condition`.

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

### [r57] generation writes the thing outside holds-exactly whose things have a relative clause and a whose clause
While a requirement of a capability uses `holds-exactly`, `rc-object` and `rc-whose`, when the person generates the feature of the capability, the scenarios service shall keep a scenario whose step uses `not-condition`.

### [r62] `features generate --check` names a feature with a scenario that no requirement of its capability has
While the feature of a capability has a scenario that no requirement has, if the person generates the feature of the capability with the audit, then the scenarios service shall fail the check, name the feature and change no file.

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

### [r63] generation writes a scenario of every requirement of a capability in the language reference
While the language of a capability is `codified-2` and every requirement of the capability conforms to the language reference and every requirement of the capability uses the `shall` construct, when the person generates the feature of the capability, the scenarios service shall keep the scenario of every requirement of the capability.

### [r64] generation writes a counter-example of every, in the scenario of its requirement
While a requirement of a capability uses `every` and the requirement has a restriction, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement that has a counter-example.

### [r65] generation writes a counter-example of only and asserts no act that only allows, in the scenario of its requirement
While a requirement of a capability uses `only` and the requirement has a restriction, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement that has a counter-example and not keep a step that asserts an act that the requirement allows.

### [r66] generation writes a counter-example of an upper bound, in the scenario of its requirement
While a requirement of a capability has an upper bound, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement that has a counter-example.

### [r67] generation writes Givens that satisfy a precondition that uses every, in the scenario of its requirement
While the precondition of a requirement of a capability uses `every`, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement that satisfies the precondition.

### [r68] generation gives a count in a precondition at its boundary, in the scenario of its requirement
While the precondition of a requirement of a capability holds a count, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement that has the boundary of the count.

### [r69] generation writes an order's Then and Givens that can fail it, for a requirement of a capability
While a requirement of a capability uses an order, when the person generates the feature of the capability, the scenarios service shall keep a scenario that has an order counter-example.

### [r70] generation writes the scenario of a requirement using `order-by` on a term of two senses
While a term has two senses and a requirement of a capability uses the term and `order-by`, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement that has an order counter-example.

### [r71] generation writes the scenario of a requirement using `order-by-every` on a term of two senses
While a term has two senses and a requirement of a capability uses the term and `order-by-every`, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement that has an order counter-example.

### [r72] generation writes the scenario of a requirement using `order-by` on the object of a verb whose frames name its kind
While a requirement of a capability uses `order-by` and the requirement uses a verb that has no frame that takes `thing`, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement that has an order counter-example.

### [r73] generation writes the Then of a response's object that holds no K, in the scenario of its requirement
While a requirement of a capability uses `no-noun` and `holds-relation` and the precondition of the requirement does not use `no-noun`, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement that has a counter-example.

### [r74] generation satisfies every over a negated value in a precondition, in the scenario of its requirement
While the precondition of a requirement of a capability uses `every` and `not-condition`, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement that satisfies the precondition.

### [r75] generation writes the scenario of a requirement using `order-by-every` on the object of a verb whose frames name its kind
While a requirement of a capability uses `order-by-every` and the requirement uses a verb that has no frame that takes `thing`, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement that has an order counter-example.

### [r76] generation writes the scenario of a requirement using `order-by-every` on every K in a collection
While a requirement of a capability uses `order-by-every` and `of-relation`, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement that has an order counter-example.

### [r77] generation writes a counter-example of a count over a relation in a response, in the scenario of its requirement
While a requirement of a capability uses `count` and `holds-relation` and the requirement has an upper bound, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement that has a counter-example.

### [r78] generation gives a value a requirement uses to a given step and to the when step
While a requirement of a capability uses `param-of`, when the person generates the feature of the capability, the scenarios service shall keep a given step that mentions a code and keep a when step that mentions the code.

### [r79] generation introduces the thing an operation a requirement governs makes in the when step
While a requirement of a capability governs an operation that makes a referent, when the person generates the feature of the capability, the scenarios service shall keep a when step that introduces the instance of the referent and not keep a given step that introduces the instance of the referent.

### [r80] generation introduces each instance of two Ks a requirement says
While a requirement of a capability uses `two`, when the person generates the feature of the capability, the scenarios service shall not keep a step that mentions an instance that no given step and no when step introduce.

### [r81] generation introduces the thing a printed thing of a requirement holds
While a requirement of a capability uses `holds-relation` and `rc-subject`, when the person generates the feature of the capability, the scenarios service shall not keep a step that mentions an instance that no given step and no when step introduce.

### [r82] generation introduces each instance of an order a requirement says
While a requirement of a capability uses `order-by`, when the person generates the feature of the capability, the scenarios service shall not keep a step that mentions an instance that no given step and no when step introduce.

### [r83] generation introduces the thing a requirement's response names by its owner
While a requirement of a capability uses `of-relation` and the precondition of the requirement does not use `of-relation`, when the person generates the feature of the capability, the scenarios service shall not keep a step that mentions an instance that no given step and no when step introduce.

### [r84] generation introduces the thing a requirement's response names by an indexical owner
While a requirement of a capability uses `of-relation` and `this`, when the person generates the feature of the capability, the scenarios service shall not keep a step that mentions an instance that no given step and no when step introduce.

### [r85] generation introduces the thing a requirement's response names by a While part's owner
While a requirement of a capability uses `of-relation` and `while`, when the person generates the feature of the capability, the scenarios service shall not keep a step that mentions an instance that no given step and no when step introduce.

### [r86] generation introduces the thing a requirement's reply trigger's request is on
While a requirement of a capability uses `reply-trigger`, when the person generates the feature of the capability, the scenarios service shall not keep a step that mentions an instance that no given step and no when step introduce.

### [r87] generation says the value a no box of a requirement restricts its things by
While a requirement of a capability uses `no-noun`, `of-relation` and a code, when the person generates the feature of the capability, the scenarios service shall keep a given step that uses the code.

### [r88] generation names the requester of the request a requirement's reply trigger is on
While a requirement of a capability uses `reply-trigger` and the requirement has a requester, when the person generates the feature of the capability, the scenarios service shall complete the request and keep a given step that mentions the requester.

### [r89] generation writes a step of one parse where a code of a requirement names a thing
While a requirement of a capability uses `no-noun`, `rc-object` and `named`, when the person generates the feature of the capability, the scenarios service shall not keep a step that has an ambiguous text.

### [r90] generation writes a counter-example of every that the no box of a requirement's precondition does not deny
While a requirement of a capability uses `every` and the requirement has a restriction and the precondition of the requirement uses `no-noun` and a code, when the person generates the feature of the capability, the scenarios service shall keep a counter-example that does not use the code.

### [r91] generation writes a counter-example with no value of the attribute when the no boxes of a requirement's precondition deny every other value
While a requirement of a capability uses `every` and the requirement has a restriction and the precondition of the requirement uses `no-noun` and `and-condition`, when the person generates the feature of the capability, the scenarios service shall keep a counter-example that uses `has-no-value`.

### [r92] generation keeps the scenario of a requirement whose code names things of two kinds
While a requirement of a capability uses `no-noun`, `rc-object`, `named` and a code and another requirement of the capability uses `named` and the code, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement.

### [r93] generation satisfies every over a comparison of two things' values in a precondition, in the scenario of its requirement
While the precondition of a requirement of a capability uses `every` and `value-compare`, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement that satisfies the precondition.

### [r94] generation writes a scenario of a requirement whose always line holds every thing of a thing
While a requirement of a capability uses `always-never` and `every`, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement.

### [r95] A requirement is generated as a scenario tagged with its id and titled with its own title
While a capability has a requirement, when the person generates the feature of the capability, the scenarios service shall keep a scenario that has the requirement title of the requirement and the requirement tag of the requirement.

### [r96] Scenarios run with a breaking test fail, giving the test, its error, how many passed and the file that keeps the output, not the output
While a test breaks, if the person runs the scenarios, then the scenarios service shall fail the check, name the test and the test error of the test, return the number of tests whose verdict is `passed`, keep a test output, name the test output and not return the test output.

### [r97] Scenarios run with a test that breaks at a step name the step
While a test breaks at a step, if the person runs the scenarios, then the scenarios service shall name the test and the step.

### [r98] The output of a run of the scenarios takes the place of the earlier run's
While a test breaks and an earlier test output exists, if the person runs the scenarios, then the scenarios service shall not keep the earlier test output.

### [r99] Scenarios run with no breaking test give how many passed alone
While no test breaks, when the person runs the scenarios, the scenarios service shall return the number of tests whose verdict is `passed`, keep a test output and not name the test output.

### [r100] generation checks the only and the count of exactly 1 of a requirement that says only one K, in the scenario of its requirement
While a requirement of a capability uses `only` and `one`, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement that has a counter-example and keep a step that uses `one`.

### [r104] An audit of a feature that holds is kept for the commit it was made at
While this repository holds no uncommitted change, when the person generates the feature of a capability with the audit, the scenarios service shall keep a check result for the head of this repository that the feature has.

### [r101] A feature audited again at the same commit is answered from the audit kept, not made again
While the feature of a capability has a check result for the head of this repository and this repository holds no uncommitted change, when the person generates the feature of the capability with the audit, the scenarios service shall return the check result.

### [r102] A feature is audited anew while a change is uncommitted
While the feature of a capability has a check result and this repository holds an uncommitted change, when the person generates the feature of the capability with the audit, the scenarios service shall not return the check result.

### [r103] A feature is audited anew at a commit no audit of it is kept for
While the feature of a capability has no check result for the head of this repository, when the person generates the feature of the capability with the audit, the scenarios service shall not return a check result.

### [r105] Scenarios run with the guide return the scenario guide, not the pytest guide
When the person runs the scenarios with the guide, the scenarios service shall return a scenario guide that conforms to the scenario guide form and not return a pytest guide.

### [r106] A requirement a query's operation gives has no scenario
While a use case reads an element and the use case has a derived requirement that no aggregate has and a capability has the derived requirement, when the person generates the feature of the capability, the scenarios service shall not keep a scenario of the derived requirement.

### [r107] A requirement an aggregate's structure gives has a scenario of its own
While a capability has a derived requirement that an aggregate has, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the derived requirement.

