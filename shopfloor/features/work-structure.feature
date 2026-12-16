# generated from spec/capabilities/work-structure.md by features generate; do not edit
Feature: Work structure
  Narrator: the person

  @g1 @r1
  Scenario: The flowchart of the work structure draws each work object
    Given a work object w1
    And this domain model holds the work object w1
    When the person shows the work structure
    Then the flowchart f1 holds the work object w1
    And the specification service returns the work structure w2
    And the work structure w2 has the flowchart f1

  @g2 @r2
  Scenario: The flowchart draws an arrow for each relation of a work object to another that is not derived
    Given a work relation w2
    And a work object w1
    And the work object w1 has the work relation w2
    And an arrow a1
    And a flowchart f1
    When the person shows the work structure
    Then the arrow a1 is for the work relation w2
    And the flowchart f1 holds the arrow a1
    And the specification service returns the work structure w3
    And the work structure w3 has the flowchart f1

  @g3 @r3
  Scenario: The flowchart draws no arrow for a derived relation
    Given a derived relation d1
    And a work object w1
    And the work object w1 has the derived relation d1
    And an arrow a1
    And the arrow a1 is for the derived relation d1
    When the person shows the work structure
    Then the specification service does not return the arrow a1

  @g5 @r5
  Scenario: The work structure has a state diagram for each lifecycle of a work object
    Given a lifecycle l1
    And a work object w1
    And the work object w1 has the lifecycle l1
    When the person shows the work structure
    Then the state diagram s1 is for the lifecycle l1
    And the specification service returns the work structure w2
    And the work structure w2 has the state diagram s1

  @g6 @r6
  Scenario: The state diagram of a lifecycle draws each of its transitions
    Given a lifecycle l1
    And a work object w1
    And the work object w1 has the lifecycle l1
    And a transition t1
    And the lifecycle l1 has the transition t1
    When the person shows the work structure
    Then the state diagram s1 is for the lifecycle l1
    And the state diagram s1 holds the transition t1
    And the specification service returns the work structure w2
    And the work structure w2 has the state diagram s1

  @g7 @r7
  Scenario: The term table gives each noun of the vocabulary with its meaning
    Given a term t1
    And the part of speech of the term t1 is `noun`
    When the person shows the work structure
    Then the term table t2 holds the term t1
    And the specification service returns the work structure w1
    And the work structure w1 has the term table t2

  @g8 @r8
  Scenario: The work structure page renewed is the work structure
    When the person renews this work structure page
    Then the specification service keeps the work structure page w1
    And the work structure page w1 does not differ from this work structure

  @g9 @r9
  Scenario: A work structure page that differs from the work structure fails its audit
    Given this work structure page differs from this work structure
    When the person renews this work structure page with the audit
    Then the specification service fails this check
    And the specification service names this work structure page
    And the specification service does not change a file
