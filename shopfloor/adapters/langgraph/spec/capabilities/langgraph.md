---
id: capability/missingmass.io/shopsystem/shopsystem-bdd/adapter/langgraph/langgraph
kind: capability
title: The LangGraph adapter
narrator: the specification service
group: service
module: graph-runner
specifies: service graph runner
language: codified-2
retired: [r8, r9, r10, r11, r12, r13]
---

# The LangGraph adapter

## Purpose

How the LangGraph adapter answers the graph runner port's run with LangGraph, the Claude CLI and the shop's own
commands: a graph run as a LangGraph state graph, each node of a service's operation calling its command and each node
of an agent's operation prompting its plugin agent, and each node run's outcome and cost read from what they reply.
Since decision 0193 each node run is routed by the shop's route command, `work batch route` of the batches service: a
next request carrying a thing beyond the run's own is sent with the reply it follows, an exit node it returns sets the
run's outcome, its refusal refuses the run, and a command's `bad usage` fails the run as broken, never routed. A run
reads nothing and evaluates no condition (i1383, i1384).

## Behaviour

### [g1] A run compiles a state graph of the graph
- [r1] When the specification service runs a graph, the graph runner shall compile a state graph of the graph.

### [g2] A state graph compiled is invoked
- [r2] When LangGraph completes the request to compile a state graph, the graph runner shall invoke the state graph.

### [g3] A state graph invoked keeps the node runs of the graph
- [r3] When LangGraph completes the request to invoke a state graph of a graph, the graph runner shall keep every node run of the graph.

### [g4] A node of a service's operation calls the command its operation is bound to
- [r4] While a graph holds a graph node and the graph node has a command, when the specification service runs the graph, the graph runner shall call the command.

### [g5] A node of an agent's operation prompts its plugin agent through the Claude CLI
- [r5] While a graph holds a graph node and the graph node has a plugin agent, when the specification service runs the graph, the graph runner shall prompt the plugin agent.

### [g6] The outcome a command's envelope names is the node run's outcome
- [r6] When the shop completes the request to call a command and returns an envelope, the graph runner shall keep a node run that has the operation outcome of the envelope.

### [g7] The outcome and the cost of the Claude CLI's final result are the node run's
- [r7] When the Claude CLI completes the request to prompt a plugin agent and returns a final result, the graph runner shall keep a node run that has the operation outcome of the final result and the cost of the final result.

### [g14] Each node run is routed by the route command
- [r14] When the graph runner keeps a node run, the graph runner shall route the node run.

### [g15] A next request that carries a thing beyond the run's own is sent, with the reply it follows
- [r15] When the shop completes the request to route a node run and returns a next request that carries a shared referent, the graph runner shall send the next request.

### [g16] An exit node the route returns sets the run's outcome
- [r16] When the shop completes the request to route a node run and returns an exit node, the graph runner shall return the operation outcome of the exit node.

### [g17] A command's bad usage fails the run as broken, never routed
- [r17] When the shop completes the request to call a command and returns an envelope that has the `bad usage` error, the graph runner shall fail the request.

### [g18] A node run the route refuses refuses the run
- [r18] If the shop refuses the request to route a node run with an error, then the graph runner shall refuse the request.

### [g19] A next request sent is a node run kept
- [r19] When LangGraph completes the request to send a next request, the graph runner shall keep a node run.
