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

  @g39 @r39
  Scenario: One graph node is run alone for a request, its node run kept in a run log with the agent model and the agent effort it ran on
    Given a graph node g1
    And a request r1
    And a node run n1
    And a run log r2
    When the specification service runs the graph node g1 for the request r1
    Then the graph node g1 has the node run n1
    And the graph runner keeps the run log r2
    And the run log r2 holds the node run n1
    And the graph runner keeps the agent model a1
    And the node run n1 has the agent model a1
    And the graph runner keeps the agent effort a2
    And the node run n1 has the agent effort a2
    And the graph runner completes the request r1

  @g40 @r40
  Scenario: A node run of a graph node that has an agent tool has the agent tool
    Given an agent tool a1
    And a graph node g1
    And the graph node g1 has the agent tool a1
    And a request r1
    When the specification service runs the graph node g1 for the request r1
    Then the graph runner keeps the node run n1
    And the node run n1 has the agent tool a1

  @g41 @r41
  Scenario: A node run of a graph node that has a read-only agent tool has an agent prompt that names it as a lookup to combine in one call
    Given an agent tool a1
    And the effect of the agent tool a1 is `read-only`
    And a graph node g1
    And the graph node g1 has the agent tool a1
    And a request r1
    When the specification service runs the graph node g1 for the request r1
    Then the agent prompt a2 holds the agent tool a1
    And the graph runner keeps the node run n1
    And the node run n1 has the agent prompt a2

  @g42 @r42
  Scenario: A node run of a graph node that has a read-only agent tool denies a call of the tool that writes
    Given an agent tool a1
    And the effect of the agent tool a1 is `read-only`
    And a graph node g1
    And the graph node g1 has the agent tool a1
    And a tool call t1
    And the tool call t1 is for the agent tool a1
    And the effect of the tool call t1 is `writing`
    And a request r1
    When the specification service runs the graph node g1 for the request r1
    Then the graph runner keeps the node run n1
    And the node run n1 denies the tool call t1

  @g43 @r43
  Scenario: A node run of a graph node that has the reviewer role has an agent prompt that tells the reviewer to read files in slices
    Given a reviewer r1
    And a graph node g1
    And the graph node g1 has the reviewer r1
    And a request r2
    And a slice rule s1
    And an agent prompt a1
    When the specification service runs the graph node g1 for the request r2
    Then the agent prompt a1 holds the slice rule s1
    And the graph runner keeps the node run n1
    And the node run n1 has the agent prompt a1

  @g44 @r44
  Scenario: A node run of a graph node that has an agent model runs on the agent model
    Given an agent model a1
    And a graph node g1
    And the graph node g1 has the agent model a1
    And a request r1
    When the specification service runs the graph node g1 for the request r1
    Then the graph runner keeps the node run n1
    And the node run n1 has the agent model a1

  @g45 @r45
  Scenario: A node run of a graph node that has an agent effort runs at the agent effort
    Given an agent effort a1
    And a graph node g1
    And the graph node g1 has the agent effort a1
    And a request r1
    When the specification service runs the graph node g1 for the request r1
    Then the graph runner keeps the node run n1
    And the node run n1 has the agent effort a1

  @g46 @r46
  Scenario: A node run of a graph node that has a plugin agent runs the plugin agent
    Given a plugin agent p1
    And a graph node g1
    And the graph node g1 has the plugin agent p1
    And a request r1
    When the specification service runs the graph node g1 for the request r1
    Then the graph runner keeps the node run n1
    And the node run n1 has the plugin agent p1
