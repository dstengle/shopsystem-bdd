# generated from spec/capabilities/mail-client.md by features generate; do not edit
Feature: Mail client
  Narrator: the person

  @g1 @r1
  Scenario: Starting the mail client returns the subject of every conversation kept
    Given a mail client m1
    And a conversation c1
    And a conversation c2
    When the person starts the mail client m1
    Then the mail client service returns the subject s1
    And the conversation c1 has the subject s1
    And the mail client service returns the subject s2
    And the conversation c2 has the subject s2

  @g2 @r2
  Scenario: A conversation started in the mail client is kept and returned
    Given a mail client m1
    And a subject s1
    When the person starts a conversation c1 in the mail client m1 with the subject s1
    Then the mail client service keeps the conversation c1
    And the mail client service returns the conversation c1

  @g3 @r3
  Scenario: A conversation started in the mail client without a subject is refused
    Given a mail client m1
    When the person starts a conversation c1 in the mail client m1 without a subject
    Then the mail client service refuses this request
    And the mail client service names the subject s1
    And the conversation c1 has the subject s1

  @g4 @r4
  Scenario: A message written in the mail client is kept in the conversation it shows with the answer that follows it
    Given a mail client m1
    And a conversation c1
    And the mail client m1 shows the conversation c1
    And a message m2
    When the person writes the message m2 in the mail client m1
    Then the conversation c1 holds the message m2
    And the mail client service keeps the message m2
    And the mail client service returns the answer a1
    And the answer a1 follows the message m2
    And the mail client service keeps the answer a1

  @g5 @r5
  Scenario: A conversation opened in the mail client is returned whole
    Given a conversation c1
    And a mail client m1
    And a subject s1
    And the conversation c1 has the subject s1
    And a message m2
    And the conversation c1 holds the message m2
    And a message m3
    And the conversation c1 holds the message m3
    And a message m4
    And the conversation c1 does not hold the message m4
    When the person opens the conversation c1 in the mail client m1
    Then the mail client service returns the subject s1
    And the mail client service returns the message m2
    And the mail client service returns the message m3
    And the mail client service does not return the message m4
