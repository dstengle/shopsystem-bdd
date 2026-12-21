# generated from spec/capabilities/consistency.md by features generate; do not edit
Feature: Consistency
  Narrator: the person

  @r1
  Scenario: `model explain` prints a requirement
    Given a requirement r1
    When the person explains the requirement r1
    Then the language service returns the requirement r1
    And the language service completes this request

  @r2
  Scenario: A pair that cannot be unified leaves the clash of two other requirements
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And a code c2
    And the specification service does not unify the code c2
    And the requirement r1 uses the code c2
    And a requirement r2
    And the capability c1 has the requirement r2
    And the requirement r2 uses the code c2
    And a requirement r3
    And the capability c1 has the requirement r3
    And a requirement r4
    And the capability c1 has the requirement r4
    And an act a1
    And the requirement r4 forbids the act a1
    And the requirement r3 obliges the act a1
    When the person examines this specification
    Then the specification service returns the requirement r5
    And the specification service returns `L1`

  @r3
  Scenario: `model logic` finds no clash between only and a change of that kind
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And the requirement r1 uses `only`
    And a requirement r2
    And the capability c1 has the requirement r2
    And an act a1
    And the requirement r2 obliges the act a1
    And the requirement r1 allows the act a1
    When the person examines this specification
    Then the specification service completes this request

  @r4
  Scenario: `model logic` finds the clash of every and a forbidden print
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And the requirement r1 uses `every`
    And an act a1
    And the requirement r1 obliges the act a1
    And a requirement r2
    And the capability c1 has the requirement r2
    And a trigger t1
    And the requirement r1 has the trigger t1
    And the requirement r2 has the trigger t1
    And the requirement r2 forbids the act a1
    When the person examines this specification
    Then the specification service returns `L1`

  @r6
  Scenario: `model logic` pairs a universal condition with the lines it bears on
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And an act a1
    And the requirement r1 obliges the act a1
    And a universal condition u1
    And the universal condition u1 forbids the act a1
    When the person examines this specification
    Then the specification service returns the universal condition u1

  @r7
  Scenario: `model logic` reports a requirement that other requirements entail
    Given a consequence c1
    And a requirement r1
    And the requirement r1 has the consequence c1
    And the requirement r1 adds no consequence
    When the person examines this specification
    Then the specification service returns `L8`

  @r8
  Scenario: `model logic` finds two counts that cannot both hold
    Given a count c2
    And a count c3
    And the count c2 contradicts the count c3
    And a capability c1
    And the capability c1 holds the count c2
    When the person examines this specification
    Then the specification service returns `L1`

  @r9
  Scenario: `model logic` finds a line that forbids what another permits
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And a requirement r2
    And the capability c1 has the requirement r2
    And an act a1
    And the requirement r2 permits the act a1
    And the requirement r1 forbids the act a1
    When the person examines this specification
    Then the specification service returns `L7`

  @r10
  Scenario: `model logic` checks a capability in the new language
    Given a capability c1
    And the language of the capability c1 is `codified-2`
    When the person examines this specification
    Then the specification service completes this request

  @r11
  Scenario: `model explain` prints what a refusal entails and where it comes from
    Given a requirement r1
    And a refusal r2
    And the requirement r1 uses the refusal r2
    When the person explains the requirement r1
    Then the language service returns the universal condition u1
    And the language service returns the term t1

  @r12
  Scenario: `model explain` prints the If requirement that takes precedence
    Given a requirement r2
    And a requirement r1
    And the requirement r2 overrides the requirement r1
    When the person explains the requirement r1
    Then the language service returns the requirement r3
    And the requirement r3 uses the refusal r4

  @r13
  Scenario: `model explain` refuses an id that no capability holds
    Given a requirement id r1
    And no capability holds the requirement id r1
    When the person explains the requirement id r1
    Then the language service refuses this request
    And the language service names the requirement id r1

  @r14
  Scenario: `model logic` translates every requirement that conforms to the language reference
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And the requirement r1 conforms to the language reference
    And a translation t1
    And the requirement r1 has the translation t1
    When the person examines this specification with the capability c1
    Then the specification service returns the translation t1

  @r15
  Scenario: `model logic` translates only over a relation in a response
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And the requirement r1 uses `only`
    And the requirement r1 uses `holds-relation`
    And a translation t1
    And the requirement r1 has the translation t1
    When the person examines this specification with the capability c1
    Then the specification service returns the translation t1

  @r16
  Scenario: `model logic` translates a count over a relation in a response
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And the requirement r1 uses `count`
    And the requirement r1 uses `holds-relation`
    And a translation t1
    And the requirement r1 has the translation t1
    When the person examines this specification with the capability c1
    Then the specification service returns the translation t1

  @r17
  Scenario: `model logic` names a requirement it has no translation of
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And the requirement r1 has no translation
    When the person examines this specification with the capability c1
    Then the specification service returns the requirement r1
    And the specification service does not return `no findings`

  @r18
  Scenario: `model logic` reads `holds-exactly` as every and only
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And the requirement r1 uses `holds-exactly`
    And an act a1
    And the requirement r1 obliges the act a1
    And a requirement r2
    And the capability c1 has the requirement r2
    And a trigger t1
    And the requirement r1 has the trigger t1
    And the requirement r2 has the trigger t1
    And the requirement r2 forbids the act a1
    When the person examines this specification
    Then the specification service returns `L1`

  @r19
  Scenario: `model logic` reads `is-in` as `holds-relation`
    Given a requirement r1
    And the requirement r1 uses `is-in`
    And an act a1
    And the requirement r1 obliges the act a1
    And a requirement r2
    And the requirement r2 forbids the act a1
    And the requirement r2 uses `holds-relation`
    When the person examines this specification
    Then the specification service returns `L1`

  @r20
  Scenario: `model logic` finds the clash of two lines under one comparison
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And the requirement r1 uses `value-compare`
    And an act a1
    And the requirement r1 obliges the act a1
    And a requirement r2
    And the capability c1 has the requirement r2
    And a trigger t1
    And the requirement r1 has the trigger t1
    And the requirement r2 has the trigger t1
    And the requirement r2 forbids the act a1
    When the person examines this specification
    Then the specification service returns `L1`

  @r21
  Scenario: `model logic` finds no clash between two lines whose comparisons contradict
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And a requirement r2
    And the capability c1 has the requirement r2
    And an act a1
    And the requirement r2 forbids the act a1
    And the requirement r1 obliges the act a1
    And a precondition p1
    And the requirement r2 has the precondition p1
    And a comparison c2
    And the precondition p1 has the comparison c2
    And a comparison c3
    And the comparison c2 contradicts the comparison c3
    When the person examines this specification
    Then the specification service completes this request

  @r22
  Scenario: `model logic` finds two contradicting orders
    Given an order o1
    And an order o2
    And the order o1 contradicts the order o2
    And a capability c1
    And the capability c1 holds the order o1
    When the person examines this specification
    Then the specification service returns `L1`

  @r23
  Scenario: `model logic` finds the clash of two lines under a comparison of two senses of one term
    Given a sense s1
    And a term t1
    And the term t1 has the sense s1
    And a value order v1
    And the sense s1 has the value order v1
    And a sense s2
    And the term t1 has the sense s2
    And the sense s2 has the value order v1
    And a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And the requirement r1 uses the term t1
    And the requirement r1 uses `value-compare`
    And an act a1
    And the requirement r1 obliges the act a1
    And a requirement r2
    And the capability c1 has the requirement r2
    And a trigger t2
    And the requirement r1 has the trigger t2
    And the requirement r2 has the trigger t2
    And the requirement r2 forbids the act a1
    When the person examines this specification
    Then the specification service returns `L1`

  @r24
  Scenario: `model logic` reads `holds-exactly` whose restriction is a relative clause
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And the requirement r1 uses `holds-exactly`
    And the requirement r1 uses `rc-object`
    And an act a1
    And the requirement r1 obliges the act a1
    And a requirement r2
    And the capability c1 has the requirement r2
    And a trigger t1
    And the requirement r1 has the trigger t1
    And the requirement r2 has the trigger t1
    And the requirement r2 forbids the act a1
    When the person examines this specification
    Then the specification service returns `L1`

  @r25
  Scenario: `model logic` reads `nothing` on a response's object
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And the requirement r1 uses `nothing`
    And the requirement r1 uses `rc-subject`
    And an act a1
    And the requirement r1 obliges the act a1
    And a requirement r2
    And the capability c1 has the requirement r2
    And a trigger t1
    And the requirement r1 has the trigger t1
    And the requirement r2 has the trigger t1
    And the requirement r2 forbids the act a1
    When the person examines this specification
    Then the specification service returns `L1`

  @r26
  Scenario: `model logic` translates every over a negated value in a precondition
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And a precondition p1
    And the requirement r1 has the precondition p1
    And the precondition p1 uses `every`
    And the precondition p1 uses `not-condition`
    And a translation t1
    And the requirement r1 has the translation t1
    When the person examines this specification with the capability c1
    Then the specification service returns the translation t1

  @r27
  Scenario: `model logic` finds no clash between an object that holds nothing and a forbidden object that holds a thing
    Given a requirement r1
    And the requirement r1 uses `nothing`
    And the requirement r1 uses `rc-subject`
    And an act a1
    And the requirement r1 obliges the act a1
    And a requirement r2
    And the requirement r2 forbids the act a1
    And the requirement r2 uses `holds-relation`
    When the person examines this specification
    Then the specification service completes this request

  @r28
  Scenario: `model logic` finds no clash between an object that holds no thing of a kind and a forbidden object that holds one
    Given a requirement r1
    And the requirement r1 uses `no-noun`
    And the requirement r1 uses `holds-relation`
    And an act a1
    And the requirement r1 obliges the act a1
    And a requirement r2
    And the requirement r2 forbids the act a1
    And the requirement r2 uses `holds-relation`
    When the person examines this specification
    Then the specification service completes this request

  @r29
  Scenario: `model logic` finds the clash of two objects that hold a thing
    Given a requirement r1
    And the requirement r1 uses `holds-relation`
    And the requirement r1 uses `rc-subject`
    And an act a1
    And the requirement r1 obliges the act a1
    And a requirement r2
    And the requirement r2 forbids the act a1
    And the requirement r2 uses `holds-relation`
    When the person examines this specification
    Then the specification service returns `L1`

  @r30
  Scenario: `model logic` reads `holds-exactly` whose restriction reaches a second thing
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And the requirement r1 uses `holds-exactly`
    And the requirement r1 uses `of-relation`
    And an act a1
    And the requirement r1 obliges the act a1
    And a requirement r2
    And the capability c1 has the requirement r2
    And a trigger t1
    And the requirement r1 has the trigger t1
    And the requirement r2 has the trigger t1
    And the requirement r2 forbids the act a1
    When the person examines this specification
    Then the specification service returns `L1`

  @r31
  Scenario: `model logic` finds the clash of a forbidden object whose value is not one code with an obliged object of another value
    Given a requirement r1
    And the requirement r1 uses `not-relative`
    And a code c1
    And the requirement r1 uses the code c1
    And an act a1
    And the requirement r1 forbids the act a1
    And a requirement r2
    And the requirement r2 obliges the act a1
    And the requirement r2 uses `rc-whose`
    And the requirement r2 does not use the code c1
    When the person examines this specification
    Then the specification service returns `L1`

  @r32
  Scenario: `model logic` finds no clash of a forbidden object whose value is not one code with an obliged object of that value
    Given a requirement r1
    And the requirement r1 uses `not-relative`
    And a code c1
    And the requirement r1 uses the code c1
    And an act a1
    And the requirement r1 forbids the act a1
    And a requirement r2
    And the requirement r2 obliges the act a1
    And the requirement r2 uses `rc-whose`
    And the requirement r2 uses the code c1
    When the person examines this specification
    Then the specification service completes this request

  @r33
  Scenario: holds-exactly in a precondition
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And a precondition p1
    And the requirement r1 has the precondition p1
    And the precondition p1 uses `holds-exactly`
    And the precondition p1 uses `rc-subject`
    And a translation t1
    And the requirement r1 has the translation t1
    When the person examines this specification with the capability c1
    Then the specification service returns the translation t1

  @r34
  Scenario: `spec logic` reads a value in use and a code of the same value as one request
    Given a requirement r1
    And the requirement r1 uses `param-of`
    And an act a1
    And the requirement r1 obliges the act a1
    And a requirement r2
    And the requirement r2 forbids the act a1
    And a trigger t1
    And the requirement r2 has the trigger t1
    When the person examines this specification
    Then the specification service returns `L1`

  @r35
  Scenario: Lines on two terms of one element clash as lines on one thing
    Given a term t1
    And an element e1
    And the term t1 means the element e1
    And a requirement r1
    And the requirement r1 uses the term t1
    And an act a1
    And the requirement r1 obliges the act a1
    And a term t2
    And the term t2 means the element e1
    And a requirement r2
    And the requirement r2 uses the term t2
    And the requirement r2 forbids the act a1
    When the person examines this specification
    Then the specification service returns `L1`

  @r36
  Scenario: spec logic translates a response that makes a request
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And the requirement r1 uses `response-request`
    And a translation t1
    And the requirement r1 has the translation t1
    When the person examines this specification with the capability c1
    Then the specification service returns the translation t1

  @r37
  Scenario: spec logic follows a response's request to the line that governs its operation
    Given a trigger t1
    And a requirement r1
    And the requirement r1 has the trigger t1
    And the requirement r1 uses `response-request`
    And an operation o1
    And the requirement r1 uses the operation o1
    And a requirement r2
    And the requirement r2 governs the operation o1
    And a consequence c1
    And the requirement r2 has the consequence c1
    And a requirement r3
    And the requirement r3 has the consequence c1
    And the requirement r3 has the trigger t1
    And a requirement r4
    And the requirement r4 governs the operation o1
    And a requirement r5
    And the requirement r5 governs the operation o1
    And a requirement r6
    And the requirement r6 does not govern the operation o1
    When the person examines this specification
    Then the specification service returns `L8`
    And the specification service returns the requirement r4
    And the specification service returns the requirement r5
    And the specification service does not return the requirement r6

  @r38
  Scenario: spec logic follows the consequence of a governing line to the line triggered on it
    Given a requirement r1
    And an operation o1
    And the requirement r1 governs the operation o1
    And a consequence c1
    And the requirement r1 has the consequence c1
    And a trigger t1
    And a requirement r2
    And the requirement r2 has the trigger t1
    And the trigger t1 uses the consequence c1
    And a consequence c2
    And the requirement r2 has the consequence c2
    And a requirement r3
    And the requirement r3 uses `response-request`
    And the requirement r3 uses the operation o1
    And a trigger t2
    And the requirement r3 has the trigger t2
    And a requirement r4
    And the requirement r4 has the consequence c2
    And the requirement r4 has the trigger t2
    When the person examines this specification
    Then the specification service returns `L8`

  @r39
  Scenario: spec logic reads a response's request with its parameters
    Given a trigger t1
    And a requirement r1
    And the requirement r1 has the trigger t1
    And an act a1
    And the requirement r1 obliges the act a1
    And the requirement r1 uses `response-request`
    And a code c1
    And the requirement r1 uses the code c1
    And a requirement r2
    And the requirement r2 has the trigger t1
    And the requirement r2 forbids the act a1
    And the requirement r2 does not use the code c1
    When the person examines this specification
    Then the specification service completes this request

  @r40
  Scenario: spec logic finds the clash of a response's request with its parameters and a forbidden request of the operation with none
    Given a trigger t1
    And a requirement r1
    And the requirement r1 has the trigger t1
    And an act a1
    And the requirement r1 obliges the act a1
    And the requirement r1 uses `response-request`
    And a code c1
    And the requirement r1 uses the code c1
    And a requirement r2
    And the requirement r2 has the trigger t1
    And the requirement r2 forbids the act a1
    And the requirement r2 uses no code
    When the person examines this specification
    Then the specification service returns `L1`

  @r41
  Scenario: spec logic finds the clash of a counted request of an operation and a forbidden request of it
    Given a trigger t1
    And a requirement r1
    And the requirement r1 has the trigger t1
    And an act a1
    And the requirement r1 obliges the act a1
    And the requirement r1 uses `count`
    And an operation o1
    And the requirement r1 uses the operation o1
    And a requirement r2
    And the requirement r2 has the trigger t1
    And the requirement r2 forbids the act a1
    When the person examines this specification
    Then the specification service returns `L1`

  @r42
  Scenario: spec logic finds the clash of only over requests of an operation and an obliged request of it outside the restriction
    Given a trigger t1
    And a requirement r1
    And the requirement r1 has the trigger t1
    And an act a1
    And the requirement r1 obliges the act a1
    And a requirement r2
    And the requirement r2 has the trigger t1
    And the requirement r2 does not allow the act a1
    And the requirement r2 uses `only`
    And an operation o1
    And the requirement r2 uses the operation o1
    When the person examines this specification
    Then the specification service returns `L1`

  @r43
  Scenario: spec logic follows a response's request to no line of a different requester
    Given a requester r2
    And a requirement r1
    And the requirement r1 has the requester r2
    And the requirement r1 uses `response-request`
    And an operation o1
    And the requirement r1 uses the operation o1
    And a requester r4
    And a requirement r3
    And the requirement r3 has the requester r4
    And the requirement r3 governs the operation o1
    When the person examines this specification
    Then the specification service returns `no findings`

  @r44
  Scenario: A requirement whose trigger is a reply is translated
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And the requirement r1 uses `reply-trigger`
    And a translation t1
    And the requirement r1 has the translation t1
    When the person examines this specification with the capability c1
    Then the specification service returns the translation t1

  @r45
  Scenario: spec explain prints what a line on the trigger forces of a request with an oblique role and a parameter
    Given a trigger t1
    And a requirement r1
    And the requirement r1 has the trigger t1
    And a consequence c1
    And the requirement r1 has the consequence c1
    And a requirement r2
    And the requirement r2 has the trigger t1
    And the requirement r2 uses `response-request`
    And the requirement r2 uses `oblique-role`
    When the person explains the requirement r2
    Then the language service returns the requirement r2
    And the language service returns the consequence c1

  @r46
  Scenario: spec explain says a request's recipient with the preposition of the frame its line uses when the verb has frames of different prepositions
    Given a trigger t1
    And a requirement r1
    And the requirement r1 has the trigger t1
    And a consequence c1
    And the requirement r1 has the consequence c1
    And a requirement r2
    And the requirement r2 has the trigger t1
    And the requirement r2 uses `response-request`
    And the requirement r2 uses `oblique-role`
    And a preposition p1
    And a frame f1
    And the frame f1 has the preposition p1
    And a term t2
    And the term t2 has the frame f1
    And a preposition p2
    And a frame f2
    And the frame f2 has the preposition p2
    And the term t2 has the frame f2
    When the person explains the requirement r2
    Then the language service returns the requirement r2
    And the language service returns the consequence c1

  @r47
  Scenario: spec explain says a request's recipient with the preposition its verb's frames share when no frame fits the kinds of the request
    Given a trigger t1
    And a requirement r1
    And the requirement r1 has the trigger t1
    And a consequence c1
    And the requirement r1 has the consequence c1
    And a requirement r2
    And the requirement r2 has the trigger t1
    And the requirement r2 uses `response-request`
    And the requirement r2 uses `oblique-role`
    And a preposition p1
    And a frame f1
    And the frame f1 has the preposition p1
    And a term t2
    And the term t2 has the frame f1
    And a frame f2
    And the frame f2 has the preposition p1
    And the term t2 has the frame f2
    When the person explains the requirement r2
    Then the language service returns the requirement r2
    And the language service returns the consequence c1

  @r48
  Scenario: spec logic reads a relation of cardinality many as relating a thing to any number of things
    Given a relation r1
    And the cardinality of the relation r1 is `many`
    And a requirement r2
    And the requirement r2 uses the relation r1
    And a code c1
    And the requirement r2 uses the code c1
    And an act a1
    And the requirement r2 obliges the act a1
    And a requirement r3
    And the requirement r3 uses the relation r1
    And a code c2
    And the requirement r3 uses the code c2
    And the requirement r3 forbids the act a1
    When the person examines this specification
    Then the specification service returns `L1`

  @r49
  Scenario: spec logic reads a relation of cardinality one as relating a thing to one thing
    Given a relation r1
    And the cardinality of the relation r1 is `one`
    And a requirement r2
    And the requirement r2 uses the relation r1
    And a code c1
    And the requirement r2 uses the code c1
    And an act a1
    And the requirement r2 obliges the act a1
    And a requirement r3
    And the requirement r3 uses the relation r1
    And a code c2
    And the requirement r3 uses the code c2
    And the requirement r3 forbids the act a1
    When the person examines this specification
    Then the specification service completes this request

  @r50
  Scenario: spec logic finds no clash between two lines whose While counts contradict, as at most one and at least three
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And an act a1
    And the requirement r1 obliges the act a1
    And a precondition p1
    And the requirement r1 has the precondition p1
    And a count c2
    And the precondition p1 holds the count c2
    And a requirement r2
    And the capability c1 has the requirement r2
    And a precondition p2
    And the requirement r2 has the precondition p2
    And a count c3
    And the precondition p2 holds the count c3
    And the count c2 contradicts the count c3
    And the requirement r2 forbids the act a1
    When the person examines this specification
    Then the specification service completes this request

  @r52
  Scenario: `model logic` translates every over a comparison of two things' values in a precondition
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And a precondition p1
    And the requirement r1 has the precondition p1
    And the precondition p1 uses `every`
    And the precondition p1 uses `value-compare`
    And a translation t1
    And the requirement r1 has the translation t1
    When the person examines this specification with the capability c1
    Then the specification service returns the translation t1

  @r53
  Scenario: spec logic finds the clash of a count of fewer than one and an obliged act on the same trigger
    Given a trigger t1
    And a requirement r1
    And the requirement r1 has the trigger t1
    And an act a1
    And the requirement r1 obliges the act a1
    And a requirement r2
    And the requirement r2 has the trigger t1
    And a zero count z1
    And the requirement r2 has the zero count z1
    When the person examines this specification
    Then the specification service returns `L1`

  @r54
  Scenario: spec logic finds a line that forbids what a may line with a count of at most a number permits
    Given a requirement r1
    And an act a1
    And the requirement r1 permits the act a1
    And the requirement r1 uses `count`
    And the requirement r1 has no zero count
    And a requirement r2
    And the requirement r2 forbids the act a1
    When the person examines this specification
    Then the specification service returns `L7`

  @r55
  Scenario: spec logic reads one K as exactly one
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And the requirement r1 uses `one`
    And a count c2
    And a count c3
    And the count c2 contradicts the count c3
    And the capability c1 holds the count c2
    When the person examines this specification
    Then the specification service returns `L1`

  @r56
  Scenario: spec logic finds two lines on one refusal reason that clash
    Given a requirement r1
    And the requirement r1 uses `reply-reason`
    And a trigger t1
    And the requirement r1 has the trigger t1
    And an act a1
    And the requirement r1 obliges the act a1
    And a requirement r2
    And the requirement r2 has the trigger t1
    And the requirement r2 forbids the act a1
    When the person examines this specification
    Then the specification service returns `L1`

  @r57
  Scenario: spec logic finds no clash between lines on different refusal reasons
    Given a requirement r1
    And the requirement r1 uses `reply-reason`
    And a replied reason r2
    And the requirement r1 has the replied reason r2
    And an act a1
    And the requirement r1 obliges the act a1
    And a replied reason r4
    And a requirement r3
    And the requirement r3 has the replied reason r4
    And the requirement r3 forbids the act a1
    When the person examines this specification
    Then the specification service returns `no findings`

  @r58
  Scenario: spec logic finds two lines on one trigger whose responses cannot both happen
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And a requirement r2
    And the capability c1 has the requirement r2
    And the requirement r1 precludes the requirement r2
    And a requirement r3
    And the requirement r3 precludes the requirement r2
    And a requirement r4
    And the requirement r4 precludes the requirement r2
    And a requirement r5
    And the requirement r5 does not preclude the requirement r2
    When the person examines this specification
    Then the specification service returns `L1`
    And the specification service returns the requirement r2
    And the specification service returns the requirement r3
    And the specification service returns the requirement r4
    And the specification service does not return the requirement r5

  @r59
  Scenario: spec logic names each pair where an If line takes precedence and completes the request
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And a requirement r2
    And the capability c1 has the requirement r2
    And the requirement r1 overrides the requirement r2
    And a requirement r3
    And the requirement r3 overrides the requirement r2
    And a requirement r4
    And the requirement r4 overrides the requirement r2
    And a requirement r5
    And the requirement r5 does not override the requirement r2
    When the person examines this specification
    Then the specification service returns the requirement r2
    And the specification service returns the requirement r3
    And the specification service returns the requirement r4
    And the specification service does not return the requirement r5
    And the specification service completes this request

  @r60
  Scenario: model logic translates a fan-out whose things two whose clauses pick out
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And the requirement r1 uses `fan-out-request`
    And the requirement r1 uses `rc-whose-and`
    And a translation t1
    And the requirement r1 has the translation t1
    When the person examines this specification with the capability c1
    Then the specification service returns the translation t1

  @r61
  Scenario: spec logic translates a requirement that says what always or never holds
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And the requirement r1 uses `always-never`
    And a translation t1
    And the requirement r1 has the translation t1
    When the person examines this specification with the capability c1
    Then the specification service returns the translation t1

  @r62
  Scenario: spec logic translates a universal condition that says what always or never holds
    Given a universal condition u1
    And the universal condition u1 uses `always-never`
    And a translation t1
    And the universal condition u1 has the translation t1
    When the person examines this specification
    Then the specification service returns the translation t1

  @r63
  Scenario: spec logic finds no clash between two lines that apply together only where an invariant is broken
    Given a trigger t1
    And a requirement r1
    And the requirement r1 has the trigger t1
    And a joint precondition j1
    And the requirement r1 has the joint precondition j1
    And an act a1
    And the requirement r1 obliges the act a1
    And a requirement r2
    And the requirement r2 has the trigger t1
    And the requirement r2 forbids the act a1
    And the requirement r2 has the joint precondition j1
    And an invariant i1
    And the invariant i1 rules out the joint precondition j1
    When the person examines this specification
    Then the specification service completes this request

  @r64
  Scenario: spec logic finds the clash of two lines that apply together in a state every invariant allows
    Given an invariant i1
    And this specification holds the invariant i1
    And a trigger t1
    And a requirement r1
    And the requirement r1 has the trigger t1
    And a joint precondition j1
    And the requirement r1 has the joint precondition j1
    And an act a1
    And the requirement r1 obliges the act a1
    And a requirement r2
    And the requirement r2 has the trigger t1
    And the requirement r2 forbids the act a1
    And the requirement r2 has the joint precondition j1
    And no invariant rules out the joint precondition j1
    When the person examines this specification
    Then the specification service returns `L1`

  @r65
  Scenario: spec logic finds the clash of two lines about a state that breaks an invariant
    Given a precondition p1
    And a requirement r1
    And the requirement r1 has the precondition p1
    And an invariant i1
    And the invariant i1 rules out the precondition p1
    And a trigger t1
    And the requirement r1 has the trigger t1
    And a joint precondition j1
    And the requirement r1 has the joint precondition j1
    And an act a1
    And the requirement r1 obliges the act a1
    And a requirement r2
    And the requirement r2 has the trigger t1
    And the requirement r2 forbids the act a1
    And the requirement r2 has the joint precondition j1
    And no invariant rules out the joint precondition j1
    When the person examines this specification
    Then the specification service returns `L1`

  @r66
  Scenario: spec logic names two invariants that cannot both hold
    Given an invariant i1
    And an invariant i2
    And the invariant i1 contradicts the invariant i2
    And an invariant i3
    And the invariant i3 contradicts the invariant i2
    And an invariant i4
    And the invariant i4 contradicts the invariant i2
    And an invariant i5
    And the invariant i5 does not contradict the invariant i2
    When the person examines this specification
    Then the specification service returns `L1`
    And the specification service returns the invariant i2
    And the specification service returns the invariant i3
    And the specification service returns the invariant i4
    And the specification service does not return the invariant i5

  @r67
  Scenario: spec logic finds the clash of two responses of one line
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And the requirement r1 uses `every`
    And the requirement r1 uses `and-response`
    And an act a1
    And the requirement r1 obliges the act a1
    And the requirement r1 forbids the act a1
    When the person examines this specification
    Then the specification service returns `L1`
    And the specification service returns the requirement r1

  @r68
  Scenario: spec logic names holds-exactly for a line that says one restriction twice
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And a restriction r2
    And the requirement r1 repeats the restriction r2
    When the person examines this specification
    Then the specification service returns `L2`
    And the specification service returns the requirement r1
    And the specification service returns the finding f1
    And the finding f1 uses `holds-exactly`
    And the specification service completes this request

  @r69
  Scenario: spec logic reads holds-exactly whose things have a relative clause and a whose clause
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And the requirement r1 uses `holds-exactly`
    And the requirement r1 uses `rc-object`
    And the requirement r1 uses `rc-whose`
    And a translation t1
    And the requirement r1 has the translation t1
    When the person examines this specification with the capability c1
    Then the specification service returns the translation t1

  @r70
  Scenario: spec logic warns of a requirement that relates a thing to itself, with the words
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And a self-relation s1
    And the requirement r1 has the self-relation s1
    And a self-relation s2
    And the requirement r1 has the self-relation s2
    And a self-relation s3
    And the requirement r1 has the self-relation s3
    And a self-relation s4
    And the requirement r1 does not have the self-relation s4
    When the person examines this specification
    Then the specification service returns the requirement r1
    And the specification service returns the self-relation s2
    And the specification service returns the self-relation s3
    And the specification service does not return the self-relation s4
    And the specification service completes this request

  @r71
  Scenario: spec logic warns of a requirement that compares a value with itself, with the words
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And a self-comparison s1
    And the requirement r1 has the self-comparison s1
    And a self-comparison s2
    And the requirement r1 has the self-comparison s2
    And a self-comparison s3
    And the requirement r1 has the self-comparison s3
    And a self-comparison s4
    And the requirement r1 does not have the self-comparison s4
    When the person examines this specification
    Then the specification service returns the requirement r1
    And the specification service returns the self-comparison s2
    And the specification service returns the self-comparison s3
    And the specification service does not return the self-comparison s4
    And the specification service completes this request
