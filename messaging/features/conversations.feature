# generated from spec/capabilities/conversations.md by features generate; do not edit
Feature: Conversations
  Narrator: the person

  @g1 @r1
  Scenario: Starting a conversation with a subject keeps it
    Given a subject s1
    When the person starts a conversation c1 with the subject s1
    Then the conversations service keeps the conversation c1
    And the conversations service returns the conversation c1

  @g2 @r2
  Scenario: A conversation started without a subject is refused
    When the person starts a conversation c1 without a subject
    Then the conversations service refuses this request
    And the conversations service names the subject s1
    And the conversation c1 has the subject s1

  @g3 @r3
  Scenario: Writing a message keeps it and the answer that follows it in the conversation
    Given a message m1
    And a conversation c1
    When the person writes the message m1 in the conversation c1
    Then the conversation c1 holds the message m1
    And the conversations service keeps the message m1
    And the conversations service returns the answer a1
    And the answer a1 follows the message m1
    And the conversations service keeps the answer a1

  @g4 @r4
  Scenario: Listing the conversations returns the subject of each
    Given a conversation c1
    And a conversation c2
    When the person lists the conversations
    Then the conversations service returns the subject s1
    And the conversation c1 has the subject s1
    And the conversations service returns the subject s2
    And the conversation c2 has the subject s2

  @g5 @r5
  Scenario: Opening a conversation returns it whole
    Given a conversation c1
    And a message m1
    And the conversation c1 holds the message m1
    And a message m2
    And the conversation c1 holds the message m2
    And a message m3
    And the conversation c1 does not hold the message m3
    When the person opens the conversation c1
    Then the conversations service returns the conversation c1
    And the conversations service returns the message m1
    And the conversations service returns the message m2
    And the conversations service does not return the message m3
