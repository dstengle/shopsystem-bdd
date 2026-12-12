# generated from spec/capabilities/langgraph.md by features generate; do not edit
Feature: The LangGraph adapter
  Narrator: the specification service

  @g1 @r1
  Scenario: A run compiles a state graph of the graph
    Given a graph g1
    When the specification service runs the graph g1
    Then the graph runner compiles the state graph s1
    And the graph g1 has the state graph s1

  @g2 @r2
  Scenario: A state graph compiled is invoked
    Given a state graph s1
    And the graph runner compiles the state graph s1
    When LangGraph completes the request to compile the state graph s1
    Then the graph runner invokes the state graph s1

  @g3 @r3
  Scenario: A state graph invoked keeps the node runs of the graph
    Given a state graph s1
    And the graph runner invokes the state graph s1
    And a graph g1
    And the graph g1 has the state graph s1
    And a node run n1
    And the graph g1 has the node run n1
    And a node run n2
    And the graph g1 has the node run n2
    And a node run n3
    And the graph g1 does not have the node run n3
    When LangGraph completes the request to invoke the state graph s1
    Then the graph runner keeps the node run n1
    And the graph runner keeps the node run n2
    And the graph runner does not keep the node run n3

  @g6 @r6
  Scenario: The outcome a command's envelope names is the node run's outcome
    Given a command c1
    And the graph runner calls the command c1
    When the shop completes the request to call the command c1 and returns an envelope e1
    Then the envelope e1 has the operation outcome o1
    And the graph runner keeps the node run n1
    And the node run n1 has the operation outcome o1

  @g7 @r7
  Scenario: The outcome and the cost of the Claude CLI's final result are the node run's
    Given a plugin agent p1
    And the graph runner prompts the plugin agent p1
    When the Claude CLI completes the request to prompt the plugin agent p1 and returns a final result f1
    Then the final result f1 has the operation outcome o1
    And the graph runner keeps the node run n1
    And the node run n1 has the operation outcome o1
    And the graph runner keeps the cost c1
    And the final result f1 has the cost c1

  @g14 @r14
  Scenario: Each node run is routed by the route command
    Given a node run n1
    When the graph runner keeps the node run n1
    Then the graph runner routes the node run n1

  @g15 @r15
  Scenario: A next request that carries a thing beyond the run's own is sent, with the reply it follows
    Given a node run n1
    And the graph runner routes the node run n1
    And a next request n2
    And a shared referent s1
    And the next request n2 carries the shared referent s1
    When the shop completes the request to route the node run n1 and returns the next request n2
    Then the graph runner sends the next request n2

  @g16 @r16
  Scenario: An exit node the route returns sets the run's outcome
    Given a node run n1
    And the graph runner routes the node run n1
    And an operation outcome o1
    And the exit node e1 has the operation outcome o1
    When the shop completes the request to route the node run n1 and returns an exit node e1
    Then the graph runner returns the operation outcome o1

  @g17 @r17
  Scenario: A command's bad usage fails the run as broken, never routed
    Given a command c1
    And the graph runner calls the command c1
    And an envelope e1
    And the envelope e1 has the `bad usage` error
    When the shop completes the request to call the command c1 and returns the envelope e1
    Then the graph runner fails the request to call the command c1

  @g18 @r18
  Scenario: A node run the route refuses refuses the run
    Given a node run n1
    And the graph runner routes the node run n1
    When the shop refuses the request to route the node run n1 with an error e1
    Then the graph runner refuses the request to route the node run n1

  @g19 @r19
  Scenario: A next request sent is a node run kept
    Given a next request n1
    And the graph runner sends the next request n1
    When LangGraph completes the request to send the next request n1
    Then the graph runner keeps the node run n2

  @g20 @r20
  Scenario: A node run of a service's operation calls the command its graph node is bound to
    Given a node run n1
    And a graph node g1
    And the graph node g1 has the node run n1
    And a next request n2
    And the node run n1 takes the next request n2
    And a command c1
    And the graph node g1 has the command c1
    And a graph g2
    And the graph g2 has the node run n1
    When the specification service runs the graph g2
    Then the graph runner calls the command c1

  @g21 @r21
  Scenario: A node run of an agent's operation prompts its plugin agent with the template of its operation, the next request and the reply it follows
    Given a node run n1
    And a graph node g1
    And the graph node g1 has the node run n1
    And a next request n2
    And a reply r1
    And the next request n2 follows the reply r1
    And the node run n1 takes the next request n2
    And a plugin agent p1
    And the graph node g1 has the plugin agent p1
    And a template t1
    And an operation o1
    And the operation o1 has the template t1
    And the graph node g1 has the operation o1
    And a graph g2
    And the graph g2 has the node run n1
    When the specification service runs the graph g2
    Then the graph runner prompts the plugin agent p1 with the template t1 and the next request n2 and the reply r1

  @g22 @r22
  Scenario: The next requests that carry nothing beyond the run's own are one node run
    Given a node run n1
    And the graph runner routes the node run n1
    And a next request n2
    And the next request n2 carries no shared referent
    When the shop completes the request to route the node run n1 and returns the next request n2
    Then the graph runner keeps the node run n3
    And the node run n3 takes the next request n2

  @g23 @r23
  Scenario: A task's next node run starts as soon as its own node run returns, while another node run still runs
    Given a node run n1
    And the node run n1 has no operation outcome
    And a graph g1
    And the graph g1 has the node run n1
    And a node run n2
    And the graph runner routes the node run n2
    And the graph g1 has the node run n2
    And a next request n3
    And a shared referent s1
    And the next request n3 carries the shared referent s1
    When the shop completes the request to route the node run n2 and returns the next request n3
    Then the graph runner keeps the node run n4
    And the node run n4 takes the next request n3

  @g24 @r24
  Scenario: An agent's node run is prompted with the project instructions of its context, its grants still its node's
    Given a node run n1
    And a graph node g1
    And the graph node g1 has the node run n1
    And a next request n2
    And the node run n1 takes the next request n2
    And a plugin agent p1
    And the graph node g1 has the plugin agent p1
    And a project instructions p2
    And this context folder has the project instructions p2
    And a graph g2
    And the graph g2 has the node run n1
    When the specification service runs the graph g2
    Then the graph runner prompts the plugin agent p1 with the project instructions p2

  @g25 @r25
  Scenario: An agent's node run starts with no session-start text
    Given a node run n1
    And a graph node g1
    And the graph node g1 has the node run n1
    And a next request n2
    And the node run n1 takes the next request n2
    And a plugin agent p1
    And the graph node g1 has the plugin agent p1
    And a graph g2
    And the graph g2 has the node run n1
    When the specification service runs the graph g2
    Then the graph runner prompts the plugin agent p1 without a session-start text

  @g26 @r26
  Scenario: A node run's operation and outcome are kept in the run log
    Given a run log r1
    And a graph g1
    And the graph g1 has the run log r1
    And an operation o1
    And a graph node g2
    And the graph node g2 has the operation o1
    And the graph g1 holds the graph node g2
    And a node run n1
    And the graph node g2 has the node run n1
    When the graph runner keeps the node run n1
    Then the graph runner keeps the log entry l1
    And the run log r1 holds the log entry l1
    And the log entry l1 has the operation o1
    And the graph runner keeps the operation outcome o2
    And the node run n1 has the operation outcome o2

  @g27 @r27
  Scenario: When a node run started and how long it ran are kept in the run log
    Given a run log r1
    And a graph g1
    And the graph g1 has the run log r1
    And a node run n1
    And the graph g1 has the node run n1
    When the graph runner keeps the node run n1
    Then the node run n1 has the start time s1
    And the graph runner keeps the log entry l1
    And the run log r1 holds the log entry l1
    And the log entry l1 has the start time s1
    And the graph runner keeps the duration d1
    And the node run n1 has the duration d1

  @g28 @r28
  Scenario: The thing a node run is about, as its task, is kept in the run log
    Given a run log r1
    And a graph g1
    And the graph g1 has the run log r1
    And a node run n1
    And the graph g1 has the node run n1
    And a next request n2
    And a shared referent s1
    And the next request n2 carries the shared referent s1
    And the node run n1 takes the next request n2
    When the graph runner keeps the node run n1
    Then the graph runner keeps the log entry l1
    And the run log r1 holds the log entry l1
    And the log entry l1 has the shared referent s1

  @g29 @r29
  Scenario: Why a node run was refused is kept in the run log
    Given a run log r1
    And a graph g1
    And the graph g1 has the run log r1
    And a node run n1
    And the graph g1 has the node run n1
    And a refusal reason r2
    And the node run n1 has the refusal reason r2
    When the graph runner keeps the node run n1
    Then the graph runner keeps the log entry l1
    And the run log r1 holds the log entry l1
    And the log entry l1 has the refusal reason r2

  @g30 @r30
  Scenario: What a node run cost is kept in the run log
    Given a run log r1
    And a graph g1
    And the graph g1 has the run log r1
    And a node run n1
    And the graph g1 has the node run n1
    And a cost c1
    And the node run n1 has the cost c1
    When the graph runner keeps the node run n1
    Then the graph runner keeps the log entry l1
    And the run log r1 holds the log entry l1
    And the log entry l1 has the cost c1

  @g31 @r31
  Scenario: An agent's session and tokens are kept in the run log
    Given a run log r1
    And a graph g1
    And the graph g1 has the run log r1
    And a node run n1
    And the graph g1 has the node run n1
    And a session id s1
    And the node run n1 has the session id s1
    When the graph runner keeps the node run n1
    Then the graph runner keeps the log entry l1
    And the run log r1 holds the log entry l1
    And the log entry l1 has the session id s1
    And the graph runner keeps the token usage t1
    And the node run n1 has the token usage t1

  @g32 @r32
  Scenario: An agent's permission denials are kept in the run log
    Given a run log r1
    And a graph g1
    And the graph g1 has the run log r1
    And a node run n1
    And the graph g1 has the node run n1
    And a permission denials p1
    And the node run n1 has the permission denials p1
    When the graph runner keeps the node run n1
    Then the graph runner keeps the log entry l1
    And the run log r1 holds the log entry l1
    And the log entry l1 has the permission denials p1

  @g33 @r33
  Scenario: An agent's node run is prompted with the reply schema of its operation
    Given a node run n1
    And a graph node g1
    And the graph node g1 has the node run n1
    And a next request n2
    And the node run n1 takes the next request n2
    And a plugin agent p1
    And the graph node g1 has the plugin agent p1
    And a reply schema r1
    And an operation o1
    And the operation o1 has the reply schema r1
    And the graph node g1 has the operation o1
    And a graph g2
    And the graph g2 has the node run n1
    When the specification service runs the graph g2
    Then the graph runner prompts the plugin agent p1 with the reply schema r1

  @g34 @r34
  Scenario: The prose an agent replies with is kept in its node run
    Given a plugin agent p1
    And the graph runner prompts the plugin agent p1
    And a report r2
    And a final result f1
    And the final result f1 has the report r2
    When the Claude CLI completes the request to prompt the plugin agent p1 and returns the final result f1
    Then the graph runner keeps the node run n1
    And the node run n1 has the report r2
