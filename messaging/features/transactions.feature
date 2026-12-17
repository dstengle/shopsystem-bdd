# generated from spec/capabilities/transactions.md by features generate; do not edit
Feature: Transactions
  Narrator: the person

  @g1 @r1
  Scenario: A transaction opened for a work is kept in the recipient's mailbox with its opening message and is open
    Given a context c1
    And a work w1
    And a recipient r1
    When the context c1 opens a transaction for the work w1 with the recipient r1
    Then the recipient r1 has the mailbox m1
    And the transactions service keeps the transaction t1
    And the mailbox m1 holds the transaction t1
    And the transactions service keeps the transaction message t2
    And the transaction t1 holds the transaction message t2
    And the transactions service sets the type of the transaction message t2 to `opening`
    And the transactions service sets the state of the transaction t1 to `open`
    And the transaction t1 serves the work w1
    And the transactions service returns the transaction t1

  @g2 @r2
  Scenario: A transaction opened with a key holds the key
    Given a context c1
    And a work w1
    And a recipient r1
    And a key k1
    When the context c1 opens a transaction for the work w1 with the recipient r1 and the key k1
    Then the recipient r1 has the mailbox m1
    And the transactions service keeps the transaction t1
    And the mailbox m1 holds the transaction t1
    And the transactions service sets the state of the transaction t1 to `open`
    And the transaction t1 has the key k1
    And the transactions service returns the transaction t1

  @g3 @r3
  Scenario: An open retried with the key of a transaction returns that transaction and opens no other
    Given a key k1
    And a transaction t1
    And the transaction t1 has the key k1
    And a context c1
    And a work w1
    And a recipient r1
    When the context c1 opens a transaction for the work w1 with the recipient r1 and the key k1
    Then the transactions service returns the transaction t1
    And the transactions service does not keep a transaction

  @g4 @r4
  Scenario: An open with no recipient is refused
    Given a context c1
    And a work w1
    When the context c1 opens a transaction for the work w1 without a recipient
    Then the transactions service refuses this request
    And the transactions service names the recipient

  @g5 @r5
  Scenario: The recipient accepting an open transaction keeps an acceptance and makes it accepted
    Given a transaction t1
    And the state of the transaction t1 is `open`
    And a recipient r1
    And the transaction t1 has the recipient r1
    When the recipient r1 accepts the transaction t1
    Then the transactions service keeps the transaction message t2
    And the transaction t1 holds the transaction message t2
    And the transactions service sets the type of the transaction message t2 to `acceptance`
    And the transactions service sets the state of the transaction t1 to `accepted`

  @g6 @r6
  Scenario: Accepting a countered transaction keeps an acceptance and makes it accepted
    Given a transaction t1
    And the state of the transaction t1 is `countered`
    And a context c1
    When the context c1 accepts the transaction t1
    Then the transactions service keeps the transaction message t2
    And the transaction t1 holds the transaction message t2
    And the transactions service sets the type of the transaction message t2 to `acceptance`
    And the transactions service sets the state of the transaction t1 to `accepted`

  @g7 @r7
  Scenario: The recipient countering an open transaction keeps a counter-offer and makes it countered
    Given a transaction t1
    And the state of the transaction t1 is `open`
    And a recipient r1
    And the transaction t1 has the recipient r1
    And a message m1
    When the recipient r1 counters the transaction t1 with the message m1
    Then the transactions service keeps the transaction message t2
    And the transaction t1 holds the transaction message t2
    And the transactions service sets the type of the transaction message t2 to `counter-offer`
    And the transactions service sets the state of the transaction t1 to `countered`

  @g8 @r8
  Scenario: The recipient delivering an accepted transaction keeps a delivery and makes it delivered
    Given a transaction t1
    And the state of the transaction t1 is `accepted`
    And a recipient r1
    And the transaction t1 has the recipient r1
    And a message m1
    When the recipient r1 delivers the transaction t1 with the message m1
    Then the transactions service keeps the transaction message t2
    And the transaction t1 holds the transaction message t2
    And the transactions service sets the type of the transaction message t2 to `delivery`
    And the transactions service sets the state of the transaction t1 to `delivered`

  @g9 @r9
  Scenario: Delivering a transaction that is not accepted is refused
    Given a transaction t1
    And the state of the transaction t1 is not `accepted`
    And a context c1
    When the context c1 delivers the transaction t1
    Then the transactions service refuses this request
    And the transactions service names the transaction t1

  @g10 @r10
  Scenario: Withdrawing a transaction not delivered keeps a withdrawal and makes it withdrawn
    Given a transaction t1
    And the state of the transaction t1 is not `delivered`
    And a context c1
    When the context c1 withdraws the transaction t1
    Then the transactions service keeps the transaction message t2
    And the transaction t1 holds the transaction message t2
    And the transactions service sets the type of the transaction message t2 to `withdrawal`
    And the transactions service sets the state of the transaction t1 to `withdrawn`

  @g11 @r11
  Scenario: Cancelling a work withdraws every transaction that serves it and is not delivered
    Given a transaction t1
    And a work w1
    And the transaction t1 serves the work w1
    And the state of the transaction t1 is not `delivered`
    And a context c1
    When the context c1 cancels the work w1
    Then the transactions service sets the state of the transaction t1 to `withdrawn`

  @g12 @r12
  Scenario: Listing the transactions of a work returns each with its state
    Given a context c1
    And a work w1
    And a transaction t1
    And the transaction t1 serves the work w1
    And a transaction t2
    And the transaction t2 serves the work w1
    And a transaction t3
    And the transaction t3 does not serve the work w1
    And a transaction t4
    And the transaction t4 serves the work w1
    And a transaction t5
    And the transaction t5 serves the work w1
    When the context c1 lists the transactions of the work w1
    Then the transactions service returns the transaction t1
    And the transactions service returns the transaction t2
    And the transactions service does not return the transaction t3
    And the transactions service returns the state of the transaction t4
    And the transactions service returns the state of the transaction t5

  @g13 @r13
  Scenario: A transaction opened in the mail client is shown as a conversation with its state
    Given a conversation c1
    And a transaction t1
    And the transaction t1 has the conversation c1
    And a mail client m1
    And a transaction message t2
    And the transaction t1 holds the transaction message t2
    And a transaction message t3
    And the transaction t1 holds the transaction message t3
    And a transaction message t4
    And the transaction t1 does not hold the transaction message t4
    When the person opens the conversation c1 in the mail client m1
    Then the mail client service returns the transaction message t2
    And the mail client service returns the transaction message t3
    And the mail client service does not return the transaction message t4
    And the mail client service returns the state of the transaction t1

  @g14 @r14
  Scenario: Accepting a transaction that is neither open nor countered is refused
    Given a transaction t1
    And the state of the transaction t1 is not `open`
    And the state of the transaction t1 is not `countered`
    And a context c1
    When the context c1 accepts the transaction t1
    Then the transactions service refuses this request
    And the transactions service names the transaction t1

  @g15 @r15
  Scenario: Countering a transaction that is not open is refused
    Given a transaction t1
    And the state of the transaction t1 is not `open`
    And a context c1
    And a message m1
    When the context c1 counters the transaction t1 with the message m1
    Then the transactions service refuses this request
    And the transactions service names the transaction t1
