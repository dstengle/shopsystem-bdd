# generated from spec/capabilities/context-runs.md by features generate; do not edit
Feature: Context runs
  Narrator: the context service

  @g1 @r1
  Scenario: A transaction a context runs is accepted
    Given a transaction t1
    When the context service runs the transaction t1
    Then the context service answers the transaction t1 with the status `accepted`

  @g3 @r3
  Scenario: A transaction whose answer is refused ends its run, named
    Given a transaction t1
    And the context service answers the transaction t1
    And the context service runs the transaction t1
    When the transactions service refuses the request to answer the transaction t1
    Then the context service refuses the request to run the transaction t1
    And the context service names the transaction t1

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

  @g17 @r17
  Scenario: A transaction whose upstream use cases cannot be found ends its run, named
    Given a transaction t1
    And the context service finds the upstream use cases of the transaction t1
    And the context service runs the transaction t1
    When the context service fails the request to find the upstream use cases of the transaction t1
    Then the context service refuses the request to run the transaction t1
    And the context service names the transaction t1

  @g18 @r18
  Scenario: A transaction that needs no upstream transaction has the items that serve it shaped from its design-decision
    Given a transaction t1
    And the transaction t1 needs no transaction
    And the context service finds the upstream use cases of the transaction t1
    When the context service completes the request to find the upstream use cases of the transaction t1
    Then the transaction t1 has the design-decision d1
    And the context service shapes the transaction t1 with the design-decision d1

  @g19 @r19
  Scenario: A transaction that needs upstream transactions has every one of them opened, one to each upstream context
    Given a transaction t1
    And a transaction t2
    And the transaction t1 needs the transaction t2
    And the context service finds the upstream use cases of the transaction t1
    And a transaction t3
    And the transaction t1 needs the transaction t3
    And a transaction t4
    And the transaction t1 needs the transaction t4
    And a transaction t5
    And the transaction t1 does not need the transaction t5
    When the context service completes the request to find the upstream use cases of the transaction t1
    Then the context service opens the transaction t3
    And the context service opens the transaction t4
    And the context service does not open the transaction t5

  @g20 @r20
  Scenario: An upstream transaction opened has its state read
    Given a transaction t1
    And a transaction t2
    And the transaction t1 needs the transaction t2
    And the product service opens the transaction t2
    When the transactions service completes the request to open the transaction t2
    Then the context service reads the state of the transaction t2

  @g21 @r21
  Scenario: An open upstream transaction has its state read again
    Given a transaction t1
    And a transaction t2
    And the transaction t1 needs the transaction t2
    And the status of the transaction t2 is `open`
    And the context service reads the state of the transaction t2
    When the transactions service completes the request to read the state of the transaction t2
    Then the context service reads the state of the transaction t2

  @g23 @r23
  Scenario: A countered upstream transaction has the transaction that needs it designed again
    Given a transaction t1
    And a transaction t2
    And the transaction t1 needs the transaction t2
    And the status of the transaction t2 is `countered`
    And the context service reads the state of the transaction t2
    And a transaction t3
    And the transaction t3 needs the transaction t2
    And a transaction t4
    And the transaction t4 needs the transaction t2
    And a transaction t5
    And the transaction t5 does not need the transaction t2
    When the transactions service completes the request to read the state of the transaction t2
    Then the context service designs the transaction t3
    And the context service designs the transaction t4
    And the context service does not design the transaction t5

  @g28 @r28
  Scenario: A batch run done once every item that serves a transaction needing no upstream transaction is delivered delivers the transaction with its resolution
    Given a transaction t1
    And the status of the transaction t1 is `accepted`
    And an item i1
    And the item i1 serves the transaction t1
    And the status of the item i1 is `delivered`
    And the transaction t1 needs no transaction
    And a batch b1
    And the context service runs the batch b1
    When the batches service completes the request to run the batch b1
    Then the context service delivers the transaction t1 with the resolution r2

  @g29 @r29
  Scenario: A batch run done once every item that serves a transaction needing upstream transactions is delivered has the state of each of them read
    Given a transaction t1
    And the status of the transaction t1 is `accepted`
    And an item i1
    And the item i1 serves the transaction t1
    And the status of the item i1 is `delivered`
    And a transaction t2
    And the status of the transaction t2 is not `delivered`
    And the transaction t1 needs the transaction t2
    And a batch b1
    And the context service runs the batch b1
    And a transaction t3
    And the transaction t1 needs the transaction t3
    And a transaction t4
    And the transaction t1 needs the transaction t4
    And a transaction t5
    And the transaction t1 does not need the transaction t5
    When the batches service completes the request to run the batch b1
    Then the context service reads the state of the transaction t3
    And the context service reads the state of the transaction t4
    And the context service does not read the state of the transaction t5

  @g30 @r30
  Scenario: An accepted upstream transaction of a transaction whose items are built has its state read again
    Given a transaction t1
    And a transaction t2
    And the transaction t1 needs the transaction t2
    And the status of the transaction t2 is `accepted`
    And a test double t3
    And the transaction t2 has the test double t3
    And the context service reads the state of the transaction t2
    When the transactions service completes the request to read the state of the transaction t2
    Then the context service reads the state of the transaction t2

  @g31 @r31
  Scenario: A transaction whose items are built is integrated once every upstream transaction it needs is delivered
    Given a transaction t1
    And the transaction t1 needs no transaction
    And a transaction t2
    And the transaction t1 needs the transaction t2
    And a test double t3
    And the transaction t2 has the test double t3
    And the context service reads the state of the transaction t2
    And a transaction t4
    And the transaction t4 needs the transaction t2
    And a transaction t5
    And the transaction t5 needs the transaction t2
    And a transaction t6
    And the transaction t6 does not need the transaction t2
    When the transactions service completes the request to read the state of the transaction t2
    Then the context service integrates the transaction t4
    And the context service integrates the transaction t5
    And the context service does not integrate the transaction t6

  @g32 @r32
  Scenario: An integrated transaction is delivered with its resolution
    Given a transaction t1
    And the context service integrates the transaction t1
    When the context service completes the request to integrate the transaction t1
    Then the context service delivers the transaction t1 with the resolution r2

  @g33 @r33
  Scenario: An upstream transaction accepted or delivered before its port is stubbed has its port stubbed by a test double
    Given a transaction t1
    And a transaction t2
    And the transaction t1 needs the transaction t2
    And the status of the transaction t2 is not `open`
    And the status of the transaction t2 is not `countered`
    And the transaction t2 has no test double
    And the context service reads the state of the transaction t2
    When the transactions service completes the request to read the state of the transaction t2
    Then the context service stubs the upstream port of the transaction t2

  @g34 @r34
  Scenario: A transaction whose every upstream port is stubbed has the items that serve it shaped from its design-decision
    Given a transaction t1
    And the transaction t1 needs no transaction
    And a transaction t2
    And the transaction t1 needs the transaction t2
    And the context service stubs the upstream port of the transaction t2
    And a transaction t3
    And the transaction t3 needs the transaction t2
    And a transaction t4
    And the transaction t4 needs the transaction t2
    When the context service completes the request to stub the upstream port of the transaction t2
    Then the transaction t3 has the design-decision d1
    And the context service shapes the transaction t3 with the design-decision d1
    And the transaction t4 has the design-decision d2
    And the context service shapes the transaction t4 with the design-decision d2

  @g35 @r35
  Scenario: A batch run done once every item and every upstream transaction of a transaction is delivered has the transaction integrated
    Given a transaction t1
    And the status of the transaction t1 is `accepted`
    And an item i1
    And the item i1 serves the transaction t1
    And the status of the item i1 is `delivered`
    And a transaction t2
    And the transaction t1 needs the transaction t2
    And the transaction t1 needs no transaction
    And a batch b1
    And the context service runs the batch b1
    When the batches service completes the request to run the batch b1
    Then the context service integrates the transaction t1

  @g36 @r36
  Scenario: A transaction whose integration fails naming an item has a defect reported in the item
    Given a transaction t1
    And the context service integrates the transaction t1
    When the context service refuses the request to integrate the transaction t1 with an item i1
    Then the context service reports the defect d1 in the item i1

  @g37 @r37
  Scenario: A delivered item with a defect reported by its integration is remedied by a new item that serves the same transaction
    Given a defect d1
    And an item i1
    And the context service reports the defect d1 in the item i1
    When the measurement service completes the request to report the defect d1 in the item i1
    Then the context service remedies the item i1

  @g38 @r38
  Scenario: An item remedied has a batch opened
    Given an item i1
    And the context service remedies the item i1
    When the shapers service completes the request to remedy the item i1
    Then the context service opens the batch b1

  @g39 @r39
  Scenario: An item whose remedy fails ends the run of the transaction it serves, naming the item
    Given an item i1
    And the context service remedies the item i1
    And a transaction t1
    And the item i1 serves the transaction t1
    And the context service runs the transaction t1
    When the shapers service fails the request to remedy the item i1
    Then the context service refuses the request to run the transaction t1
    And the context service names the item i1

  @g41 @r41
  Scenario: A transaction received while its context run is running is not run twice, named
    Given a transaction t1
    And a context run c1
    And the context run c1 holds the transaction t1
    And the status of the context run c1 is `running`
    When the mailbox watcher receives the transaction t1
    Then the context service refuses this request
    And the context service names the transaction t1

  @g42 @r42
  Scenario: A transaction the mailbox watcher receives with no mode is run delegated
    Given a transaction t1
    When the mailbox watcher receives the transaction t1 without a mode
    Then the context service sets the mode of the transaction t1 to `delegated`
    And the context service runs the transaction t1
    And the context service completes this request

  @g43 @r43
  Scenario: A transaction the mailbox watcher receives involved is run involved
    Given a transaction t1
    When the mailbox watcher receives the transaction t1 with the mode `involved`
    Then the context service sets the mode of the transaction t1 to `involved`
    And the context service runs the transaction t1
    And the context service completes this request

  @g44 @r44
  Scenario: A context run changed to involved has its transaction involved
    Given a transaction t1
    When the person changes the mode of the transaction t1 with the mode `involved`
    Then the context service sets the mode of the transaction t1 to `involved`
    And the context service completes this request

  @g45 @r45
  Scenario: A context run changed to delegated has its transaction delegated
    Given a transaction t1
    When the person changes the mode of the transaction t1 with the mode `delegated`
    Then the context service sets the mode of the transaction t1 to `delegated`
    And the context service completes this request

  @g47 @r47
  Scenario: An accepted transaction, involved or delegated, has its technical design made and kept as a design-decision
    Given a transaction t1
    And the status of the transaction t1 is `accepted`
    And the context service answers the transaction t1
    When the transactions service completes the request to answer the transaction t1
    Then the context service designs the transaction t1

  @g48 @r48
  Scenario: A designed transaction has its design-decision shown to the person without waiting
    Given a transaction t1
    And the context service designs the transaction t1
    When the designers service completes the request to design the transaction t1 and returns a design-decision d1
    Then the context service tells the person about the transaction t1

  @g49 @r49
  Scenario: A design-decision that names an external dependency its bounded context does not hold is put to the person, in a delegated run too
    Given a transaction t1
    And the context service designs the transaction t1
    And a bounded context b1
    And the transaction t1 has the bounded context b1
    And an external dependency e1
    And the bounded context b1 does not hold the external dependency e1
    And a design-decision d1
    And the design-decision d1 names the external dependency e1
    When the designers service completes the request to design the transaction t1 and returns the design-decision d1
    Then the context service asks the person about the transaction t1

  @g50 @r50
  Scenario: A transaction whose design the person answered has its upstream use cases found from their design-decision
    Given a transaction t1
    And the context service asks the person about the transaction t1
    When the questions service completes the request to ask the person about the transaction t1 and returns a design-decision d1
    Then the context service finds the upstream use cases of the transaction t1 with the design-decision d1

  @g51 @r51
  Scenario: A transaction whose design-decision the person was told of has the use cases it needs of its upstream contexts found from it
    Given a transaction t1
    And the context service tells the person about the transaction t1
    When the questions service completes the request to tell the person about the transaction t1
    Then the transaction t1 has the design-decision d1
    And the context service finds the upstream use cases of the transaction t1 with the design-decision d1
