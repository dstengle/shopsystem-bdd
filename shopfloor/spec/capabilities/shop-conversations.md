---
id: capability/missingmass.io/shopsystem/shopsystem-bdd/shop-conversations
kind: capability
title: Shop conversations
narrator: the shop service
group: service
module: execution
specifies: service batches
language: codified-2
retired: [g1, r1, r4]
unbuilt: [r5, r6, r7, r8, r9, r10]
---

# Shop conversations

## Purpose
The shop's side of a conversation with the shop: a message of the conversation and its handoff taken forward by the shop's conversation graph, which the graph runner runs, its first node answering the message through the shop agent, a fresh agent run in the shop's repository, so that messaging's shop agent port hands the message to the shop in place of running Claude Code itself; later nodes grow from it.

## Behaviour
### [r2] A conversation message the shop agent answers is taken forward with its answer
When the shop agent completes the request to answer a conversation message and returns a conversation answer, the shop service shall complete the request to take forward the conversation message and return the conversation answer.
graph: shop.converse

### [r3] A conversation message the shop agent fails to answer fails its taking forward, named
If the shop agent fails the request to answer a conversation message, then the shop service shall fail the request to take forward the conversation message and name the conversation message.
graph: shop.converse

### [r5] A conversation message the shop takes forward is routed first
When the person takes forward a conversation message with a conversation handoff, the shop service shall route the conversation message with the conversation handoff.
graph: shop.converse

### [r6] A route rule that matches a conversation message settles its route
While a route rule matches a conversation message, when the shop service routes the conversation message, the shop service shall keep the conversation route of the route rule.

### [r7] A conversation message a route rule settles is answered by the shop agent, whatever its route, in a node run that denies no tool call
While a route rule matches a conversation message, when the shop service completes the request to route the conversation message, the shop service shall answer the conversation message with the conversation handoff of the conversation message and keep a node run that denies no tool call.
graph: shop.converse

### [r8] A conversation message no route rule settles is judged by the shop agent, in a node run that may change nothing
While a conversation message exists and no route rule matches the conversation message, when the shop service completes the request to route the conversation message, the shop service shall judge the conversation message with the conversation handoff of the conversation message and keep a node run that denies every tool call whose effect is `writing`.
graph: shop.converse

### [r9] The route the shop agent judges is kept, and the message is answered by the shop agent, whatever its route
When the shop agent completes the request to judge a conversation message and returns a conversation route, the shop service shall keep the conversation route, answer the conversation message with the conversation handoff of the conversation message and keep a node run that denies no tool call.
graph: shop.converse

### [r10] A conversation message whose route the shop agent cannot tell takes the route answer
If the shop agent fails the request to judge a conversation message, then the shop service shall keep a conversation route whose destination is `answer`, answer the conversation message with the conversation handoff of the conversation message and keep a node run that denies no tool call.
graph: shop.converse

