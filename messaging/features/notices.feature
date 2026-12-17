# generated from spec/capabilities/notices.md by features generate; do not edit
Feature: Notices
  Narrator: the person

  @g1 @r1
  Scenario: Subscribing to a milestone keeps a subscription to it in the participant's mailbox
    Given a participant p1
    And a milestone m1
    When the participant p1 subscribes to the milestone m1
    Then the participant p1 has the mailbox m2
    And the notices service keeps the subscription s1
    And the mailbox m2 holds the subscription s1
    And the subscription s1 is to the milestone m1
    And the notices service returns the subscription s1

  @g2 @r2
  Scenario: A milestone announced is kept as a notice in the mailbox of each participant that follows it
    Given a mailbox m1
    And a participant p1
    And the participant p1 has the mailbox m1
    And a subscription s1
    And a milestone m2
    And the subscription s1 is to the milestone m2
    And the mailbox m1 holds the subscription s1
    And a context c1
    When the context c1 announces the milestone m2
    Then the notices service keeps the notice n1
    And the mailbox m1 holds the notice n1
    And the notice n1 is for the milestone m2
    And the notices service returns the notice n1

  @g3 @r3
  Scenario: A milestone announced is not kept in the mailbox of a participant that does not follow it
    Given a mailbox m1
    And a participant p1
    And the participant p1 has the mailbox m1
    And the mailbox m1 holds no subscription
    And a context c1
    And a milestone m2
    And a notice n1
    And the mailbox m1 holds the notice n1
    When the context c1 announces the milestone m2
    Then the notices service does not keep the notice n1

  @g4 @r4
  Scenario: A milestone announced with a key is kept as a notice that has the key
    Given a mailbox m1
    And a participant p1
    And the participant p1 has the mailbox m1
    And a subscription s1
    And a milestone m2
    And the subscription s1 is to the milestone m2
    And the mailbox m1 holds the subscription s1
    And a context c1
    And a key k1
    When the context c1 announces the milestone m2 with the key k1
    Then the notices service keeps the notice n1
    And the mailbox m1 holds the notice n1
    And the notice n1 has the key k1
    And the notices service returns the notice n1

  @g5 @r5
  Scenario: A milestone announced again with the key of a notice is kept once
    Given a mailbox m1
    And a participant p1
    And the participant p1 has the mailbox m1
    And a key k1
    And a notice n1
    And the notice n1 has the key k1
    And the mailbox m1 holds the notice n1
    And a context c1
    And a milestone m2
    And a notice n2
    And the mailbox m1 holds the notice n2
    When the context c1 announces the milestone m2 with the key k1
    Then the notices service does not keep the notice n2
