# generated from spec/capabilities/scenarios.md by features generate; do not edit
Feature: Scenarios
  Narrator: the person

  @r4
  Scenario: generation leaves out a step that a universal condition entails
    Given a capability c1
    And the language of the capability c1 is `codified-2`
    And a feature f1
    And the capability c1 has the feature f1
    And a step s1
    And a universal condition u1
    And the universal condition u1 entails the step s1
    When the person generates the feature f1
    Then the scenarios service does not keep the step s1

  @r5
  Scenario: generation writes the feature of a codified service capability
    Given the capability `shelf` holds:
      """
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
      """
    And a capability c1
    And the group of the capability c1 is `service`
    And the language of the capability c1 is `codified-2`
    And a feature f1
    And the capability c1 has the feature f1
    When the person generates the feature f1
    Then the scenarios service keeps the feature f1
    And the scenarios service returns the feature f1

  @r6
  Scenario: generation writes what a requirement says of a referent after the act that brings it in
    Given the capability `shelf` holds:
      """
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
      """
    And a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And an act a1
    And the requirement r1 has the act a1
    And a referent r2
    And the act a1 brings in the referent r2
    And a feature f1
    And the capability c1 has the feature f1
    And a description d2
    And the referent r2 has the description d2
    And the description d2 precedes the act a1
    When the person generates the feature f1
    Then the scenarios service keeps the description d1
    And the referent r2 has the description d1
    And the description d1 follows the act a1
    And the scenarios service does not keep the description d2

  @r7
  Scenario: generation writes only over a relation in a response
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And the requirement r1 uses `only`
    And the requirement r1 uses `holds-relation`
    And a feature f1
    And the capability c1 has the feature f1
    When the person generates the feature f1
    Then the scenarios service keeps the scenario s1
    And the scenario s1 uses `only`

  @r8
  Scenario: generation writes a count over a relation in a response
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And the requirement r1 uses `count`
    And the requirement r1 uses `holds-relation`
    And a feature f1
    And the capability c1 has the feature f1
    When the person generates the feature f1
    Then the scenarios service keeps the scenario s1
    And the scenario s1 uses `count`

  @r15
  Scenario: generation writes the member a collection must not hold
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And the requirement r1 uses `holds-exactly`
    And a feature f1
    And the capability c1 has the feature f1
    When the person generates the feature f1
    Then the step s1 uses `not-condition`
    And the scenarios service keeps the scenario s2
    And the scenario s2 has the step s1

  @r16
  Scenario: generation writes `nothing` in a precondition
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And a precondition p1
    And the requirement r1 has the precondition p1
    And the precondition p1 uses `nothing`
    And a feature f1
    And the capability c1 has the feature f1
    When the person generates the feature f1
    Then the step s1 uses `nothing`
    And the scenarios service keeps the scenario s2
    And the scenario s2 has the step s1

  @r20
  Scenario: generation writes the member outside a relative clause's restriction
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And the requirement r1 uses `holds-exactly`
    And the requirement r1 uses `rc-object`
    And a feature f1
    And the capability c1 has the feature f1
    When the person generates the feature f1
    Then the step s1 uses `not-condition`
    And the scenarios service keeps the scenario s2
    And the scenario s2 has the step s1

  @r21
  Scenario: generation writes `nothing` on a response's object
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And the requirement r1 uses `nothing`
    And the requirement r1 uses `rc-subject`
    And a feature f1
    And the capability c1 has the feature f1
    When the person generates the feature f1
    Then the step s1 uses `nothing`
    And the scenarios service keeps the scenario s2
    And the scenario s2 has the step s1

  @r30
  Scenario: generation writes the member outside a restriction that reaches a second thing
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And the requirement r1 uses `holds-exactly`
    And the requirement r1 uses `of-relation`
    And a feature f1
    And the capability c1 has the feature f1
    When the person generates the feature f1
    Then the step s1 uses `not-condition`
    And the scenarios service keeps the scenario s2
    And the scenario s2 has the step s1

  @r31
  Scenario: holds-exactly in a precondition
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And a precondition p1
    And the requirement r1 has the precondition p1
    And the precondition p1 uses `holds-exactly`
    And a feature f1
    And the capability c1 has the feature f1
    When the person generates the feature f1
    Then the step s1 uses `not-condition`
    And the scenarios service keeps the scenario s2
    And the scenario s2 has the step s1

  @r32
  Scenario: holds-exactly with a subject relative clause in a precondition
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And a precondition p1
    And the requirement r1 has the precondition p1
    And the precondition p1 uses `holds-exactly`
    And the precondition p1 uses `rc-subject`
    And a feature f1
    And the capability c1 has the feature f1
    When the person generates the feature f1
    Then the step s1 uses `not-condition`
    And the scenarios service keeps the scenario s2
    And the scenario s2 has the step s1

  @r52
  Scenario: Generating a feature with a term of no part of speech names the two verb parts of speech
    Given a term t1
    And the term t1 has no part of speech
    And a feature f1
    And a capability c1
    And the capability c1 has the feature f1
    When the person generates the feature f1
    Then the scenarios service refuses this request
    And the scenarios service names the term t1
    And the scenarios service names `(verb, state)`
    And the scenarios service names `(verb, action)`

  @r53
  Scenario: Auditing a feature of a workspace reads the handlers the workspace holds
    Given a step s1
    And a feature f1
    And the feature f1 has the step s1
    And a handler h1
    And the step s1 has the handler h1
    And a workspace w1
    And the workspace w1 holds the feature f1
    And the workspace w1 holds the handler h1
    And this base checkout holds no handler
    When the person audits the feature f1
    Then the scenarios service completes this request

  @r54
  Scenario: Auditing a feature in a context with no step vocabulary, its own or the plugin's, is refused
    Given the capability `shelf` holds:
      """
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
      """
    And the feature file `features/shelf.feature` holds:
      """
      # generated from spec/capabilities/shelf.md by features generate; do not edit
      Feature: shelf
        Narrator: a client
        @g1 @r1
        Scenario: Lending
          When the person lends a book
      """
    And no step vocabulary exists
    And a feature f1
    When the person audits the feature f1
    Then the scenarios service refuses this request
    And the scenarios service names this bounded context
    And the scenarios service names `bounded context with no step vocabulary`

  @r55
  Scenario: Auditing a feature that has a step with no handler names the step and the feature
    Given the capability `shelf` holds:
      """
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
      """
    And the feature file `features/shelf.feature` holds:
      """
      # generated from spec/capabilities/shelf.md by features generate; do not edit
      Feature: shelf
        Narrator: a client
        @g1 @r1
        Scenario: Lending
          When the person lends a book
      """
    And a step s1
    And a feature f1
    And the feature f1 has the step s1
    And the step s1 has no handler
    And a step vocabulary s2
    And the step vocabulary s2 exists
    When the person audits the feature f1
    Then the scenarios service fails this check
    And the scenarios service names the step s1
    And the scenarios service names the feature f1
    And the scenarios service does not change a file

  @r57
  Scenario: generation writes the thing outside holds-exactly whose things have a relative clause and a whose clause
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And the requirement r1 uses `holds-exactly`
    And the requirement r1 uses `rc-object`
    And the requirement r1 uses `rc-whose`
    And a feature f1
    And the capability c1 has the feature f1
    When the person generates the feature f1
    Then the step s1 uses `not-condition`
    And the scenarios service keeps the scenario s2
    And the scenario s2 has the step s1

  @r62
  Scenario: `features generate --check` names a feature with a scenario that no requirement of its capability has
    Given the capability `shelf` holds:
      """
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
      """
    And the feature file `features/shelf.feature` holds:
      """
      Feature: Shelf
        Scenario: Edited by hand
          Given a step
      """
    And a feature f1
    And a capability c1
    And the capability c1 has the feature f1
    And a scenario s1
    And no requirement has the scenario s1
    And the feature f1 has the scenario s1
    When the person generates the feature f1 with the audit
    Then the scenarios service fails this check
    And the scenarios service names the feature f1
    And the scenarios service does not change a file

  @r63
  Scenario: generation writes a scenario of every requirement of a capability in the language reference
    Given a capability c1
    And the language of the capability c1 is `codified-2`
    And a requirement r1
    And the capability c1 has the requirement r1
    And the requirement r1 conforms to the language reference
    And a requirement r2
    And the capability c1 has the requirement r2
    And the requirement r2 uses `shall`
    And a feature f1
    And the capability c1 has the feature f1
    And a requirement r3
    And the capability c1 has the requirement r3
    And a requirement r4
    And the capability c1 has the requirement r4
    When the person generates the feature f1
    Then the scenarios service keeps the scenario s1
    And the requirement r3 has the scenario s1
    And the scenarios service keeps the scenario s2
    And the requirement r4 has the scenario s2

  @r64
  Scenario: generation writes a counter-example of every, in the scenario of its requirement
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And the requirement r1 uses `every`
    And a restriction r2
    And the requirement r1 has the restriction r2
    And a feature f1
    And the capability c1 has the feature f1
    When the person generates the feature f1
    Then the scenarios service keeps the scenario s1
    And the requirement r1 has the scenario s1
    And the scenario s1 has the counter-example c2

  @r65
  Scenario: generation writes a counter-example of only and asserts no act that only allows, in the scenario of its requirement
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And the requirement r1 uses `only`
    And a restriction r2
    And the requirement r1 has the restriction r2
    And a feature f1
    And the capability c1 has the feature f1
    And a step s2
    And an act a1
    And the requirement r1 allows the act a1
    And the step s2 asserts the act a1
    When the person generates the feature f1
    Then the scenarios service keeps the scenario s1
    And the requirement r1 has the scenario s1
    And the scenario s1 has the counter-example c2
    And the scenarios service does not keep the step s2

  @r66
  Scenario: generation writes a counter-example of an upper bound, in the scenario of its requirement
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And an upper bound u1
    And the requirement r1 has the upper bound u1
    And a feature f1
    And the capability c1 has the feature f1
    When the person generates the feature f1
    Then the scenarios service keeps the scenario s1
    And the requirement r1 has the scenario s1
    And the scenario s1 has the counter-example c2

  @r67
  Scenario: generation writes Givens that satisfy a precondition that uses every, in the scenario of its requirement
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And a precondition p1
    And the requirement r1 has the precondition p1
    And the precondition p1 uses `every`
    And a feature f1
    And the capability c1 has the feature f1
    When the person generates the feature f1
    Then the scenarios service keeps the scenario s1
    And the requirement r1 has the scenario s1
    And the scenario s1 satisfies the precondition p1

  @r68
  Scenario: generation gives a count in a precondition at its boundary, in the scenario of its requirement
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And a precondition p1
    And the requirement r1 has the precondition p1
    And a count c2
    And the precondition p1 holds the count c2
    And a feature f1
    And the capability c1 has the feature f1
    When the person generates the feature f1
    Then the count c2 has the boundary b1
    And the scenarios service keeps the scenario s1
    And the requirement r1 has the scenario s1
    And the scenario s1 has the boundary b1

  @r69
  Scenario: generation writes an order's Then and Givens that can fail it, for a requirement of a capability
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And an order o1
    And the requirement r1 uses the order o1
    And a feature f1
    And the capability c1 has the feature f1
    When the person generates the feature f1
    Then the scenarios service keeps the scenario s1
    And the scenario s1 has the order counter-example o2

  @r70
  Scenario: generation writes the scenario of a requirement using `order-by` on a term of two senses
    Given a sense s1
    And a term t1
    And the term t1 has the sense s1
    And a sense s2
    And the term t1 has the sense s2
    And a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And the requirement r1 uses the term t1
    And the requirement r1 uses `order-by`
    And a feature f1
    And the capability c1 has the feature f1
    When the person generates the feature f1
    Then the scenarios service keeps the scenario s3
    And the requirement r1 has the scenario s3
    And the scenario s3 has the order counter-example o1

  @r71
  Scenario: generation writes the scenario of a requirement using `order-by-every` on a term of two senses
    Given a sense s1
    And a term t1
    And the term t1 has the sense s1
    And a sense s2
    And the term t1 has the sense s2
    And a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And the requirement r1 uses the term t1
    And the requirement r1 uses `order-by-every`
    And a feature f1
    And the capability c1 has the feature f1
    When the person generates the feature f1
    Then the scenarios service keeps the scenario s3
    And the requirement r1 has the scenario s3
    And the scenario s3 has the order counter-example o1

  @r72
  Scenario: generation writes the scenario of a requirement using `order-by` on the object of a verb whose frames name its kind
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And the requirement r1 uses `order-by`
    And a verb v1
    And no frame of the verb v1 takes `thing`
    And the requirement r1 uses the verb v1
    And a feature f1
    And the capability c1 has the feature f1
    When the person generates the feature f1
    Then the scenarios service keeps the scenario s1
    And the requirement r1 has the scenario s1
    And the scenario s1 has the order counter-example o1

  @r73
  Scenario: generation writes the Then of a response's object that holds no K, in the scenario of its requirement
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And the requirement r1 uses `no-noun`
    And the requirement r1 uses `holds-relation`
    And a precondition p1
    And the requirement r1 has the precondition p1
    And the precondition p1 does not use `no-noun`
    And a feature f1
    And the capability c1 has the feature f1
    When the person generates the feature f1
    Then the scenarios service keeps the scenario s1
    And the requirement r1 has the scenario s1
    And the scenario s1 has the counter-example c2

  @r74
  Scenario: generation satisfies every over a negated value in a precondition, in the scenario of its requirement
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And a precondition p1
    And the requirement r1 has the precondition p1
    And the precondition p1 uses `every`
    And the precondition p1 uses `not-condition`
    And a feature f1
    And the capability c1 has the feature f1
    When the person generates the feature f1
    Then the scenarios service keeps the scenario s1
    And the requirement r1 has the scenario s1
    And the scenario s1 satisfies the precondition p1

  @r75
  Scenario: generation writes the scenario of a requirement using `order-by-every` on the object of a verb whose frames name its kind
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And the requirement r1 uses `order-by-every`
    And a verb v1
    And no frame of the verb v1 takes `thing`
    And the requirement r1 uses the verb v1
    And a feature f1
    And the capability c1 has the feature f1
    When the person generates the feature f1
    Then the scenarios service keeps the scenario s1
    And the requirement r1 has the scenario s1
    And the scenario s1 has the order counter-example o1

  @r76
  Scenario: generation writes the scenario of a requirement using `order-by-every` on every K in a collection
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And the requirement r1 uses `order-by-every`
    And the requirement r1 uses `of-relation`
    And a feature f1
    And the capability c1 has the feature f1
    When the person generates the feature f1
    Then the scenarios service keeps the scenario s1
    And the requirement r1 has the scenario s1
    And the scenario s1 has the order counter-example o1

  @r77
  Scenario: generation writes a counter-example of a count over a relation in a response, in the scenario of its requirement
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And the requirement r1 uses `count`
    And the requirement r1 uses `holds-relation`
    And an upper bound u1
    And the requirement r1 has the upper bound u1
    And a feature f1
    And the capability c1 has the feature f1
    When the person generates the feature f1
    Then the scenarios service keeps the scenario s1
    And the requirement r1 has the scenario s1
    And the scenario s1 has the counter-example c2

  @r78
  Scenario: generation gives a value a requirement uses to a given step and to the when step
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And the requirement r1 uses `param-of`
    And a feature f1
    And the capability c1 has the feature f1
    When the person generates the feature f1
    Then the scenarios service keeps the given step g1
    And the given step g1 mentions the code c2
    And the scenarios service keeps the when step w1
    And the when step w1 mentions the code c2

  @r79
  Scenario: generation introduces the thing an operation a requirement governs makes in the when step
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And an operation o1
    And a referent r2
    And the operation o1 makes the referent r2
    And the requirement r1 governs the operation o1
    And a feature f1
    And the capability c1 has the feature f1
    And a given step g1
    And the given step g1 introduces the instance i1
    When the person generates the feature f1
    Then the scenarios service keeps the when step w1
    And the scenarios service does not keep the given step g1
    And the referent r2 has the instance i1
    And the when step w1 introduces the instance i1

  @r80
  Scenario: generation introduces each instance of two Ks a requirement says
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And the requirement r1 uses `two`
    And a feature f1
    And the capability c1 has the feature f1
    And a step s1
    And an instance i1
    And no given step introduces the instance i1
    And no when step introduces the instance i1
    And the step s1 mentions the instance i1
    When the person generates the feature f1
    Then the scenarios service does not keep the step s1

  @r81
  Scenario: generation introduces the thing a printed thing of a requirement holds
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And the requirement r1 uses `holds-relation`
    And the requirement r1 uses `rc-subject`
    And a feature f1
    And the capability c1 has the feature f1
    And a step s1
    And an instance i1
    And no given step introduces the instance i1
    And no when step introduces the instance i1
    And the step s1 mentions the instance i1
    When the person generates the feature f1
    Then the scenarios service does not keep the step s1

  @r82
  Scenario: generation introduces each instance of an order a requirement says
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And the requirement r1 uses `order-by`
    And a feature f1
    And the capability c1 has the feature f1
    And a step s1
    And an instance i1
    And no given step introduces the instance i1
    And no when step introduces the instance i1
    And the step s1 mentions the instance i1
    When the person generates the feature f1
    Then the scenarios service does not keep the step s1

  @r83
  Scenario: generation introduces the thing a requirement's response names by its owner
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And the requirement r1 uses `of-relation`
    And a precondition p1
    And the requirement r1 has the precondition p1
    And the precondition p1 does not use `of-relation`
    And a feature f1
    And the capability c1 has the feature f1
    And a step s1
    And an instance i1
    And no given step introduces the instance i1
    And no when step introduces the instance i1
    And the step s1 mentions the instance i1
    When the person generates the feature f1
    Then the scenarios service does not keep the step s1

  @r84
  Scenario: generation introduces the thing a requirement's response names by an indexical owner
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And the requirement r1 uses `of-relation`
    And the requirement r1 uses `this`
    And a feature f1
    And the capability c1 has the feature f1
    And a step s1
    And an instance i1
    And no given step introduces the instance i1
    And no when step introduces the instance i1
    And the step s1 mentions the instance i1
    When the person generates the feature f1
    Then the scenarios service does not keep the step s1

  @r85
  Scenario: generation introduces the thing a requirement's response names by a While part's owner
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And the requirement r1 uses `of-relation`
    And the requirement r1 uses `while`
    And a feature f1
    And the capability c1 has the feature f1
    And a step s1
    And an instance i1
    And no given step introduces the instance i1
    And no when step introduces the instance i1
    And the step s1 mentions the instance i1
    When the person generates the feature f1
    Then the scenarios service does not keep the step s1

  @r86
  Scenario: generation introduces the thing a requirement's reply trigger's request is on
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And the requirement r1 uses `reply-trigger`
    And a feature f1
    And the capability c1 has the feature f1
    And a step s1
    And an instance i1
    And no given step introduces the instance i1
    And no when step introduces the instance i1
    And the step s1 mentions the instance i1
    When the person generates the feature f1
    Then the scenarios service does not keep the step s1

  @r87
  Scenario: generation says the value a no box of a requirement restricts its things by
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And the requirement r1 uses `no-noun`
    And the requirement r1 uses `of-relation`
    And a code c2
    And the requirement r1 uses the code c2
    And a feature f1
    And the capability c1 has the feature f1
    When the person generates the feature f1
    Then the scenarios service keeps the given step g1
    And the given step g1 uses the code c2

  @r88
  Scenario: generation names the requester of the request a requirement's reply trigger is on
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And the requirement r1 uses `reply-trigger`
    And a requester r2
    And the requirement r1 has the requester r2
    And a feature f1
    And the capability c1 has the feature f1
    When the person generates the feature f1
    Then the scenarios service completes this request
    And the scenarios service keeps the given step g1
    And the given step g1 mentions the requester r2

  @r89
  Scenario: generation writes a step of one parse where a code of a requirement names a thing
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And the requirement r1 uses `no-noun`
    And the requirement r1 uses `rc-object`
    And the requirement r1 uses `named`
    And a feature f1
    And the capability c1 has the feature f1
    And a step s1
    And an ambiguous text a1
    And the step s1 has the ambiguous text a1
    When the person generates the feature f1
    Then the scenarios service does not keep the step s1

  @r90
  Scenario: generation writes a counter-example of every that the no box of a requirement's precondition does not deny
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And the requirement r1 uses `every`
    And a restriction r2
    And the requirement r1 has the restriction r2
    And a precondition p1
    And the requirement r1 has the precondition p1
    And the precondition p1 uses `no-noun`
    And a code c2
    And the precondition p1 uses the code c2
    And a feature f1
    And the capability c1 has the feature f1
    When the person generates the feature f1
    Then the scenarios service keeps the counter-example c3
    And the counter-example c3 does not use the code c2

  @r91
  Scenario: generation writes a counter-example with no value of the attribute when the no boxes of a requirement's precondition deny every other value
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And the requirement r1 uses `every`
    And a restriction r2
    And the requirement r1 has the restriction r2
    And a precondition p1
    And the requirement r1 has the precondition p1
    And the precondition p1 uses `no-noun`
    And the precondition p1 uses `and-condition`
    And a feature f1
    And the capability c1 has the feature f1
    When the person generates the feature f1
    Then the scenarios service keeps the counter-example c2
    And the counter-example c2 uses `has-no-value`

  @r92
  Scenario: generation keeps the scenario of a requirement whose code names things of two kinds
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And the requirement r1 uses `no-noun`
    And the requirement r1 uses `rc-object`
    And the requirement r1 uses `named`
    And a code c2
    And the requirement r1 uses the code c2
    And a requirement r2
    And the capability c1 has the requirement r2
    And the requirement r2 uses `named`
    And the requirement r2 uses the code c2
    And a feature f1
    And the capability c1 has the feature f1
    When the person generates the feature f1
    Then the scenarios service keeps the scenario s1
    And the requirement r2 has the scenario s1

  @r93
  Scenario: generation satisfies every over a comparison of two things' values in a precondition, in the scenario of its requirement
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And a precondition p1
    And the requirement r1 has the precondition p1
    And the precondition p1 uses `every`
    And the precondition p1 uses `value-compare`
    And a feature f1
    And the capability c1 has the feature f1
    When the person generates the feature f1
    Then the scenarios service keeps the scenario s1
    And the requirement r1 has the scenario s1
    And the scenario s1 satisfies the precondition p1

  @r94
  Scenario: generation writes a scenario of a requirement whose always line holds every thing of a thing
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And the requirement r1 uses `always-never`
    And the requirement r1 uses `every`
    And a feature f1
    And the capability c1 has the feature f1
    When the person generates the feature f1
    Then the scenarios service keeps the scenario s1
    And the requirement r1 has the scenario s1

  @r95
  Scenario: A requirement is generated as a scenario tagged with its id and titled with its own title
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And a feature f1
    And the capability c1 has the feature f1
    When the person generates the feature f1
    Then the requirement r1 has the requirement title r2
    And the scenarios service keeps the scenario s1
    And the scenario s1 has the requirement title r2
    And the scenarios service keeps the requirement tag r3
    And the requirement r1 has the requirement tag r3

  @r96
  Scenario: Scenarios run with a breaking test fail, giving the test, its error, how many passed and the file that keeps the output, not the output
    Given a test t1
    And the test t1 breaks
    And a test t3
    And the verdict of the test t3 is `passed`
    And a test t4
    And the verdict of the test t4 is `passed`
    When the person runs the scenarios
    Then the scenarios service fails this check
    And the scenarios service names the test t1
    And the scenarios service names the test error t2
    And the test t1 has the test error t2
    And the scenarios service returns the number of tests whose verdict is `passed`
    And the scenarios service keeps the test output t5
    And the scenarios service names the test output t5
    And the scenarios service does not return the test output t5

  @r97
  Scenario: Scenarios run with a test that breaks at a step name the step
    Given a test t1
    And a step s1
    And the test t1 breaks at the step s1
    When the person runs the scenarios
    Then the scenarios service names the test t1
    And the scenarios service names the step s1

  @r98
  Scenario: The output of a run of the scenarios takes the place of the earlier run's
    Given a test t1
    And the test t1 breaks
    And an earlier test output e1
    And the earlier test output e1 exists
    When the person runs the scenarios
    Then the scenarios service does not keep the earlier test output e1

  @r99
  Scenario: Scenarios run with no breaking test give how many passed alone
    Given no test breaks
    And a test t1
    And the verdict of the test t1 is `passed`
    And a test t2
    And the verdict of the test t2 is `passed`
    When the person runs the scenarios
    Then the scenarios service returns the number of tests whose verdict is `passed`
    And the scenarios service keeps the test output t3
    And the scenarios service does not name the test output t3

  @r100
  Scenario: generation checks the only and the count of exactly 1 of a requirement that says only one K, in the scenario of its requirement
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And the requirement r1 uses `only`
    And the requirement r1 uses `one`
    And a feature f1
    And the capability c1 has the feature f1
    When the person generates the feature f1
    Then the scenarios service keeps the scenario s1
    And the requirement r1 has the scenario s1
    And the scenario s1 has the counter-example c2
    And the scenarios service keeps the step s2
    And the step s2 uses `one`

  @r101
  Scenario: A feature audited again at the same commit is answered from the audit kept, not made again
    Given a feature f1
    And a capability c1
    And the capability c1 has the feature f1
    And a head h1
    And this repository has the head h1
    And a check result c2
    And the check result c2 is for the head h1
    And the feature f1 has the check result c2
    And this repository holds no uncommitted change
    When the person generates the feature f1 with the audit
    Then the scenarios service returns the check result c2

  @r102
  Scenario: A feature is audited anew while a change is uncommitted
    Given a feature f1
    And a capability c1
    And the capability c1 has the feature f1
    And a check result c2
    And the feature f1 has the check result c2
    And an uncommitted change u1
    And this repository holds the uncommitted change u1
    When the person generates the feature f1 with the audit
    Then the scenarios service does not return the check result c2

  @r103
  Scenario: A feature is audited anew at a commit no audit of it is kept for
    Given a feature f1
    And a capability c1
    And the capability c1 has the feature f1
    And no check result of the feature f1 is for a head of this repository
    When the person generates the feature f1 with the audit
    Then the scenarios service does not return a check result

  @r104
  Scenario: An audit of a feature that holds is kept for the commit it was made at
    Given this repository holds no uncommitted change
    And a feature f1
    And a capability c1
    And the capability c1 has the feature f1
    When the person generates the feature f1 with the audit
    Then this repository has the head h1
    And the scenarios service keeps the check result c2
    And the check result c2 is for the head h1
    And the feature f1 has the check result c2

  @r105
  Scenario: Scenarios run with the guide return the scenario guide, not the pytest guide
    When the person runs the scenarios with the guide
    Then the scenarios service returns the scenario guide s1
    And the scenario guide s1 conforms to the scenario guide form
    And the scenarios service does not return a pytest guide

  @r106
  Scenario: A requirement a query's operation gives has no scenario
    Given a use case u1
    And an element e1
    And the use case u1 reads the element e1
    And a derived requirement d1
    And no aggregate has the derived requirement d1
    And the use case u1 has the derived requirement d1
    And a capability c1
    And the capability c1 has the derived requirement d1
    And a feature f1
    And the capability c1 has the feature f1
    And a scenario s1
    And the derived requirement d1 has the scenario s1
    When the person generates the feature f1
    Then the scenarios service does not keep the scenario s1

  @r107
  Scenario: A requirement an aggregate's structure gives has a scenario of its own
    Given a derived requirement d1
    And an aggregate a1
    And the aggregate a1 has the derived requirement d1
    And a capability c1
    And the capability c1 has the derived requirement d1
    And a feature f1
    And the capability c1 has the feature f1
    When the person generates the feature f1
    Then the scenarios service keeps the scenario s1
    And the derived requirement d1 has the scenario s1
