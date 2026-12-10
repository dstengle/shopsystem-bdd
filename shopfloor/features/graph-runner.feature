# generated from spec/capabilities/graph-runner.md by features generate; do not edit
Feature: Graph runner
  Narrator: the person

  @g1 @r1
  Scenario: A run takes the graph transition that leaves a node on the outcome of the node's run
    Given an operation outcome o1
    And a node run n1
    And the node run n1 has the operation outcome o1
    And a graph node g1
    And the graph node g1 has the node run n1
    And a graph transition g2
    And the graph transition g2 leaves the graph node g1
    And the graph transition g2 holds the operation outcome o1
    And the graph transition g2 holds no precondition
    And a graph node g3
    And the graph transition g2 reaches the graph node g3
    And a graph g4
    And the graph g4 holds the graph transition g2
    When the specification service runs the graph g4
    Then the graph runner keeps the node run n2
    And the graph node g3 has the node run n2

  @g2 @r2
  Scenario: A run takes the graph transition that leaves a node on the refusal reason of the node's run
    Given a replied reason r1
    And a node run n1
    And the node run n1 has the replied reason r1
    And a graph node g1
    And the graph node g1 has the node run n1
    And a graph transition g2
    And the graph transition g2 leaves the graph node g1
    And the graph transition g2 holds the replied reason r1
    And the graph transition g2 holds no precondition
    And a graph node g3
    And the graph transition g2 reaches the graph node g3
    And a graph g4
    And the graph g4 holds the graph transition g2
    When the specification service runs the graph g4
    Then the graph runner keeps the node run n2
    And the graph node g3 has the node run n2

  @g3 @r3
  Scenario: A run takes a graph transition with a precondition only while the thing its request names satisfies the precondition
    Given an operation outcome o1
    And a node run n1
    And the node run n1 has the operation outcome o1
    And a graph node g1
    And the graph node g1 has the node run n1
    And a graph transition g2
    And the graph transition g2 leaves the graph node g1
    And the graph transition g2 holds the operation outcome o1
    And a shared referent s1
    And the graph transition g2 binds the shared referent s1
    And a precondition p1
    And the shared referent s1 satisfies the precondition p1
    And the graph transition g2 holds the precondition p1
    And a graph node g3
    And the graph transition g2 reaches the graph node g3
    And a graph g4
    And the graph g4 holds the graph transition g2
    When the specification service runs the graph g4 with the shared referent s1
    Then the graph runner keeps the node run n2
    And the graph node g3 has the node run n2

  @g4 @r4
  Scenario: A run does not take a graph transition whose precondition the thing its request names does not satisfy
    Given a graph transition g1
    And a shared referent s1
    And the graph transition g1 binds the shared referent s1
    And a precondition p1
    And the graph transition g1 holds the precondition p1
    And the shared referent s1 satisfies no precondition in the graph transition g1
    And a graph node g2
    And the graph transition g1 reaches the graph node g2
    And a graph g3
    And the graph g3 holds the graph transition g1
    And a node run n1
    And the graph node g2 has the node run n1
    When the specification service runs the graph g3 with the shared referent s1
    Then the graph runner does not keep the node run n1

  @g5 @r5
  Scenario: A run requests the node a fan-out reaches once for each thing the fan-out ranges over
    Given a fan-out f1
    And a graph transition g2
    And the graph transition g2 holds the fan-out f1
    And a graph g1
    And the graph g1 holds the graph transition g2
    And a graph node g3
    And the graph transition g2 reaches the graph node g3
    And a read object r1
    And the fan-out f1 holds the read object r1
    When the specification service runs the graph g1
    Then the graph runner keeps the node run n1
    And the graph node g3 has the node run n1
    And the node run n1 takes the read object r1

  @g6 @r6
  Scenario: A forwarding transition's node acts on the thing the node it leaves acted on
    Given a graph transition g2
    And a forwarded referent f1
    And the graph transition g2 forwards the forwarded referent f1
    And a graph g1
    And the graph g1 holds the graph transition g2
    And a node run n1
    And a read object r1
    And the node run n1 takes the read object r1
    And a graph node g3
    And the graph node g3 has the node run n1
    And the graph transition g2 leaves the graph node g3
    And a graph node g4
    And the graph transition g2 reaches the graph node g4
    When the specification service runs the graph g1
    Then the graph runner keeps the node run n2
    And the graph node g4 has the node run n2
    And the node run n2 takes the read object r1

  @g7 @r7
  Scenario: A run without the thing a transition binds is refused
    Given a graph transition g2
    And a requirement r1
    And the graph transition g2 is for the requirement r1
    And a graph g1
    And the graph g1 holds the graph transition g2
    And a shared referent s1
    And the graph transition g2 binds the shared referent s1
    When the specification service runs the graph g1 without a shared referent
    Then the graph runner refuses this request
    And the graph runner names the requirement r1
    And the graph runner names the shared referent s1

  @g8 @r8
  Scenario: A node outcome no transition takes refuses the run, naming each node run with its outcome and cost
    Given a graph node g2
    And an operation outcome o1
    And the graph node g2 ends with the operation outcome o1
    And a graph g1
    And the graph g1 holds the graph node g2
    And no graph transition leaves the graph node g2
    And a node run n1
    And the graph g1 has the node run n1
    And a node run n2
    And the graph g1 has the node run n2
    And a node run n3
    And the graph g1 does not have the node run n3
    And a node run n4
    And the graph g1 has the node run n4
    And a node run n5
    And the graph g1 has the node run n5
    And a node run n6
    And the graph g1 has the node run n6
    And a node run n7
    And the graph g1 has the node run n7
    When the specification service runs the graph g1
    Then the graph runner refuses this request
    And the graph runner names the graph node g2
    And the graph runner names the operation outcome o1
    And the graph runner names the node run n1
    And the graph runner names the node run n2
    And the graph runner does not name the node run n3
    And the graph runner names the operation outcome o2
    And the node run n4 has the operation outcome o2
    And the graph runner names the operation outcome o3
    And the node run n5 has the operation outcome o3
    And the graph runner names the cost c1
    And the node run n6 has the cost c1
    And the graph runner names the cost c2
    And the node run n7 has the cost c2

  @g9 @r9
  Scenario: A fan-out without its trigger referent refuses the run, naming each node run with its outcome and cost
    Given a fan-out f1
    And a graph transition g2
    And the graph transition g2 holds the fan-out f1
    And a graph g1
    And the graph g1 holds the graph transition g2
    And a graph node g3
    And the graph transition g2 reaches the graph node g3
    And a trigger referent t1
    And the fan-out f1 holds the trigger referent t1
    And a node run n1
    And the graph g1 has the node run n1
    And a node run n2
    And the graph g1 has the node run n2
    And a node run n3
    And the graph g1 does not have the node run n3
    And a node run n4
    And the graph g1 has the node run n4
    And a node run n5
    And the graph g1 has the node run n5
    And a node run n6
    And the graph g1 has the node run n6
    And a node run n7
    And the graph g1 has the node run n7
    When the specification service runs the graph g1 without a trigger referent
    Then the graph runner refuses this request
    And the graph runner names the graph node g3
    And the graph runner names the trigger referent t1
    And the graph runner names the node run n1
    And the graph runner names the node run n2
    And the graph runner does not name the node run n3
    And the graph runner names the operation outcome o1
    And the node run n4 has the operation outcome o1
    And the graph runner names the operation outcome o2
    And the node run n5 has the operation outcome o2
    And the graph runner names the cost c1
    And the node run n6 has the cost c1
    And the graph runner names the cost c2
    And the node run n7 has the cost c2

  @g10 @r10
  Scenario: A fan-out over no thing refuses the run, naming each node run with its outcome and cost
    Given a fan-out f1
    And a graph transition g2
    And the graph transition g2 holds the fan-out f1
    And a graph g1
    And the graph g1 holds the graph transition g2
    And a graph node g3
    And the graph transition g2 reaches the graph node g3
    And the fan-out f1 holds no read object
    And a node run n1
    And the graph g1 has the node run n1
    And a node run n2
    And the graph g1 has the node run n2
    And a node run n3
    And the graph g1 does not have the node run n3
    And a node run n4
    And the graph g1 has the node run n4
    And a node run n5
    And the graph g1 has the node run n5
    And a node run n6
    And the graph g1 has the node run n6
    And a node run n7
    And the graph g1 has the node run n7
    When the specification service runs the graph g1
    Then the graph runner refuses this request
    And the graph runner names the graph node g3
    And the graph runner names the fan-out f1
    And the graph runner names the node run n1
    And the graph runner names the node run n2
    And the graph runner does not name the node run n3
    And the graph runner names the operation outcome o1
    And the node run n4 has the operation outcome o1
    And the graph runner names the operation outcome o2
    And the node run n5 has the operation outcome o2
    And the graph runner names the cost c1
    And the node run n6 has the cost c1
    And the graph runner names the cost c2
    And the node run n7 has the cost c2

  @g11 @r11
  Scenario: A node reached from a refused node run takes the refusal's reason as its question
    Given a replied reason r1
    And a node run n1
    And the node run n1 has the replied reason r1
    And a graph node g3
    And the graph node g3 has the node run n1
    And a graph transition g2
    And the graph transition g2 leaves the graph node g3
    And a graph g1
    And the graph g1 holds the graph transition g2
    And a graph node g4
    And the graph transition g2 reaches the graph node g4
    When the specification service runs the graph g1
    Then the question q1 holds the replied reason r1
    And the graph runner keeps the node run n2
    And the graph node g4 has the node run n2
    And the node run n2 takes the question q1

  @g13 @r13
  Scenario: A node outcome whose one transition's precondition the thing its request names does not satisfy refuses the run, naming each node run with its outcome and cost
    Given a graph transition g1
    And a shared referent s1
    And the graph transition g1 binds the shared referent s1
    And a precondition p1
    And the graph transition g1 holds the precondition p1
    And the shared referent s1 satisfies no precondition in the graph transition g1
    And a graph node g2
    And the graph transition g1 leaves the graph node g2
    And an operation outcome o1
    And the graph transition g1 holds the operation outcome o1
    And a node run n1
    And the node run n1 has the operation outcome o1
    And the graph node g2 has the node run n1
    And a graph g3
    And the graph g3 holds the graph transition g1
    And a node run n2
    And the graph g3 has the node run n2
    And a node run n3
    And the graph g3 has the node run n3
    And a node run n4
    And the graph g3 does not have the node run n4
    And a node run n5
    And the graph g3 has the node run n5
    And a node run n6
    And the graph g3 has the node run n6
    And a node run n7
    And the graph g3 has the node run n7
    And a node run n8
    And the graph g3 has the node run n8
    When the specification service runs the graph g3 with the shared referent s1
    Then the graph runner refuses this request
    And the graph runner names the graph node g2
    And the graph runner names the operation outcome o1
    And the graph runner names the node run n2
    And the graph runner names the node run n3
    And the graph runner does not name the node run n4
    And the graph runner names the operation outcome o2
    And the node run n5 has the operation outcome o2
    And the graph runner names the operation outcome o3
    And the node run n6 has the operation outcome o3
    And the graph runner names the cost c1
    And the node run n7 has the cost c1
    And the graph runner names the cost c2
    And the node run n8 has the cost c2

  @g14 @r14
  Scenario: A run takes a graph transition that inherits a referent only while the thing the node it leaves acted on satisfies its precondition
    Given the precondition `p1` holds "the status of the note is draft"
    And the read object `r1` holds "note-1, a note whose status is draft"
    And the graph `g4` holds "a run whose request names note-2, a note whose status is active"
    And a node run n1
    And a read object r1
    And the node run n1 takes the read object r1
    And a graph node g2
    And the graph node g2 has the node run n1
    And a graph transition g1
    And the graph transition g1 leaves the graph node g2
    And a shared referent s1
    And the graph transition g1 inherits the shared referent s1
    And a precondition p1
    And the shared referent s1 satisfies the precondition p1
    And the graph transition g1 holds the precondition p1
    And a graph node g3
    And the graph transition g1 reaches the graph node g3
    And a graph g4
    And the graph g4 holds the graph transition g1
    When the specification service runs the graph g4
    Then the graph runner keeps the node run n2
    And the graph node g3 has the node run n2

  @g15 @r15
  Scenario: A run does not take a graph transition that inherits a referent the thing the node it leaves acted on is, when that thing does not satisfy its precondition
    Given a graph transition g1
    And a shared referent s1
    And the graph transition g1 inherits the shared referent s1
    And a precondition p1
    And the graph transition g1 holds the precondition p1
    And the shared referent s1 satisfies no precondition in the graph transition g1
    And a graph node g2
    And the graph transition g1 reaches the graph node g2
    And a graph g3
    And the graph g3 holds the graph transition g1
    And a node run n1
    And the graph node g2 has the node run n1
    When the specification service runs the graph g3
    Then the graph runner does not keep the node run n1

  @g16 @r16
  Scenario: A run requests the node a fan-out reaches for each thing that meets both of its whose clauses
    Given the restriction `r1` holds "whose triage is `fix now`"
    And the restriction `r3` holds "whose status is `open`"
    And the read object `r2` holds "finding-1, a review finding whose triage is `fix now` and whose status is `open`"
    And the fan-out `f1` holds:
      | review finding | triage | status |
      | finding-1 | fix now | open |
      | finding-2 | fix now | corrected |
      | finding-3 | observation | open |
    And a fan-out f1
    And a graph transition g2
    And the graph transition g2 holds the fan-out f1
    And a graph g1
    And the graph g1 holds the graph transition g2
    And a graph node g3
    And the graph transition g2 reaches the graph node g3
    And a read object r2
    And a restriction r1
    And the read object r2 satisfies the restriction r1
    And the fan-out f1 holds the restriction r1
    And a restriction r3
    And the read object r2 satisfies the restriction r3
    And the fan-out f1 holds the restriction r3
    When the specification service runs the graph g1
    Then the graph runner keeps the node run n1
    And the graph node g3 has the node run n1
    And the node run n1 takes the read object r2

  @g17 @r17
  Scenario: A run does not request the node a fan-out reaches for a thing that meets only one of its whose clauses
    Given the restriction `r1` holds "whose triage is `fix now`"
    And the restriction `r3` holds "whose status is `open`"
    And the read object `r2` holds "finding-2, a review finding whose triage is `fix now` and whose status is `corrected`"
    And the fan-out `f1` holds:
      | review finding | triage | status |
      | finding-1 | fix now | open |
      | finding-2 | fix now | corrected |
      | finding-3 | observation | open |
    And a fan-out f1
    And a graph transition g2
    And the graph transition g2 holds the fan-out f1
    And a graph g1
    And the graph g1 holds the graph transition g2
    And a graph node g3
    And the graph transition g2 reaches the graph node g3
    And a read object r2
    And a restriction r1
    And the read object r2 satisfies the restriction r1
    And the fan-out f1 holds the restriction r1
    And a restriction r3
    And the read object r2 does not satisfy the restriction r3
    And the fan-out f1 holds the restriction r3
    And a node run n1
    And the graph node g3 has the node run n1
    And the node run n1 takes the read object r2
    When the specification service runs the graph g1
    Then the graph runner does not keep the node run n1
