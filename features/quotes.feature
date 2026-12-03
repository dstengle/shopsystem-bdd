# generated from spec/capabilities/quotes.md by features generate; do not edit
Feature: Quotes
  Narrator: a session

  @g1 @r1
  Scenario: A message quoted is kept as a quote
    Given a session s1
    And a message m1
    When the session s1 quotes the message m1
    Then the conversation service keeps the quote q1
    And the quote q1 is from the session s1
    And the quote q1 cites the message m1

  @g2 @r2
  Scenario: A prompt keeps the session's transcript for quoting
    Given a session s1
    When the person prompts the session s1
    Then the conversation service keeps the transcript t1
    And the session s1 has the transcript t1

  @g3 @r3
  Scenario: A quote read gives the messages it cites
    Given a quote q1
    And a message m1
    And the quote q1 cites the message m1
    And a message m2
    And the quote q1 cites the message m2
    And a message m3
    And the quote q1 does not cite the message m3
    When the person reads the quote q1
    Then the conversation service returns the message m1
    And the conversation service returns the message m2
    And the conversation service does not return the message m3

  @g4 @r4
  Scenario: A queued message quoted is kept as a quote
    Given a session s1
    And a queued message q1
    When the session s1 quotes the queued message q1
    Then the conversation service keeps the quote q2
    And the quote q2 cites the queued message q1
    And the conversation service returns the quote q2

  @g5 @r5
  Scenario: A message quoted at the shop folder is kept in the record context
    Given a session s1
    And a shop folder s2
    And the session s1 works in the shop folder s2
    And a record context r1
    And the record context r1 records the shop folder s2
    And a message m1
    When the session s1 quotes the message m1
    Then the conversation service keeps the quote q1
    And the quote q1 cites the message m1
    And the record context r1 holds the quote q1

  @g6 @r6
  Scenario: A layout file's shop directory holds a quote
    Given a shop directory s1
    And a layout file l1
    And the layout file l1 has the shop directory s1
    And a context folder c1
    And the context folder c1 holds the layout file l1
    And a session s2
    And a message m1
    When the session s2 quotes the message m1
    Then the layout file l1 has the shop directory s3
    And the conversation service keeps the quote q1
    And the shop directory s3 holds the quote q1
