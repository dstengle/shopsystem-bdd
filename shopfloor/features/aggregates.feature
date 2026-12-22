# generated from spec/capabilities/aggregates.md by features generate; do not edit
Feature: Aggregates
  Narrator: the person

  @r1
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

  @r3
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

  @r5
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

  @r6
  Scenario: Removing a part gives the refusal of one that is not there
    Given a use case u1
    And an element e1
    And the use case u1 removes the element e1
    And an aggregate a1
    And the aggregate a1 holds the element e1
    When the person derives the requirements of the aggregate a1
    Then the specification service returns the derived requirement d1
    And the basis of the derived requirement d1 is `presence`

  @r8
  Scenario: The requirements of an aggregate outside the domain model are refused
    Given an aggregate a1
    And this specification does not hold the aggregate a1
    When the person derives the requirements of the aggregate a1
    Then the specification service refuses this request
    And the specification service names the aggregate a1

  @r10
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

  @r11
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

  @r12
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

  @r13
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

  @r14
  Scenario: The requirements a query's operation gives are read
    Given a use case u1
    And a derived requirement d1
    And the use case u1 has the derived requirement d1
    And a derived requirement d2
    And the use case u1 has the derived requirement d2
    And a derived requirement d3
    And the use case u1 does not have the derived requirement d3
    When the person derives the requirements of the use case u1
    Then the specification service returns the derived requirement d1
    And the specification service returns the derived requirement d2
    And the specification service does not return the derived requirement d3

  @r15
  Scenario: Reading a thing gives the requirement that returns it
    Given a use case u1
    And an element e1
    And the use case u1 reads the element e1
    When the person derives the requirements of the use case u1
    Then the specification service returns the derived requirement d1
    And the basis of the derived requirement d1 is `whole`

  @r16
  Scenario: Reading a thing with a part its operation accepts gives the requirement that returns the part
    Given a use case u1
    And an operation o1
    And the use case u1 is for the operation o1
    And an element e1
    And the use case u1 reads the element e1
    And an element e2
    And the operation o1 accepts the element e2
    And the element e1 links to the element e2
    When the person derives the requirements of the use case u1
    Then the specification service returns the derived requirement d1
    And the basis of the derived requirement d1 is `part`

  @r17
  Scenario: Reading with an operation that refuses what is not there gives the refusal that names it
    Given a use case u1
    And an operation o1
    And the use case u1 is for the operation o1
    And an element e1
    And the use case u1 reads the element e1
    And a reason r1
    And the operation o1 declares the reason r1
    When the person derives the requirements of the use case u1
    Then the specification service returns the derived requirement d1
    And the basis of the derived requirement d1 is `absence`

  @r18
  Scenario: The requirements of a use case outside the domain model are refused
    Given a use case u1
    And this specification does not hold the use case u1
    When the person derives the requirements of the use case u1
    Then the specification service refuses this request
    And the specification service names the use case u1
