# generated from spec/capabilities/mail-client.md by features generate; do not edit
Feature: Mail client
  Narrator: the person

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

  @g7 @r7
  Scenario: An answer that lands in a conversation the mail client does not show is kept there and marks the conversation unread
    Given a mail client m1
    And a conversation c1
    And the mail client m1 shows the conversation c1
    And an agent a1
    And a message m2
    And a conversation c2
    When the agent a1 answers the message m2 in the conversation c2
    Then the conversation c2 holds the message m2
    And the mail client service keeps the answer a2
    And the answer a2 follows the message m2
    And the mail client service sets the status of the conversation c2 to `unread`

  @g8 @r8
  Scenario: An answer that lands in the conversation the mail client shows is kept and returned
    Given a mail client m1
    And a conversation c1
    And the mail client m1 shows the conversation c1
    And an agent a1
    And a message m2
    When the agent a1 answers the message m2 in the conversation c1
    Then the conversation c1 holds the message m2
    And the mail client service keeps the answer a2
    And the answer a2 follows the message m2
    And the mail client service returns the answer a2

  @g9 @r9
  Scenario: Opening an unread conversation in the mail client marks it read
    Given a conversation c1
    And the status of the conversation c1 is `unread`
    And a mail client m1
    When the person opens the conversation c1 in the mail client m1
    Then the mail client service sets the status of the conversation c1 to `read`

  @g10 @r10
  Scenario: A message written in the mail client is kept and the answer to it is shown on its way
    Given a mail client m1
    And a conversation c1
    And the mail client m1 shows the conversation c1
    And a message m2
    When the person writes the message m2 in the mail client m1
    Then the conversation c1 holds the message m2
    And the mail client service keeps the message m2
    And the mail client service sets the progress of the conversation c1 to `answering`
    And the mail client service returns the progress of the conversation c1

  @g11 @r11
  Scenario: A conversation opened in the mail client is returned whole with the progress of every conversation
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
    And a conversation c2
    And a conversation c3
    When the person opens the conversation c1 in the mail client m1
    Then the mail client service returns the subject s1
    And the mail client service returns the message m2
    And the mail client service returns the message m3
    And the mail client service does not return the message m4
    And the mail client service returns the progress of the conversation c2
    And the mail client service returns the progress of the conversation c3

  @g12 @r12
  Scenario: Starting the mail client returns the subject, the last message, the status and the progress of every conversation
    Given a mail client m1
    And a conversation c1
    And a conversation c2
    And a conversation c3
    And a conversation c4
    And a conversation c5
    And a conversation c6
    And a conversation c7
    And a conversation c8
    When the person starts the mail client m1
    Then the mail client service returns the subject s1
    And the conversation c1 has the subject s1
    And the mail client service returns the subject s2
    And the conversation c2 has the subject s2
    And the mail client service returns the last message l1
    And the conversation c3 has the last message l1
    And the mail client service returns the last message l2
    And the conversation c4 has the last message l2
    And the mail client service returns the status of the conversation c5
    And the mail client service returns the status of the conversation c6
    And the mail client service returns the progress of the conversation c7
    And the mail client service returns the progress of the conversation c8

  @g13 @r13
  Scenario: An answer that lands in a conversation ends the answer on its way
    Given a conversation c1
    And the progress of the conversation c1 is `answering`
    And an agent a1
    And a message m1
    When the agent a1 answers the message m1 in the conversation c1
    Then the mail client service sets the progress of the conversation c1 to `idle`

  @g14 @r14
  Scenario: An agent program that fails on a message ends the answer on its way and is named
    Given a message m1
    And a conversation c1
    When the agent program fails on the message m1 in the conversation c1
    Then the mail client service sets the progress of the conversation c1 to `idle`
    And the mail client service names the agent program

  @g15 @r15
  Scenario: An answer that lands in a conversation no mail client shows is kept there and marks the conversation unread
    Given a conversation c1
    And no mail client shows the conversation c1
    And an agent a1
    And a message m1
    When the agent a1 answers the message m1 in the conversation c1
    Then the conversation c1 holds the message m1
    And the mail client service keeps the answer a2
    And the answer a2 follows the message m1
    And the mail client service sets the status of the conversation c1 to `unread`

  @g16 @r16
  Scenario: A conversation filed in a folder in the mail client is kept in the folder
    Given a conversation c1
    And a mail client m1
    And a folder f1
    When the person files the conversation c1 in the mail client m1 with the folder f1
    Then the folder f1 holds the conversation c1
    And the mail client service keeps the conversation c1

  @g17 @r17
  Scenario: A conversation filed again in another folder is moved to that folder
    Given a conversation c1
    And a folder f1
    And the folder f1 holds the conversation c1
    And a mail client m1
    And a folder f2
    When the person files the conversation c1 in the mail client m1 with the folder f2
    Then the folder f2 holds the conversation c1
    And the mail client service keeps the conversation c1

  @g18 @r18
  Scenario: Filing a conversation without a folder is refused
    Given a conversation c1
    And a mail client m1
    When the person files the conversation c1 in the mail client m1 without a folder
    Then the mail client service refuses this request
    And the mail client service names the folder

  @g19 @r19
  Scenario: Listing a folder returns the subject, the last message, the status and the progress of every conversation in it
    Given a mail client m1
    And a folder f1
    And a conversation c1
    And the folder f1 holds the conversation c1
    And a conversation c2
    And the folder f1 holds the conversation c2
    And a conversation c3
    And the folder f1 holds the conversation c3
    And a conversation c4
    And the folder f1 holds the conversation c4
    And a conversation c5
    And the folder f1 holds the conversation c5
    And a conversation c6
    And the folder f1 holds the conversation c6
    And a conversation c7
    And the folder f1 holds the conversation c7
    And a conversation c8
    And the folder f1 holds the conversation c8
    When the person lists the conversations in the mail client m1 with the folder f1
    Then the mail client service returns the subject s1
    And the conversation c1 has the subject s1
    And the mail client service returns the subject s2
    And the conversation c2 has the subject s2
    And the mail client service returns the last message l1
    And the conversation c3 has the last message l1
    And the mail client service returns the last message l2
    And the conversation c4 has the last message l2
    And the mail client service returns the status of the conversation c5
    And the mail client service returns the status of the conversation c6
    And the mail client service returns the progress of the conversation c7
    And the mail client service returns the progress of the conversation c8

  @g20 @r20
  Scenario: Listing a folder that holds no conversation returns none
    Given a folder f1
    And the folder f1 holds no conversation
    And a mail client m1
    When the person lists the conversations in the mail client m1 with the folder f1
    Then the mail client service does not return a conversation

  @g21 @r21
  Scenario: Listing the inbox returns the subject, the last message, the status and the progress of every conversation in no folder
    Given a mail client m1
    And a conversation c1
    And no folder holds the conversation c1
    And a conversation c2
    And no folder holds the conversation c2
    And a conversation c3
    And no folder holds the conversation c3
    And a conversation c4
    And no folder holds the conversation c4
    And a conversation c5
    And no folder holds the conversation c5
    And a conversation c6
    And no folder holds the conversation c6
    And a conversation c7
    And no folder holds the conversation c7
    And a conversation c8
    And no folder holds the conversation c8
    When the person lists the conversations in the mail client m1 without a folder
    Then the mail client service returns the subject s1
    And the conversation c1 has the subject s1
    And the mail client service returns the subject s2
    And the conversation c2 has the subject s2
    And the mail client service returns the last message l1
    And the conversation c3 has the last message l1
    And the mail client service returns the last message l2
    And the conversation c4 has the last message l2
    And the mail client service returns the status of the conversation c5
    And the mail client service returns the status of the conversation c6
    And the mail client service returns the progress of the conversation c7
    And the mail client service returns the progress of the conversation c8
