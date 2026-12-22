---
id: capability/missingmass.io/shopsystem/shopsystem-bdd/shop-conversations
kind: capability
title: Shop conversations
narrator: the shop service
group: service
module: execution
specifies: service batches
language: codified-2
retired: [g1, r1, r4, r7, r9]
unbuilt: [r28, r29]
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

### [r8] A conversation message no route rule settles is judged by the shop agent, in a node run that may change nothing
While a conversation message exists and no route rule matches the conversation message, when the shop service completes the request to route the conversation message, the shop service shall judge the conversation message with the conversation handoff of the conversation message and keep a node run that denies every tool call whose effect is `writing`.
graph: shop.converse

### [r10] A conversation message whose route the shop agent cannot tell takes the route answer
If the shop agent fails the request to judge a conversation message, then the shop service shall keep a conversation route whose destination is `answer`, answer the conversation message with the conversation handoff of the conversation message and keep a node run that denies no tool call.
graph: shop.converse

### [r12] A conversation message a route rule settles on a route other than shape and build is answered by the shop agent, in a node run that denies no tool call
While a route rule matches a conversation message and the route rule has a conversation route and the destination of the conversation route is not `shape` or `build`, when the shop service completes the request to route the conversation message, the shop service shall answer the conversation message with the conversation handoff of the conversation message and keep a node run that denies no tool call.
graph: shop.converse

### [r13] A conversation message a route rule settles on shape has its items shaped by the shop agent, in a node run that denies no tool call
While a route rule matches a conversation message and the route rule has a conversation route whose destination is `shape`, when the shop service completes the request to route the conversation message, the shop service shall shape the items of the conversation message with the conversation handoff of the conversation message and keep a node run that denies no tool call.
graph: shop.converse

### [r14] A conversation message a route rule settles on build has its items picked by the shop agent, in a node run that may change nothing
While a route rule matches a conversation message and the route rule has a conversation route whose destination is `build`, when the shop service completes the request to route the conversation message, the shop service shall pick the items of the conversation message with the conversation handoff of the conversation message and keep a node run that denies every tool call whose effect is `writing`.
graph: shop.converse

### [r15] A conversation message judged to take a route other than shape and build has its route kept and is answered by the shop agent
When the shop agent completes the request to judge a conversation message and returns a conversation route whose destination is not `shape` and whose destination is not `build`, the shop service shall keep the conversation route, answer the conversation message with the conversation handoff of the conversation message and keep a node run that denies no tool call.
graph: shop.converse

### [r16] A conversation message judged to take the route shape has its route kept and its items shaped by the shop agent
When the shop agent completes the request to judge a conversation message and returns a conversation route whose destination is `shape`, the shop service shall keep the conversation route, shape the items of the conversation message with the conversation handoff of the conversation message and keep a node run that denies no tool call.
graph: shop.converse

### [r17] A conversation message judged to take the route build has its route kept and its items picked by the shop agent, in a node run that may change nothing
When the shop agent completes the request to judge a conversation message and returns a conversation route whose destination is `build`, the shop service shall keep the conversation route, pick the items of the conversation message with the conversation handoff of the conversation message and keep a node run that denies every tool call whose effect is `writing`.
graph: shop.converse

### [r18] A conversation message whose items the shop agent shapes is taken forward with its answer, what became ready or its one question
When the shop agent completes the request to shape the items of a conversation message and returns a conversation answer, the shop service shall complete the request to take forward the conversation message and return the conversation answer.
graph: shop.converse

### [r19] A conversation message whose items the shop agent fails to shape fails its taking forward, named
If the shop agent fails the request to shape the items of a conversation message, then the shop service shall fail the request to take forward the conversation message and name the conversation message.
graph: shop.converse

### [r20] The items picked for a conversation message are given the go-ahead and a batch is opened
When the shop agent completes the request to pick the items of a conversation message and returns an item, the shop service shall give the go-ahead to the item and open a batch.
graph: shop.converse

### [r21] A conversation message whose items to build are unclear is answered with a question, and no batch is opened
If the shop agent refuses the request to pick the items of a conversation message with a question, then the shop service shall complete the request to take forward the conversation message, return a conversation answer that holds the question and not open a batch.
graph: shop.converse

### [r22] A conversation message whose items the shop agent fails to pick fails its taking forward, named
If the shop agent fails the request to pick the items of a conversation message, then the shop service shall fail the request to take forward the conversation message and name the conversation message.
graph: shop.converse

### [r23] A batch opened for a conversation message has its run started, detached
While a conversation message has a conversation route whose destination is `build`, when the batches service completes the request to open a batch, the shop service shall start the run of the batch.
graph: shop.converse

### [r24] A conversation message whose batch run is started is answered with the batch and its items, the run not waited for
While a conversation message has a conversation route whose destination is `build`, when the shop service completes the request to start the run of a batch, the shop service shall complete the request to take forward the conversation message, return a conversation answer that holds the batch and name every item in the batch.
graph: shop.converse

### [r25] A conversation message to build while another batch is being built is answered with that batch, and no run is started
While a conversation message has a conversation route whose destination is `build` and a batch is `building`, if the batches service refuses the request to open another batch with the `batch being built` reason, then the shop service shall complete the request to take forward the conversation message, return a conversation answer that holds the batch and not start the run of a batch.
graph: shop.converse

### [r26] A conversation message to build while another batch is in review is answered with that batch, and no run is started
While a conversation message has a conversation route whose destination is `build` and a batch is `in-review`, if the batches service refuses the request to open another batch with the `batch in review` reason, then the shop service shall complete the request to take forward the conversation message, return a conversation answer that holds the batch and not start the run of a batch.
graph: shop.converse

### [r27] A conversation message whose batch is refused its opening is answered with the reason, and no run is started
While a conversation message has a conversation route whose destination is `build`, if the batches service refuses the request to open a batch, then the shop service shall complete the request to take forward the conversation message, return a conversation answer that holds a reason and not start the run of the batch.
graph: shop.converse

### [r28] A conversation message to build where the graph library is missing opens no batch and is answered with the library and its installation
While `langgraph` is `missing`, if the shop agent completes the request to pick the items of a conversation message and returns an item, then the shop service shall complete the request to take forward the conversation message, return a conversation answer, name `langgraph` and the installation of the toolchain and not open a batch.
graph: shop.converse

### [r29] A conversation message to build no item of which is ready opens no batch and is answered with the status of each and a question
While a conversation message asks for an item and the conversation message asks for no item whose status is `ready`, if the shop agent completes the request to pick the items of the conversation message and returns the item, then the shop service shall complete the request to take forward the conversation message, return a conversation answer that holds a question, name the item and the status of the item and not open a batch.
graph: shop.converse

