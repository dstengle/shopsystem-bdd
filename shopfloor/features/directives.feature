# generated from spec/capabilities/directives.md by features generate; do not edit
Feature: Directives
  Narrator: a session

  @g1 @r1
  Scenario: A directive given is kept with its quote
    Given a session s1
    And a directive d1
    When the session s1 gives the directive d1
    Then the quote q1 cites the message m1
    And the conversation service keeps the directive d2
    And the directive d2 has the quote q1

  @g3 @r3
  Scenario: A live directive promoted to an item becomes promoted
    Given a directive d1
    And the status of the directive d1 is `live`
    And a session s1
    And an item i1
    When the session s1 promotes the directive d1 to the item i1
    Then the conversation service sets the status of the directive d1 to `promoted`
    And the conversation service keeps the directive d1

  @g4 @r4
  Scenario: A live directive dropped with its reason becomes dropped
    Given a directive d1
    And the status of the directive d1 is `live`
    And a session s1
    And a reason r1
    When the session s1 drops the directive d1 with the reason r1
    Then the conversation service sets the status of the directive d1 to `dropped`
    And the conversation service keeps the directive d1

  @g5 @r5
  Scenario: A directive that is not live is not promoted
    Given a directive d1
    And the status of the directive d1 is not `live`
    And a session s1
    And an item i1
    When the session s1 promotes the directive d1 to the item i1
    Then the conversation service refuses this request
    And the conversation service names the directive d1

  @g7 @r7
  Scenario: A directive that is not live is not dropped
    Given a directive d1
    And the status of the directive d1 is not `live`
    And a session s1
    And a reason r1
    When the session s1 drops the directive d1 with the reason r1
    Then the conversation service refuses this request
    And the conversation service names the directive d1

  @g8 @r8
  Scenario: A directive given at the shop folder is kept in the record context
    Given a session s1
    And a shop folder s2
    And the session s1 works in the shop folder s2
    And a record context r1
    And the record context r1 records the shop folder s2
    And a directive d1
    When the session s1 gives the directive d1
    Then the record context r1 holds the directive d1
    And the conversation service keeps the directive d1

  @g9 @r9
  Scenario: A layout file's shop directory holds a given directive
    Given a shop directory s1
    And a layout file l1
    And the layout file l1 has the shop directory s1
    And a context folder c1
    And the context folder c1 holds the layout file l1
    And a session s2
    And a directive d1
    When the session s2 gives the directive d1
    Then the layout file l1 has the shop directory s3
    And the conversation service keeps the directive d2
    And the shop directory s3 holds the directive d2

  @g11 @r11
  Scenario: A session that starts with more than ten live directives is told the directive review
    Given a directive d1
    And the status of the directive d1 is `live`
    And a directive d2
    And the status of the directive d2 is `live`
    And a directive d3
    And the status of the directive d3 is `live`
    And a directive d4
    And the status of the directive d4 is `live`
    And a directive d5
    And the status of the directive d5 is `live`
    And a directive d6
    And the status of the directive d6 is `live`
    And a directive d7
    And the status of the directive d7 is `live`
    And a directive d8
    And the status of the directive d8 is `live`
    And a directive d9
    And the status of the directive d9 is `live`
    And a directive d10
    And the status of the directive d10 is `live`
    And a directive d11
    And the status of the directive d11 is `live`
    And a session s1
    When the session s1 starts
    Then the conversation service notifies the session s1 of the directive review

  @g12 @r12
  Scenario: A session that starts is told the directive review of a live directive past the directive age limit
    Given a directive d1
    And the status of the directive d1 is `live`
    And the directive d1 outlasts the directive age limit
    And a session s1
    When the session s1 starts
    Then the conversation service notifies the session s1 of the directive d1
    And the conversation service notifies the session s1 of the directive review

  @g13 @r13
  Scenario: A session that starts is told every live directive and the person their number
    Given a session s1
    And a directive d1
    And the status of the directive d1 is `live`
    And a directive d2
    And the status of the directive d2 is `live`
    And a directive d3
    And the status of the directive d3 is `live`
    And a directive d4
    And the status of the directive d4 is `live`
    When the session s1 starts
    Then the conversation service notifies the session s1 of the quote q1
    And the directive d1 has the quote q1
    And the conversation service notifies the session s1 of the quote q2
    And the directive d2 has the quote q2
    And the conversation service notifies the person of the number of directives whose status is `live`

  @g14 @r14
  Scenario: A directive is not promoted to an item that does not exist
    Given an item i1
    And the item i1 does not exist
    And a session s1
    And a directive d1
    When the session s1 promotes the directive d1 to the item i1
    Then the conversation service refuses this request
    And the conversation service names the item i1
