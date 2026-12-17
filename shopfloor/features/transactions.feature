# generated from spec/capabilities/transactions.md by features generate; do not edit
Feature: Transactions
  Narrator: the product service

  @g1 @r1
  Scenario: A transaction opened for a slice is kept open
    Given a transaction t1
    And a slice s1
    And the transaction t1 is for the slice s1
    When the product service opens the transaction t1
    Then the status of the transaction t1 is `open`
    And the transactions service keeps the transaction t1
    And the transactions service completes this request

  @g2 @r2
  Scenario: The state of a transaction is read through the port alone
    Given a transaction t1
    When the product service reads the state of the transaction t1
    Then the transactions service returns the transaction t1

  @g3 @r3
  Scenario: An open transaction answered with an acceptance is accepted
    Given a transaction t1
    And the status of the transaction t1 is `open`
    When the context service answers the transaction t1 with the status `accepted`
    Then the transactions service sets the status of the transaction t1 to `accepted`
    And the transactions service completes this request

  @g4 @r4
  Scenario: An open transaction answered with a counter is countered and keeps its reason
    Given a transaction t1
    And the status of the transaction t1 is `open`
    And a reason r1
    When the context service answers the transaction t1 with the reason r1 and the status `countered`
    Then the transactions service sets the status of the transaction t1 to `countered`
    And the transactions service keeps the reason r2
    And the transaction t1 has the reason r2
    And the transactions service completes this request

  @g5 @r5
  Scenario: A counter without a reason is refused, naming the reason
    Given a transaction t1
    When the context service answers the transaction t1 with the status `countered` and without a reason
    Then the transactions service refuses this request
    And the transactions service names the reason r1
    And the transaction t1 has the reason r1

  @g6 @r6
  Scenario: A transaction answered once is not answered again
    Given a transaction t1
    And the status of the transaction t1 is not `open`
    When the context service answers the transaction t1
    Then the transactions service refuses this request
    And the transactions service names the transaction t1
    And the transactions service names the status of the transaction t1

  @g7 @r7
  Scenario: An accepted transaction delivered is delivered and keeps its resolution
    Given a transaction t1
    And the status of the transaction t1 is `accepted`
    And a resolution r1
    When the context service delivers the transaction t1 with the resolution r1
    Then the transactions service sets the status of the transaction t1 to `delivered`
    And the transactions service keeps the resolution r2
    And the transaction t1 has the resolution r2
    And the transactions service completes this request

  @g8 @r8
  Scenario: A transaction not accepted is not delivered
    Given a transaction t1
    And the status of the transaction t1 is not `accepted`
    When the context service delivers the transaction t1
    Then the transactions service refuses this request
    And the transactions service names the transaction t1
    And the transactions service names the status of the transaction t1
