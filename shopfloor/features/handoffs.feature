# generated from spec/capabilities/handoffs.md by features generate; do not edit
Feature: Handoffs
  Narrator: a session

  @g1 @r1
  Scenario: A handoff handed off keeps the summary, the live directives' number and both plugins
    Given a session s1
    And a handoff h1
    And a summary s2
    And a directive d1
    And the status of the directive d1 is `live`
    And a directive d2
    And the status of the directive d2 is `live`
    When the session s1 hands off the handoff h1 with the summary s2
    Then the conversation service keeps the handoff h2
    And the handoff h2 holds the summary s2
    And the conversation service keeps the number of directives whose status is `live`
    And the session s1 runs this plugin
    And the conversation service keeps this plugin
    And the conversation service keeps this installed plugin

  @g2 @r2
  Scenario: A handoff holds every batch that is neither merged nor abandoned
    Given a batch b1
    And the status of the batch b1 is not `merged`
    And the status of the batch b1 is not `abandoned`
    And a session s1
    And a handoff h1
    When the session s1 hands off the handoff h1
    Then the conversation service keeps the handoff h2
    And the handoff h2 holds the batch b1

  @g3 @r3
  Scenario: A handoff holds every item that waits on the person
    Given an item i1
    And the status of the item i1 is `needs-input`
    And a session s1
    And a handoff h1
    When the session s1 hands off the handoff h1
    Then the conversation service keeps the handoff h2
    And the handoff h2 holds the item i1

  @g5 @r5
  Scenario: A newer handoff supersedes the open one
    Given an earlier handoff e1
    And the status of the earlier handoff e1 is `open`
    And a session s1
    And a handoff h1
    When the session s1 hands off the handoff h1
    Then the conversation service sets the status of the earlier handoff e1 to `superseded`
    And the conversation service keeps the handoff h1

  @g6 @r6
  Scenario: A session that starts is told the open handoff
    Given a handoff h1
    And the status of the handoff h1 is `open`
    And a session s1
    When the session s1 starts
    Then the conversation service notifies the session s1 of the handoff h1

  @g7 @r7
  Scenario: An open handoff taken up becomes taken
    Given a handoff h1
    And the status of the handoff h1 is `open`
    And a session s1
    When the session s1 takes up the handoff h1
    Then the conversation service sets the status of the handoff h1 to `taken`
    And the conversation service keeps the handoff h1

  @g8 @r8
  Scenario: A handoff that is not open is not taken up
    Given a handoff h1
    And the status of the handoff h1 is not `open`
    And a session s1
    When the session s1 takes up the handoff h1
    Then the conversation service refuses this request
    And the conversation service names the handoff h1

  @g10 @r10
  Scenario: A handoff that does not exist is not taken up
    Given a handoff h1
    And the handoff h1 does not exist
    And a session s1
    When the session s1 takes up the handoff h1
    Then the conversation service refuses this request
    And the conversation service names the handoff h1

  @g11 @r11
  Scenario: A handoff holds every started epic and its numbers of items not delivered and withdrawn
    Given an epic e1
    And the status of the epic e1 is `started`
    And a session s1
    And a handoff h1
    And an item i1
    And the epic e1 holds the item i1
    And the status of the item i1 is not `delivered`
    And an item i2
    And the epic e1 holds the item i2
    And the status of the item i2 is not `delivered`
    And an item i3
    And the epic e1 holds the item i3
    And the status of the item i3 is `withdrawn`
    And an item i4
    And the epic e1 holds the item i4
    And the status of the item i4 is `withdrawn`
    When the session s1 hands off the handoff h1
    Then the conversation service keeps the handoff h2
    And the handoff h2 holds the epic e1
    And the conversation service keeps the number of items in the epic e1 whose status is not `delivered`
    And the conversation service keeps the number of items in the epic e1 whose status is `withdrawn`
