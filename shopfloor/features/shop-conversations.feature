# generated from spec/capabilities/shop-conversations.md by features generate; do not edit
Feature: Shop conversations
  Narrator: the shop service

  @g2 @r2
  Scenario: A conversation message the shop agent answers is taken forward with its answer
    Given a conversation message c1
    And the shop service answers the conversation message c1
    And the person takes forward the conversation message c1
    When the shop agent completes the request to answer the conversation message c1 and returns a conversation answer c2
    Then the shop service completes the request to take forward the conversation message c1
    And the shop service returns the conversation answer c2

  @g3 @r3
  Scenario: A conversation message the shop agent fails to answer fails its taking forward, named
    Given a conversation message c1
    And the shop service answers the conversation message c1
    And the person takes forward the conversation message c1
    When the shop agent fails the request to answer the conversation message c1
    Then the shop service fails the request to take forward the conversation message c1
    And the shop service names the conversation message c1

  @g4 @r4
  Scenario: A conversation message the shop takes forward is answered by the shop agent in a node run that denies no tool call, so the answer waits for no approval
    Given a conversation message c1
    And a conversation handoff c2
    And a tool call t1
    When the person takes forward the conversation message c1 with the conversation handoff c2
    Then the shop service answers the conversation message c1 with the conversation handoff c2
    And the shop service keeps the node run n1
    And the node run n1 denies no tool call
