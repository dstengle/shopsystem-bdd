# generated from spec/capabilities/graph-runner.md by features generate; do not edit
Feature: Graph runner
  Narrator: the person

  @g18 @r18
  Scenario: A run keeps a node run for each next request its routing returns, taking the things it holds and the reply it follows
    Given a node run n1
    And a graph g1
    And the graph g1 has the node run n1
    And a next request n2
    And an operation o1
    And the next request n2 is for the operation o1
    And the node run n1 has the next request n2
    When the specification service runs the graph g1
    Then the graph runner keeps the node run n3
    And the node run n3 takes the next request n2

  @g19 @r19
  Scenario: A run routes each node run of its graph, with its outcome, its reason and its reply
    Given a node run n1
    And a graph node g2
    And the graph node g2 has the node run n1
    And a graph g1
    And the graph g1 holds the graph node g2
    When the specification service runs the graph g1
    Then the graph runner routes the node run n1

  @g20 @r20
  Scenario: A run without a thing its entry operation takes is refused, naming the operation and the thing
    Given an operation o1
    And a shared referent s1
    And the operation o1 takes the shared referent s1
    And a graph g1
    And the graph g1 is for the operation o1
    When the specification service runs the graph g1 without a shared referent
    Then the graph runner refuses this request
    And the graph runner names the operation o1
    And the graph runner names the shared referent s1

  @g21 @r21
  Scenario: A routing that returns an exit node ends the run with the outcome of the exit node
    Given a node run n1
    And a graph g1
    And the graph g1 has the node run n1
    And an exit node e1
    And an operation outcome o1
    And the exit node e1 is for the operation outcome o1
    And the node run n1 has the exit node e1
    When the specification service runs the graph g1
    Then the graph runner returns the operation outcome o1

  @g22 @r22
  Scenario: A run that ends with no exit node is refused, naming its last node runs
    Given a graph g1
    And no node run of the graph g1 has an exit node
    And the graph g1 has no node run
    And a node run n1
    And the graph g1 has the node run n1
    And the node run n1 has no next request
    And a node run n2
    And the graph g1 has the node run n2
    And the node run n2 has no next request
    And a node run n3
    And the node run n3 has no next request
    And the graph g1 does not have the node run n3
    When the specification service runs the graph g1
    Then the graph runner refuses this request
    And the graph runner names the node run n1
    And the graph runner names the node run n2
    And the graph runner does not name the node run n3
    And the graph runner names `run ending with no exit`

  @g23 @r23
  Scenario: graph-runner's node-outcome refusal (r8) is relied on by graphs#r70, the line a run is started by, not the retired graphs#r60, so spec check's v_pb3 and v_pb4 pass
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

  @g24 @r24
  Scenario: A node run of a node whose binding has an agent role runs on the agent model the settings file gives the agent role
    Given a node binding n1
    And an operation o1
    And the node binding n1 is for the operation o1
    And an adapter contract a1
    And the adapter contract a1 holds the node binding n1
    And an agent role a2
    And the node binding n1 has the agent role a2
    And a settings file s1
    And the settings file s1 holds the agent role a2
    And an agent model a3
    And the agent role a2 has the agent model a3
    And a graph node g2
    And the graph node g2 is for the operation o1
    And a graph g1
    And the graph g1 holds the graph node g2
    When the specification service runs the graph g1
    Then the graph runner keeps the node run n2
    And the graph node g2 has the node run n2
    And the node run n2 has the agent model a3

  @g25 @r25
  Scenario: A node run of a node whose binding has an agent role no settings file holds runs on opus
    Given a node binding n1
    And an operation o1
    And the node binding n1 is for the operation o1
    And an adapter contract a1
    And the adapter contract a1 holds the node binding n1
    And an agent role a2
    And the node binding n1 has the agent role a2
    And no settings file holds the agent role a2
    And a graph node g2
    And the graph node g2 is for the operation o1
    And a graph g1
    And the graph g1 holds the graph node g2
    When the specification service runs the graph g1
    Then the variant of the agent model a3 is `opus`
    And the graph runner keeps the node run n2
    And the graph node g2 has the node run n2
    And the node run n2 has the agent model a3

  @g26 @r26
  Scenario: A node run of a node whose binding grants an agent tool has the agent tool
    Given a node binding n1
    And an operation o1
    And the node binding n1 is for the operation o1
    And an adapter contract a1
    And the adapter contract a1 holds the node binding n1
    And an agent tool a2
    And the node binding n1 grants the agent tool a2
    And a graph node g2
    And the graph node g2 is for the operation o1
    And a graph g1
    And the graph g1 holds the graph node g2
    When the specification service runs the graph g1
    Then the graph runner keeps the node run n2
    And the graph node g2 has the node run n2
    And the node run n2 has the agent tool a2

  @g27 @r27
  Scenario: A node run of a node whose binding grants a read-only agent tool has an agent prompt that names it as a lookup to combine in one call
    Given a node binding n1
    And an operation o1
    And the node binding n1 is for the operation o1
    And an adapter contract a1
    And the adapter contract a1 holds the node binding n1
    And an agent tool a2
    And the effect of the agent tool a2 is `read-only`
    And the node binding n1 grants the agent tool a2
    And a graph node g2
    And the graph node g2 is for the operation o1
    And a graph g1
    And the graph g1 holds the graph node g2
    When the specification service runs the graph g1
    Then the agent prompt a3 holds the agent tool a2
    And the graph runner keeps the node run n2
    And the graph node g2 has the node run n2
    And the node run n2 has the agent prompt a3

  @g28 @r28
  Scenario: A node run of a node whose binding grants a read-only agent tool denies a call of the tool that writes a file
    Given a node binding n1
    And an operation o1
    And the node binding n1 is for the operation o1
    And an adapter contract a1
    And the adapter contract a1 holds the node binding n1
    And an agent tool a2
    And the effect of the agent tool a2 is `read-only`
    And the node binding n1 grants the agent tool a2
    And a tool call t1
    And the tool call t1 is for the agent tool a2
    And the effect of the tool call t1 is `writing`
    And a graph node g2
    And the graph node g2 is for the operation o1
    And a graph g1
    And the graph g1 holds the graph node g2
    When the specification service runs the graph g1
    Then the graph runner keeps the node run n2
    And the graph node g2 has the node run n2
    And the node run n2 denies the tool call t1

  @g29 @r29
  Scenario: A node run of a node whose binding has the reviewer role has an agent prompt that tells the reviewer to read files in slices
    Given a node binding n1
    And an operation o1
    And the node binding n1 is for the operation o1
    And an adapter contract a1
    And the adapter contract a1 holds the node binding n1
    And a reviewer r1
    And the node binding n1 has the reviewer r1
    And a graph node g2
    And the graph node g2 is for the operation o1
    And a graph g1
    And the graph g1 holds the graph node g2
    And a slice rule s1
    And an agent prompt a2
    When the specification service runs the graph g1
    Then the agent prompt a2 holds the slice rule s1
    And the graph runner keeps the node run n2
    And the graph node g2 has the node run n2
    And the node run n2 has the agent prompt a2
