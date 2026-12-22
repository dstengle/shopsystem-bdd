# generated from spec/capabilities/shop-conversations.md by features generate; do not edit
Feature: Shop conversations
  Narrator: the shop service

  @r2
  Scenario: A conversation message the shop agent answers is taken forward with its answer
    Given a conversation message c1
    And the shop service answers the conversation message c1
    And the person takes forward the conversation message c1
    When the shop agent completes the request to answer the conversation message c1 and returns a conversation answer c2
    Then the shop service completes the request to take forward the conversation message c1
    And the shop service returns the conversation answer c2

  @r3
  Scenario: A conversation message the shop agent fails to answer fails its taking forward, named
    Given a conversation message c1
    And the shop service answers the conversation message c1
    And the person takes forward the conversation message c1
    When the shop agent fails the request to answer the conversation message c1
    Then the shop service fails the request to take forward the conversation message c1
    And the shop service names the conversation message c1

  @r5
  Scenario: A conversation message the shop takes forward is routed first
    Given a conversation message c1
    And a conversation handoff c2
    When the person takes forward the conversation message c1 with the conversation handoff c2
    Then the shop service routes the conversation message c1 with the conversation handoff c2

  @r6
  Scenario: A route rule that matches a conversation message settles its route
    Given a route rule r1
    And a conversation message c1
    And the route rule r1 matches the conversation message c1
    When the shop service routes the conversation message c1
    Then the shop service keeps the conversation route c2
    And the route rule r1 has the conversation route c2

  @r8
  Scenario: A conversation message no route rule settles is judged by the shop agent, in a node run that may change nothing
    Given a conversation message c1
    And the conversation message c1 exists
    And no route rule matches the conversation message c1
    And the shop service routes the conversation message c1
    And a tool call t1
    And the effect of the tool call t1 is `writing`
    And a tool call t2
    And the effect of the tool call t2 is `writing`
    And a tool call t3
    And the effect of the tool call t3 is `read-only`
    When the shop service completes the request to route the conversation message c1
    Then the conversation message c1 has the conversation handoff c2
    And the shop service judges the conversation message c1 with the conversation handoff c2
    And the shop service keeps the node run n1
    And the node run n1 denies the tool call t1
    And the node run n1 denies the tool call t2
    And the node run n1 does not deny the tool call t3

  @r10
  Scenario: A conversation message whose route the shop agent cannot tell takes the route answer
    Given a conversation message c1
    And the shop service judges the conversation message c1
    And a tool call t1
    When the shop agent fails the request to judge the conversation message c1
    Then the shop service keeps the conversation route c2
    And the destination of the conversation route c2 is `answer`
    And the conversation message c1 has the conversation handoff c3
    And the shop service answers the conversation message c1 with the conversation handoff c3
    And the shop service keeps the node run n1
    And the node run n1 denies no tool call

  @r12
  Scenario: A conversation message a route rule settles on a route other than shape and build is answered by the shop agent, in a node run that denies no tool call
    Given a route rule r1
    And a conversation message c1
    And the route rule r1 matches the conversation message c1
    And a conversation route c2
    And the route rule r1 has the conversation route c2
    And the destination of the conversation route c2 is not `shape`
    And the destination of the conversation route c2 is not `build`
    And the shop service routes the conversation message c1
    And a tool call t1
    When the shop service completes the request to route the conversation message c1
    Then the conversation message c1 has the conversation handoff c3
    And the shop service answers the conversation message c1 with the conversation handoff c3
    And the shop service keeps the node run n1
    And the node run n1 denies no tool call

  @r13
  Scenario: A conversation message a route rule settles on shape has its items shaped by the shop agent, in a node run that denies no tool call
    Given a route rule r1
    And a conversation message c1
    And the route rule r1 matches the conversation message c1
    And a conversation route c2
    And the destination of the conversation route c2 is `shape`
    And the route rule r1 has the conversation route c2
    And the shop service routes the conversation message c1
    And a tool call t1
    When the shop service completes the request to route the conversation message c1
    Then the conversation message c1 has the conversation handoff c3
    And the shop service shapes the items of the conversation message c1 with the conversation handoff c3
    And the shop service keeps the node run n1
    And the node run n1 denies no tool call

  @r14
  Scenario: A conversation message a route rule settles on build has its items picked by the shop agent, in a node run that may change nothing
    Given a route rule r1
    And a conversation message c1
    And the route rule r1 matches the conversation message c1
    And a conversation route c2
    And the destination of the conversation route c2 is `build`
    And the route rule r1 has the conversation route c2
    And the shop service routes the conversation message c1
    And a tool call t1
    And the effect of the tool call t1 is `writing`
    And a tool call t2
    And the effect of the tool call t2 is `writing`
    And a tool call t3
    And the effect of the tool call t3 is `read-only`
    When the shop service completes the request to route the conversation message c1
    Then the conversation message c1 has the conversation handoff c3
    And the shop service picks the items of the conversation message c1 with the conversation handoff c3
    And the shop service keeps the node run n1
    And the node run n1 denies the tool call t1
    And the node run n1 denies the tool call t2
    And the node run n1 does not deny the tool call t3

  @r15
  Scenario: A conversation message judged to take a route other than shape and build has its route kept and is answered by the shop agent
    Given a conversation message c1
    And the shop service judges the conversation message c1
    And a conversation route c2
    And the destination of the conversation route c2 is not `shape`
    And the destination of the conversation route c2 is not `build`
    And a tool call t1
    When the shop agent completes the request to judge the conversation message c1 and returns the conversation route c2
    Then the shop service keeps the conversation route c2
    And the conversation message c1 has the conversation handoff c3
    And the shop service answers the conversation message c1 with the conversation handoff c3
    And the shop service keeps the node run n1
    And the node run n1 denies no tool call

  @r16
  Scenario: A conversation message judged to take the route shape has its route kept and its items shaped by the shop agent
    Given a conversation message c1
    And the shop service judges the conversation message c1
    And a conversation route c2
    And the destination of the conversation route c2 is `shape`
    And a tool call t1
    When the shop agent completes the request to judge the conversation message c1 and returns the conversation route c2
    Then the shop service keeps the conversation route c2
    And the conversation message c1 has the conversation handoff c3
    And the shop service shapes the items of the conversation message c1 with the conversation handoff c3
    And the shop service keeps the node run n1
    And the node run n1 denies no tool call

  @r17
  Scenario: A conversation message judged to take the route build has its route kept and its items picked by the shop agent, in a node run that may change nothing
    Given a conversation message c1
    And the shop service judges the conversation message c1
    And a conversation route c2
    And the destination of the conversation route c2 is `build`
    And a tool call t1
    And the effect of the tool call t1 is `writing`
    And a tool call t2
    And the effect of the tool call t2 is `writing`
    And a tool call t3
    And the effect of the tool call t3 is `read-only`
    When the shop agent completes the request to judge the conversation message c1 and returns the conversation route c2
    Then the shop service keeps the conversation route c2
    And the conversation message c1 has the conversation handoff c3
    And the shop service picks the items of the conversation message c1 with the conversation handoff c3
    And the shop service keeps the node run n1
    And the node run n1 denies the tool call t1
    And the node run n1 denies the tool call t2
    And the node run n1 does not deny the tool call t3

  @r18
  Scenario: A conversation message whose items the shop agent shapes is taken forward with its answer, what became ready or its one question
    Given a conversation message c1
    And the shop service shapes the items of the conversation message c1
    And the person takes forward the conversation message c1
    When the shop agent completes the request to shape the items of the conversation message c1 and returns a conversation answer c2
    Then the shop service completes the request to take forward the conversation message c1
    And the shop service returns the conversation answer c2

  @r19
  Scenario: A conversation message whose items the shop agent fails to shape fails its taking forward, named
    Given a conversation message c1
    And the shop service shapes the items of the conversation message c1
    And the person takes forward the conversation message c1
    When the shop agent fails the request to shape the items of the conversation message c1
    Then the shop service fails the request to take forward the conversation message c1
    And the shop service names the conversation message c1

  @r20
  Scenario: The items picked for a conversation message are given the go-ahead and a batch is opened
    Given a conversation message c1
    And the shop service picks the items of the conversation message c1
    When the shop agent completes the request to pick the items of the conversation message c1 and returns an item i1
    Then the shop service gives the go-ahead to the item i1
    And the shop service opens the batch b1

  @r21
  Scenario: A conversation message whose items to build are unclear is answered with a question, and no batch is opened
    Given a conversation message c1
    And the shop service picks the items of the conversation message c1
    And the person takes forward the conversation message c1
    When the shop agent refuses the request to pick the items of the conversation message c1 with a question q1
    Then the shop service completes the request to take forward the conversation message c1
    And the shop service returns the conversation answer c2
    And the conversation answer c2 holds the question q1
    And the shop service does not open a batch

  @r22
  Scenario: A conversation message whose items the shop agent fails to pick fails its taking forward, named
    Given a conversation message c1
    And the shop service picks the items of the conversation message c1
    And the person takes forward the conversation message c1
    When the shop agent fails the request to pick the items of the conversation message c1
    Then the shop service fails the request to take forward the conversation message c1
    And the shop service names the conversation message c1

  @r23
  Scenario: A batch opened for a conversation message has its run started, detached
    Given a conversation route c2
    And the destination of the conversation route c2 is `build`
    And a conversation message c1
    And the conversation message c1 has the conversation route c2
    And a batch b1
    And the context service opens the batch b1
    When the batches service completes the request to open the batch b1
    Then the shop service starts the run of the batch b1

  @r24
  Scenario: A conversation message whose batch run is started is answered with the batch and its items, the run not waited for
    Given a conversation route c2
    And the destination of the conversation route c2 is `build`
    And a conversation message c1
    And the conversation message c1 has the conversation route c2
    And a batch b1
    And the shop service starts the run of the batch b1
    And the person takes forward the conversation message c1
    And an item i1
    And the batch b1 holds the item i1
    And an item i2
    And the batch b1 holds the item i2
    And an item i3
    And the batch b1 does not hold the item i3
    When the shop service completes the request to start the run of the batch b1
    Then the shop service completes the request to take forward the conversation message c1
    And the shop service returns the conversation answer c3
    And the conversation answer c3 holds the batch b1
    And the shop service names the item i1
    And the shop service names the item i2
    And the shop service does not name the item i3

  @r25
  Scenario: A conversation message to build while another batch is being built is answered with that batch, and no run is started
    Given a conversation route c2
    And the destination of the conversation route c2 is `build`
    And a conversation message c1
    And the conversation message c1 has the conversation route c2
    And a batch b1
    And the status of the batch b1 is `building`
    And a batch b2
    And the context service opens the batch b2
    And the person takes forward the conversation message c1
    When the batches service refuses the request to open the batch b2 with the `batch being built` reason
    Then the shop service completes the request to take forward the conversation message c1
    And the shop service returns the conversation answer c3
    And the conversation answer c3 holds the batch b2
    And the shop service does not start the run of a batch

  @r26
  Scenario: A conversation message to build while another batch is in review is answered with that batch, and no run is started
    Given a conversation route c2
    And the destination of the conversation route c2 is `build`
    And a conversation message c1
    And the conversation message c1 has the conversation route c2
    And a batch b1
    And the status of the batch b1 is `in-review`
    And a batch b2
    And the context service opens the batch b2
    And the person takes forward the conversation message c1
    When the batches service refuses the request to open the batch b2 with the `batch in review` reason
    Then the shop service completes the request to take forward the conversation message c1
    And the shop service returns the conversation answer c3
    And the conversation answer c3 holds the batch b2
    And the shop service does not start the run of a batch

  @r27
  Scenario: A conversation message whose batch is refused its opening is answered with the reason, and no run is started
    Given a conversation route c2
    And the destination of the conversation route c2 is `build`
    And a conversation message c1
    And the conversation message c1 has the conversation route c2
    And a batch b1
    And the context service opens the batch b1
    And a reason r2
    And a conversation answer c3
    And the person takes forward the conversation message c1
    When the batches service refuses the request to open the batch b1
    Then the shop service completes the request to take forward the conversation message c1
    And the shop service returns the conversation answer c3
    And the conversation answer c3 holds the reason r2
    And the shop service does not start the run of the batch b1

  @r28
  Scenario: A conversation message to build where the graph library is missing opens no batch and is answered with the library and its installation
    Given the presence of `langgraph` is `missing`
    And a conversation message c1
    And the shop service picks the items of the conversation message c1
    And the person takes forward the conversation message c1
    When the shop agent completes the request to pick the items of the conversation message c1 and returns an item i1
    Then the shop service completes the request to take forward the conversation message c1
    And the shop service returns the conversation answer c2
    And the shop service names `langgraph`
    And the shop service names the installation i2
    And this toolchain has the installation i2
    And the shop service does not open a batch

  @r29
  Scenario: A conversation message to build no item of which is ready opens no batch and is answered with the status of each and a question
    Given a conversation message c1
    And an item i1
    And the conversation message c1 asks for the item i1
    And the conversation message c1 asks for no item
    And the shop service picks the items of the conversation message c1
    And a question q1
    And a conversation answer c2
    And the person takes forward the conversation message c1
    When the shop agent completes the request to pick the items of the conversation message c1 and returns the item i1
    Then the shop service completes the request to take forward the conversation message c1
    And the shop service returns the conversation answer c2
    And the conversation answer c2 holds the question q1
    And the shop service names the item i1
    And the shop service names the status of the item i1
    And the shop service does not open a batch
