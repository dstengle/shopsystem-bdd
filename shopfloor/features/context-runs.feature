# generated from spec/capabilities/context-runs.md by features generate; do not edit
Feature: Context runs
  Narrator: the context service

  @g1 @r1
  Scenario: A transaction a context runs is accepted
    Given a transaction t1
    When the context service runs the transaction t1
    Then the context service answers the transaction t1 with the status `accepted`

  @g2 @r2
  Scenario: An accepted transaction has its design kept as a design-decision
    Given a transaction t1
    And the status of the transaction t1 is `accepted`
    And the context service answers the transaction t1
    When the transactions service completes the request to answer the transaction t1
    Then the context service designs the transaction t1

  @g3 @r3
  Scenario: A transaction whose answer is refused ends its run, named
    Given a transaction t1
    And the context service answers the transaction t1
    And the context service runs the transaction t1
    When the transactions service refuses the request to answer the transaction t1
    Then the context service refuses the request to run the transaction t1
    And the context service names the transaction t1

  @g4 @r4
  Scenario: A designed transaction has the items that serve it shaped from its design-decision
    Given a transaction t1
    And the context service designs the transaction t1
    When the designers service completes the request to design the transaction t1 and returns a design-decision d1
    Then the context service shapes the transaction t1 with the design-decision d1

  @g5 @r5
  Scenario: A transaction whose design fails ends its run, named
    Given a transaction t1
    And the context service designs the transaction t1
    And the context service runs the transaction t1
    When the designers service fails the request to design the transaction t1
    Then the context service refuses the request to run the transaction t1
    And the context service names the transaction t1

  @g6 @r6
  Scenario: A transaction whose items are shaped has a batch opened
    Given a transaction t1
    And the context service shapes the transaction t1
    When the shapers service completes the request to shape the transaction t1
    Then the context service opens the batch b1

  @g7 @r7
  Scenario: A transaction whose shaping fails ends its run, named
    Given a transaction t1
    And the context service shapes the transaction t1
    And the context service runs the transaction t1
    When the shapers service fails the request to shape the transaction t1
    Then the context service refuses the request to run the transaction t1
    And the context service names the transaction t1

  @g8 @r8
  Scenario: A batch a context run opens is run
    Given a batch b1
    And the context service opens the batch b1
    When the batches service completes the request to open the batch b1
    Then the context service runs the batch b1

  @g9 @r9
  Scenario: A batch refused its opening ends the run of the transaction, named
    Given a transaction t1
    And the status of the transaction t1 is `accepted`
    And a batch b1
    And the context service opens the batch b1
    And the context service runs the transaction t1
    When the batches service refuses the request to open the batch b1
    Then the context service refuses the request to run the transaction t1
    And the context service names the transaction t1

  @g10 @r10
  Scenario: A batch run done while an item that serves the transaction is not delivered has another batch opened
    Given a transaction t1
    And the status of the transaction t1 is `accepted`
    And an item i1
    And the status of the item i1 is not `delivered`
    And the item i1 serves the transaction t1
    And a batch b1
    And the context service runs the batch b1
    When the batches service completes the request to run the batch b1
    Then the context service opens the batch b2

  @g11 @r11
  Scenario: A batch run done once every item that serves the transaction is delivered delivers the transaction with its resolution
    Given a transaction t1
    And the status of the transaction t1 is `accepted`
    And an item i1
    And the item i1 serves the transaction t1
    And the status of the item i1 is `delivered`
    And a batch b1
    And the context service runs the batch b1
    When the batches service completes the request to run the batch b1
    Then the context service delivers the transaction t1 with the resolution r2

  @g12 @r12
  Scenario: A batch run refused ends the run of the transaction, naming the batch
    Given a transaction t1
    And the status of the transaction t1 is `accepted`
    And a batch b1
    And the context service runs the batch b1
    And the context service runs the transaction t1
    When the batches service refuses the request to run the batch b1
    Then the context service refuses the request to run the transaction t1
    And the context service names the batch b1

  @g13 @r13
  Scenario: A transaction delivered ends its run
    Given a transaction t1
    And the context service delivers the transaction t1
    And the context service runs the transaction t1
    When the transactions service completes the request to deliver the transaction t1
    Then the context service completes the request to run the transaction t1

  @g14 @r14
  Scenario: A transaction whose delivery is refused ends its run, named
    Given a transaction t1
    And the context service delivers the transaction t1
    And the context service runs the transaction t1
    When the transactions service refuses the request to deliver the transaction t1
    Then the context service refuses the request to run the transaction t1
    And the context service names the transaction t1

  @g15 @r15
  Scenario: A transaction a bounded context receives is run
    Given a transaction t1
    When the person receives the transaction t1
    Then the context service runs the transaction t1
    And the context service completes this request
