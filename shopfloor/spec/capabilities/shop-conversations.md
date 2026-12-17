---
id: capability/missingmass.io/shopsystem/shopsystem-bdd/shop-conversations
kind: capability
title: Shop conversations
narrator: the shop service
group: service
module: execution
specifies: service batches
language: codified-2
retired: [g1, r1]
unbuilt: [r4]
---

# Shop conversations

## Purpose
The shop's side of a conversation with the shop: a message of the conversation and its handoff taken forward by the shop's conversation graph, which the graph runner runs, its first node answering the message through the shop agent, a fresh agent run in the shop's repository, so that messaging's shop agent port hands the message to the shop in place of running Claude Code itself; later nodes grow from it.

## Behaviour
### [g2] A conversation message the shop agent answers is taken forward with its answer
graph: shop.converse
- [r2] When the shop agent completes the request to answer a conversation message and returns a conversation answer, the shop service shall complete the request to take forward the conversation message and return the conversation answer.

### [g3] A conversation message the shop agent fails to answer fails its taking forward, named
graph: shop.converse
- [r3] If the shop agent fails the request to answer a conversation message, then the shop service shall fail the request to take forward the conversation message and name the conversation message.

### [g4] A conversation message the shop takes forward is answered by the shop agent in a node run that denies no tool call, so the answer waits for no approval
graph: shop.converse
- [r4] When the person takes forward a conversation message with a conversation handoff, the shop service shall answer the conversation message with the conversation handoff and keep a node run that denies no tool call.

