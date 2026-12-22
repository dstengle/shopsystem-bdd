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

  @r7
  Scenario: A conversation message a route rule settles is answered by the shop agent, whatever its route, in a node run that denies no tool call
    Given a route rule r1
    And a conversation message c1
    And the route rule r1 matches the conversation message c1
    And the shop service routes the conversation message c1
    And a tool call t1
    When the shop service completes the request to route the conversation message c1
    Then the conversation message c1 has the conversation handoff c2
    And the shop service answers the conversation message c1 with the conversation handoff c2
    And the shop service keeps the node run n1
    And the node run n1 denies no tool call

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

  @r9
  Scenario: The route the shop agent judges is kept, and the message is answered by the shop agent, whatever its route
    Given a conversation message c1
    And the shop service judges the conversation message c1
    And a tool call t1
    When the shop agent completes the request to judge the conversation message c1 and returns a conversation route c2
    Then the shop service keeps the conversation route c2
    And the conversation message c1 has the conversation handoff c3
    And the shop service answers the conversation message c1 with the conversation handoff c3
    And the shop service keeps the node run n1
    And the node run n1 denies no tool call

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
