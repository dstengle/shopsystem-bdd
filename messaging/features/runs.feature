# generated from spec/capabilities/runs.md by features generate; do not edit
Feature: Runs
  Narrator: the person

  @g1 @r1
  Scenario: A message written to a participant in the mail client is kept in its mailbox and the participant is notified
    Given a conversation c1
    And a participant p1
    And the conversation c1 is with the participant p1
    And a mail client m1
    And the mail client m1 shows the conversation c1
    And a message m2
    When the person writes the message m2 in the mail client m1
    Then the participant p1 has the mailbox m3
    And the mailbox m3 holds the conversation c1
    And the mail client service keeps the conversation c1
    And the mail client service notifies the participant p1 of the message m2

  @g2 @r2
  Scenario: The watcher starts a running run on a conversation that holds a message no answer follows
    Given a message m1
    And no answer follows the message m1
    And a conversation c1
    And the conversation c1 holds the message m1
    When the watcher starts a run on the conversation c1
    Then the runs service keeps the run r1
    And the run r1 is on the conversation c1
    And the runs service sets the status of the run r1 to `running`

  @g3 @r3
  Scenario: A second run on a conversation a run is running on is refused, so a message is answered once
    Given a run r1
    And a conversation c1
    And the run r1 is on the conversation c1
    And the status of the run r1 is `running`
    When the watcher starts a run on the conversation c1
    Then the runs service refuses this request
    And the runs service names the run r1

  @g8 @r8
  Scenario: No run state is kept in a conversation
    Given a run state r1
    And a conversation c1
    And the conversation c1 holds the run state r1
    Then the runs service does not keep the run state r1

  @g9 @r9
  Scenario: No node response is kept in a conversation
    Given a node response n1
    And a conversation c1
    And the conversation c1 holds the node response n1
    Then the runs service does not keep the node response n1

  @g10 @r10
  Scenario: A run started again after a lost run reads a handoff of the conversation, its branch and the checkpoints on it, and retires the lost run's effects
    Given a run r1
    And a conversation c1
    And the run r1 is on the conversation c1
    And the status of the run r1 is `lost`
    And a handoff h1
    And the conversation c1 has the handoff h1
    And a branch b1
    And the conversation c1 has the branch b1
    And a checkpoint c2
    And the checkpoint c2 is on the branch b1
    And a checkpoint c3
    And the checkpoint c3 is on the branch b1
    And a checkpoint c4
    And the checkpoint c4 is not on the branch b1
    And an effect e1
    And the run r1 has the effect e1
    And an effect e2
    And the run r1 has the effect e2
    And an effect e3
    And the run r1 does not have the effect e3
    When the watcher starts a run on the conversation c1
    Then the conversation c1 has the budget b2
    And the runs service returns the handoff h1
    And the handoff h1 fits the budget b2
    And the runs service returns the branch b1
    And the runs service returns the checkpoint c2
    And the runs service returns the checkpoint c3
    And the runs service does not return the checkpoint c4
    And the runs service does not return a node response
    And the runs service sets the status of the effect e1 to `retired`
    And the runs service sets the status of the effect e2 to `retired`
    And the runs service does not set the status of the effect e3 to `retired`

  @g11 @r11
  Scenario: A handoff holds the first message of its conversation
    Given a handoff h1
    And a conversation c1
    And the conversation c1 has the handoff h1
    And a first message f1
    And the conversation c1 has the first message f1
    And a first message f2
    And the conversation c1 has the first message f2
    Then the handoff h1 holds the first message f1
    And the handoff h1 holds the first message f2

  @g12 @r12
  Scenario: A handoff holds the latest turns of its conversation
    Given a handoff h1
    And a conversation c1
    And the conversation c1 has the handoff h1
    And a latest turn l1
    And the conversation c1 has the latest turn l1
    And a latest turn l2
    And the conversation c1 has the latest turn l2
    Then the handoff h1 holds the latest turn l1
    And the handoff h1 holds the latest turn l2

  @g13 @r13
  Scenario: A handoff holds the partial work of an interrupted turn
    Given a handoff h1
    And a conversation c1
    And the conversation c1 has the handoff h1
    And a turn t1
    And the conversation c1 holds the turn t1
    And the status of the turn t1 is `interrupted`
    And a turn t2
    And the conversation c1 holds the turn t2
    And the status of the turn t2 is `interrupted`
    Then the turn t1 has the partial work p1
    And the handoff h1 holds the partial work p1
    And the turn t2 has the partial work p2
    And the handoff h1 holds the partial work p2

  @g14 @r14
  Scenario: A handoff holds the key outcomes of its conversation
    Given a handoff h1
    And a conversation c1
    And the conversation c1 has the handoff h1
    And a key outcome k1
    And the conversation c1 has the key outcome k1
    And a key outcome k2
    And the conversation c1 has the key outcome k2
    Then the handoff h1 holds the key outcome k1
    And the handoff h1 holds the key outcome k2

  @g16 @r16
  Scenario: A message a handoff references is read on demand
    Given a handoff h1
    And a conversation c1
    And the conversation c1 has the handoff h1
    And a message m1
    And the handoff h1 references the message m1
    And a run r1
    And the run r1 is on the conversation c1
    And a node n1
    And the run r1 has the node n1
    When the node n1 reads the message m1
    Then the runs service returns the message m1

  @g17 @r17
  Scenario: A node's response goes to the log of its run and a checkpoint marks where the run stands on the branch
    Given a node n1
    And a run r1
    And the run r1 has the node n1
    And a message m1
    And a conversation c1
    When the node n1 answers the message m1 in the conversation c1
    Then the run r1 has the log l1
    And the runs service keeps the node response n2
    And the log l1 holds the node response n2
    And the conversation c1 has the branch b1
    And the runs service keeps the checkpoint c2
    And the checkpoint c2 is on the branch b1

  @g18 @r18
  Scenario: A checkpoint is never kept in a commit
    Given a checkpoint c1
    And a commit c2
    And the commit c2 holds the checkpoint c1
    Then the runs service does not keep the checkpoint c1

  @g21 @r21
  Scenario: A run on a conversation with the shop runs in the shop's repository with its skills and live directives, and the shop agent answers its last message
    Given a conversation c1
    And the conversation c1 is with the shop
    And a skill s1
    And the shop has the skill s1
    And a skill s2
    And the shop has the skill s2
    And a skill s3
    And the shop does not have the skill s3
    And a directive d1
    And the shop has the directive d1
    And the status of the directive d1 is `live`
    And a directive d2
    And the shop has the directive d2
    And the status of the directive d2 is `live`
    And a directive d3
    And the shop has the directive d3
    And the status of the directive d3 is `dropped`
    When the watcher starts a run on the conversation c1
    Then the shop has the repository r1
    And the runs service keeps the run r2
    And the repository r1 holds the run r2
    And the runs service returns the skill s1
    And the runs service returns the skill s2
    And the runs service does not return the skill s3
    And the runs service returns the directive d1
    And the runs service returns the directive d2
    And the runs service does not return the directive d3
    And the runs service answers the last message l1 through the shop agent
    And the conversation c1 has the last message l1

  @g22 @r22
  Scenario: The shop agent's answer to the last message of a conversation with the shop is kept in the conversation
    Given a last message l1
    And the runs service answers the last message l1 through the shop agent
    And a conversation c1
    And the conversation c1 has the last message l1
    When the shop agent completes the request to answer the last message l1 through the shop agent
    Then the runs service keeps the answer a1
    And the conversation c1 holds the answer a1
    And the answer a1 follows the last message l1

  @g23 @r23
  Scenario: A run on a conversation with the shop that has no registered repository runs in the context folder of the record context of the shop file that lists this bounded context
    Given a shop file s1
    And the shop file s1 lists this bounded context
    And the shop has no registered repository
    And a conversation c1
    And the conversation c1 is with the shop
    When the watcher starts a run on the conversation c1
    Then the shop file s1 has the record context r1
    And the record context r1 has the context folder c2
    And the runs service keeps the run r2
    And the context folder c2 holds the run r2

  @g24 @r24
  Scenario: A run on a conversation with the shop that has a registered repository runs in the registered repository
    Given a registered repository r1
    And the shop has the registered repository r1
    And a conversation c1
    And the conversation c1 is with the shop
    When the watcher starts a run on the conversation c1
    Then the shop has the registered repository r2
    And the runs service keeps the run r3
    And the registered repository r2 holds the run r3
