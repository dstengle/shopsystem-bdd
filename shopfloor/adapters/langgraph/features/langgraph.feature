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

  @g9 @r9
  Scenario: The read objects are those at the read binding's reply path, not the whole reply
    Given the read binding `r1` holds:
      """
      {"command": "work batch status --json", "reply path": "batch.tasks", "reply": {"batch": {"id": "batch-303", "status": "open", "tasks": [{"id": "batch-303-t1", "item": "i1290"}, {"id": "batch-303-t2", "item": "i1291"}]}}}
      """
    And a reply path r2
    And a read binding r1
    And the read binding r1 has the reply path r2
    And a read object r3
    And the reply path r2 holds the read object r3
    And the graph runner reads the read binding r1
    When the shop completes the request to read the read binding r1 and returns an envelope e1
    Then the graph runner keeps the read object r3

  @g10 @r10
  Scenario: A read object without a model attribute its read binding supplies fails the run as broken, naming them
    Given a read binding r1
    And a model attribute m1
    And the read binding r1 supplies the model attribute m1
    And a reply path r2
    And the read binding r1 has the reply path r2
    And a read object r3
    And the read object r3 does not have the model attribute m1
    And the reply path r2 holds the read object r3
    And a graph g1
    And the graph g1 holds the read binding r1
    And a shared referent s1
    When the specification service runs the graph g1 with the shared referent s1
    Then the graph runner fails this request
    And the graph runner names the read binding r1
    And the graph runner names the read object r3
    And the graph runner names the model attribute m1

  @g11 @r11
  Scenario: A read binding is read with a thing the run's request names that its operation takes
    Given a read binding r1
    And a shared referent s1
    And the read binding r1 takes the shared referent s1
    And a graph g1
    And the graph g1 holds the read binding r1
    When the specification service runs the graph g1 with the shared referent s1
    Then the graph runner reads the read binding r1 with the shared referent s1

  @g12 @r12
  Scenario: A read binding is not read with a thing the run's request names that its operation does not take
    Given a read binding r1
    And a graph g1
    And the graph g1 holds the read binding r1
    And a shared referent s1
    And the read binding r1 does not take the shared referent s1
    When the specification service runs the graph g1 with the shared referent s1
    Then the graph runner does not read the read binding r1 with the shared referent s1

  @g13 @r13
  Scenario: A read the shop refuses fails the run as broken, naming the read binding and the error
    Given a read binding r2
    And the graph runner reads the read binding r2
    When the shop refuses the request to read the read binding r2 with an error e1
    Then the graph runner fails the request to read the read binding r2
    And the graph runner names the read binding r2
    And the graph runner names the error e1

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
