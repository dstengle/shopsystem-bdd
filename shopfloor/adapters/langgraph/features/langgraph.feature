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

  @g4 @r4
  Scenario: A node of a service's operation calls the command its operation is bound to
    Given a graph node g2
    And a graph g1
    And the graph g1 holds the graph node g2
    And a command c1
    And the graph node g2 has the command c1
    When the specification service runs the graph g1
    Then the graph runner calls the command c1

  @g5 @r5
  Scenario: A node of an agent's operation prompts its plugin agent through the Claude CLI
    Given a graph node g2
    And a graph g1
    And the graph g1 holds the graph node g2
    And a plugin agent p1
    And the graph node g2 has the plugin agent p1
    When the specification service runs the graph g1
    Then the graph runner prompts the plugin agent p1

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
