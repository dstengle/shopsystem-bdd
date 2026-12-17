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
