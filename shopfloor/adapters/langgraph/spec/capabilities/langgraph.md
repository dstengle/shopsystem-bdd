---
id: capability/missingmass.io/shopsystem/shopsystem-bdd/adapter/langgraph/langgraph
kind: capability
title: The LangGraph adapter
narrator: the specification service
group: service
module: graph-runner
specifies: service graph runner
language: codified-2
retired: []
unbuilt: []
---

# The LangGraph adapter

## Purpose

How the LangGraph adapter answers the graph runner port's run with LangGraph, the Claude CLI and the shop's own
commands: a graph run as a LangGraph state graph, each node of a service's operation calling its command and each node
of an agent's operation prompting its plugin agent, each node run's outcome and cost read from what they reply.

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
