# generated from spec/capabilities/aggregates.md by features generate; do not edit
Feature: Aggregates
  Narrator: the person

  @g1 @r1
  Scenario: The requirements an aggregate's structure gives are read
    Given an aggregate a1
    And a derived requirement d1
    And the aggregate a1 has the derived requirement d1
    And a derived requirement d2
    And the aggregate a1 has the derived requirement d2
    And a derived requirement d3
    And the aggregate a1 does not have the derived requirement d3
    When the person derives the requirements of the aggregate a1
    Then the specification service returns the derived requirement d1
    And the specification service returns the derived requirement d2
    And the specification service does not return the derived requirement d3

  @g3 @r3
  Scenario: Removing a part that another links to gives the refusal while one does
    Given a use case u1
    And an element e1
    And the use case u1 removes the element e1
    And an aggregate a1
    And the aggregate a1 holds the element e1
    And an element e2
    And the element e2 links to the element e1
    And the aggregate a1 holds the element e2
    When the person derives the requirements of the aggregate a1
    Then the specification service returns the derived requirement d1
    And the basis of the derived requirement d1 is `dependent`

  @g5 @r5
  Scenario: Adding a part that has a form gives the refusal of a text outside it
    Given a use case u1
    And an element e1
    And the use case u1 adds the element e1
    And an aggregate a1
    And the aggregate a1 holds the element e1
    And an element form e2
    And the element e1 has the element form e2
    When the person derives the requirements of the aggregate a1
    Then the specification service returns the derived requirement d1
    And the basis of the derived requirement d1 is `form`

  @g6 @r6
  Scenario: Removing a part gives the refusal of one that is not there
    Given a use case u1
    And an element e1
    And the use case u1 removes the element e1
    And an aggregate a1
    And the aggregate a1 holds the element e1
    When the person derives the requirements of the aggregate a1
    Then the specification service returns the derived requirement d1
    And the basis of the derived requirement d1 is `presence`

  @g8 @r8
  Scenario: The requirements of an aggregate outside the domain model are refused
    Given an aggregate a1
    And this specification does not hold the aggregate a1
    When the person derives the requirements of the aggregate a1
    Then the specification service refuses this request
    And the specification service names the aggregate a1

  @g10 @r10
  Scenario: Removing a part that its own kind links to gives the refusal while one does
    Given a use case u1
    And an element e1
    And the use case u1 removes the element e1
    And an aggregate a1
    And the aggregate a1 holds the element e1
    And the element e1 links to the element e1
    When the person derives the requirements of the aggregate a1
    Then the specification service returns the derived requirement d1
    And the basis of the derived requirement d1 is `dependent`

  @g11 @r11
  Scenario: Adding a part with another it links to gives the refusal of one the aggregate does not hold
    Given an element e3
    And an aggregate a1
    And the aggregate a1 holds the element e3
    And a use case u1
    And an operation o1
    And the use case u1 is for the operation o1
    And an element e1
    And the use case u1 adds the element e1
    And an element e2
    And the operation o1 accepts the element e2
    And the element e1 links to the element e2
    When the person derives the requirements of the aggregate a1
    Then the specification service returns the derived requirement d1
    And the basis of the derived requirement d1 is `reference`

  @g12 @r12
  Scenario: Adding a part with another it requires gives the refusal without it
    Given a use case u1
    And an operation o1
    And the use case u1 is for the operation o1
    And an element e1
    And the use case u1 adds the element e1
    And an aggregate a1
    And the aggregate a1 holds the element e1
    And an element e2
    And the operation o1 accepts the element e2
    And the element e1 requires the element e2
    When the person derives the requirements of the aggregate a1
    Then the specification service returns the derived requirement d1
    And the basis of the derived requirement d1 is `cardinality`

  @g13 @r13
  Scenario: Adding a part with one of its own kind it links to gives the refusal of one the aggregate does not hold
    Given a use case u1
    And an operation o1
    And the use case u1 is for the operation o1
    And an element e1
    And the use case u1 adds the element e1
    And an aggregate a1
    And the aggregate a1 holds the element e1
    And the element e1 links to the element e1
    And the operation o1 accepts the element e1
    When the person derives the requirements of the aggregate a1
    Then the specification service returns the derived requirement d1
    And the basis of the derived requirement d1 is `reference`
