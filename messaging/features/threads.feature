# generated from spec/capabilities/threads.md by features generate; do not edit
Feature: Threads
  Narrator: the person

  @g1 @r1
  Scenario: Listing the threads returns a listing of every conversation the participant is in, with each subject
    Given a participant p1
    And a listing l1
    And the participant p1 has the listing l1
    And a conversation c1
    And the conversation c1 is with the participant p1
    And a conversation c2
    And the conversation c2 is with the participant p1
    And a conversation c3
    And the conversation c3 is not with the participant p1
    And a conversation c4
    And the conversation c4 is with the participant p1
    And a conversation c5
    And the conversation c5 is with the participant p1
    When the participant p1 lists the threads
    Then the threads service returns the listing l1
    And the listing l1 holds the conversation c1
    And the listing l1 holds the conversation c2
    And the listing l1 does not hold the conversation c3
    And the threads service returns the subject s1
    And the conversation c4 has the subject s1
    And the threads service returns the subject s2
    And the conversation c5 has the subject s2

  @g2 @r2
  Scenario: Searching the threads by a subject returns every conversation the participant is in that has the subject
    Given a participant p1
    And a subject s1
    And a conversation c1
    And the conversation c1 is with the participant p1
    And the conversation c1 has the subject s1
    And a conversation c2
    And the conversation c2 is with the participant p1
    And the conversation c2 has the subject s1
    And a conversation c3
    And the conversation c3 is with the participant p1
    And the conversation c3 does not have the subject s1
    When the participant p1 searches the threads with the subject s1
    Then the threads service returns the conversation c1
    And the threads service returns the conversation c2
    And the threads service does not return the conversation c3

  @g3 @r3
  Scenario: Searching the threads by a correspondent returns every conversation with the correspondent in the participant's mailbox
    Given a conversation c1
    And a correspondent c2
    And the conversation c1 is with the correspondent c2
    And a mailbox m1
    And the mailbox m1 holds the conversation c1
    And a participant p1
    And the participant p1 has the mailbox m1
    When the participant p1 searches the threads with the correspondent c2
    Then the threads service returns the conversation c1

  @g4 @r4
  Scenario: Searching the threads by a phrase returns every conversation the participant is in whose messages contain the phrase
    Given a participant p1
    And a phrase p2
    And a conversation c1
    And a message m1
    And the conversation c1 is with the participant p1
    And the message m1 contains the phrase p2
    And the conversation c1 holds the message m1
    And a conversation c2
    And a message m2
    And the conversation c2 is with the participant p1
    And the message m2 contains the phrase p2
    And the conversation c2 holds the message m2
    And a conversation c3
    And a message m3
    And the conversation c3 is with the participant p1
    And the message m3 contains the phrase p2
    And the conversation c3 does not hold the message m3
    When the participant p1 searches the threads with the phrase p2
    Then the threads service returns the conversation c1
    And the threads service returns the conversation c2
    And the threads service does not return the conversation c3

  @g5 @r5
  Scenario: Reading a thread returns the conversation and every message in it
    Given a participant p1
    And a conversation c1
    And a message m1
    And the conversation c1 holds the message m1
    And a message m2
    And the conversation c1 holds the message m2
    And a message m3
    And the conversation c1 does not hold the message m3
    When the participant p1 reads the conversation c1
    Then the threads service returns the conversation c1
    And the threads service returns the message m1
    And the threads service returns the message m2
    And the threads service does not return the message m3

  @g6 @r6
  Scenario: A conversation a listing does not hold is found by search and kept, never taken for removed
    Given a conversation c1
    And a participant p1
    And the conversation c1 is with the participant p1
    And a mailbox m1
    And the mailbox m1 holds the conversation c1
    And a listing l1
    And the participant p1 has the listing l1
    And the listing l1 does not hold the conversation c1
    And a subject s1
    And the conversation c1 has the subject s1
    When the participant p1 searches the threads with the subject s1
    Then the threads service returns the conversation c1
    And the mailbox m1 holds the conversation c1
    And the threads service keeps the conversation c1
