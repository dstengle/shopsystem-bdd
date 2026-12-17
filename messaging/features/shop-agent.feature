# generated from spec/capabilities/shop-agent.md by features generate; do not edit
Feature: Shop agent
  Narrator: the person

  @g1 @r1
  Scenario: The shop agent answers a message of a conversation with the shop in a fresh agent run in the shop's repository, given a handoff of the conversation and the message
    Given a conversation c1
    And the conversation c1 is with the shop
    And a last message l1
    And the conversation c1 has the last message l1
    And a handoff h1
    And an agent run a1
    When the runs service answers the last message l1 through the shop agent
    Then the shop has the repository r1
    And the conversation c1 has the handoff h1
    And the shop agent keeps the agent run a1
    And the repository r1 holds the agent run a1
    And the agent run a1 holds the handoff h1
    And the agent run a1 holds the last message l1
    And the shop agent keeps the last message l1
    And the shop agent returns the answer a2
    And the answer a2 follows the last message l1
