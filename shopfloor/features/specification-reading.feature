# generated from spec/capabilities/specification-reading.md by features generate; do not edit
Feature: Specification reading
  Narrator: the person

  @r1
  Scenario: Reading a capability gives its whole text
    Given a session s1
    And a capability c1
    When the session s1 reads the capability c1 without a section and a search phrase
    Then the specification service returns the capability c1

  @r2
  Scenario: Reading a capability with one of its sections gives that section
    Given a section s2
    And a capability c1
    And the capability c1 has the section s2
    And a session s1
    When the session s1 reads the capability c1 with the section s2
    Then the specification service returns the section s2

  @r3
  Scenario: Reading a capability with a search phrase gives each requirement the search phrase matches
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And a search phrase s1
    And the search phrase s1 matches the requirement r1
    And a session s2
    When the session s2 reads the capability c1 with the search phrase s1
    Then the specification service returns the requirement r1

  @r4
  Scenario: Reading a capability with a search phrase leaves out a requirement the search phrase does not match
    Given a search phrase s1
    And a requirement r1
    And the search phrase s1 does not match the requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And a session s2
    When the session s2 reads the capability c1 with the search phrase s1
    Then the specification service does not return the requirement r1

  @r5
  Scenario: Reading a capability that does not exist is refused, naming it
    Given a capability c1
    And the capability c1 does not exist
    And a session s1
    When the session s1 reads the capability c1
    Then the specification service refuses this request
    And the specification service names the capability c1

  @r6
  Scenario: Reading a capability with a section it does not have is refused, naming the section
    Given a section s2
    And a capability c1
    And the capability c1 does not have the section s2
    And a session s1
    When the session s1 reads the capability c1 with the section s2
    Then the specification service refuses this request
    And the specification service names the section s2

  @r7
  Scenario: Reading a module gives its whole text
    Given a session s1
    And a module m1
    When the session s1 reads the module m1 without a section and an element
    Then the specification service returns the module m1

  @r8
  Scenario: Reading a module with one of its sections gives that section
    Given a section s2
    And a module m1
    And the module m1 has the section s2
    And a session s1
    When the session s1 reads the module m1 with the section s2
    Then the specification service returns the section s2

  @r9
  Scenario: Reading a module with an object, a service or a relation of it gives that element
    Given an element e1
    And a module m1
    And the module m1 holds the element e1
    And a session s1
    When the session s1 reads the module m1 with the element e1
    Then the specification service returns the element e1

  @r10
  Scenario: Reading a module that does not exist is refused, naming it
    Given a module m1
    And the module m1 does not exist
    And a session s1
    When the session s1 reads the module m1
    Then the specification service refuses this request
    And the specification service names the module m1

  @r11
  Scenario: Reading a module with a section it does not have is refused, naming the section
    Given a section s2
    And a module m1
    And the module m1 does not have the section s2
    And a session s1
    When the session s1 reads the module m1 with the section s2
    Then the specification service refuses this request
    And the specification service names the section s2

  @r12
  Scenario: Reading a module with an element it does not hold is refused, naming the element
    Given an element e1
    And a module m1
    And the module m1 does not hold the element e1
    And a session s1
    When the session s1 reads the module m1 with the element e1
    Then the specification service refuses this request
    And the specification service names the element e1

  @r13
  Scenario: Reading the terms of a module gives every one of them
    Given a session s1
    And a module m1
    And a term t1
    And the module m1 holds the term t1
    And a term t2
    And the module m1 holds the term t2
    And a term t3
    And the module m1 does not hold the term t3
    When the session s1 reads the terms of the module m1
    Then the specification service returns the term t1
    And the specification service returns the term t2
    And the specification service does not return the term t3

  @r14
  Scenario: Reading the terms of a module that does not exist is refused, naming the module
    Given a module m1
    And the module m1 does not exist
    And a session s1
    When the session s1 reads the terms of the module m1
    Then the specification service refuses this request
    And the specification service names the module m1

  @r15
  Scenario: Reading an adapter contract gives its whole text
    Given a session s1
    And an adapter contract a1
    When the session s1 reads the adapter contract a1 without a contract table
    Then the specification service returns the adapter contract a1

  @r16
  Scenario: Reading an adapter contract with one of its tables gives that table
    Given a contract table c1
    And an adapter contract a1
    And the adapter contract a1 holds the contract table c1
    And a session s1
    When the session s1 reads the adapter contract a1 with the contract table c1
    Then the specification service returns the contract table c1

  @r17
  Scenario: Reading an adapter contract that does not exist is refused, naming it
    Given an adapter contract a1
    And the adapter contract a1 does not exist
    And a session s1
    When the session s1 reads the adapter contract a1
    Then the specification service refuses this request
    And the specification service names the adapter contract a1

  @r18
  Scenario: Reading an adapter contract with a table it does not hold is refused, naming the table
    Given a contract table c1
    And an adapter contract a1
    And the adapter contract a1 does not hold the contract table c1
    And a session s1
    When the session s1 reads the adapter contract a1 with the contract table c1
    Then the specification service refuses this request
    And the specification service names the contract table c1

  @r19
  Scenario: Reading the product gives the whole of it
    Given a session s1
    And a product p1
    When the session s1 reads the product p1
    Then the specification service returns the product p1

  @r20
  Scenario: Reading a product that does not exist is refused, naming it
    Given a product p1
    And the product p1 does not exist
    And a session s1
    When the session s1 reads the product p1
    Then the specification service refuses this request
    And the specification service names the product p1

  @r21
  Scenario: Reading the settings file gives its whole text
    Given a session s1
    And a settings file s2
    When the session s1 reads the settings file s2
    Then the specification service returns the settings file s2

  @r22
  Scenario: Reading a settings file that does not exist is refused, naming it
    Given a settings file s2
    And the settings file s2 does not exist
    And a session s1
    When the session s1 reads the settings file s2
    Then the specification service refuses this request
    And the specification service names the settings file s2

  @r23
  Scenario: Reading the index file gives its whole text
    Given a session s1
    And an index file i1
    When the session s1 reads the index file i1
    Then the specification service returns the index file i1
