# generated from spec/capabilities/specification-reading.md by features generate; do not edit
Feature: Specification reading
  Narrator: the person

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
