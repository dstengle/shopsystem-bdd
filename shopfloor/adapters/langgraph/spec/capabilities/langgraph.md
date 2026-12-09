---
id: capability/missingmass.io/shopsystem/shopsystem-bdd/adapter/langgraph/langgraph
kind: capability
title: The LangGraph adapter
narrator: the specification service
group: service
module: graph-runner
specifies: service graph runner
language: codified-2
retired: [r8]
unbuilt: []
---

# The LangGraph adapter

## Purpose

How the LangGraph adapter answers the graph runner port's run with LangGraph, the Claude CLI and the shop's own
commands: a graph run as a LangGraph state graph, each node of a service's operation calling its command and each node
of an agent's operation prompting its plugin agent, each node run's outcome and cost read from what they reply, and
the things a graph transition's precondition is of read through the shop's read: each read binding's command given
the id of each thing the run's request names that its binding's operation takes, and no other, the read objects those
at its reply path in the command's reply, and a read the shop refuses, or a read object without a model attribute its
read binding supplies, failing the run as broken, naming them (decision 0115).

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

### [g9] The read objects are those at the read binding's reply path, not the whole reply
- [r9] While a read binding has a reply path and the reply path holds a read object, when the shop completes the request to read the read binding and returns an envelope, the graph runner shall keep the read object.

```given
the read binding `r1` holds:
  {"command": "work batch status --json", "reply path": "batch.tasks", "reply": {"batch": {"id": "batch-303", "status": "open", "tasks": [{"id": "batch-303-t1", "item": "i1290"}, {"id": "batch-303-t2", "item": "i1291"}]}}}
```

### [g10] A read object without a model attribute its read binding supplies fails the run as broken, naming them
- [r10] While a read binding supplies a model attribute and the reply path of the read binding holds a read object that does not have the model attribute, if the specification service runs a graph that holds the read binding with a shared referent, then the graph runner shall fail the request and name the read binding, the read object and the model attribute.

### [g11] A read binding is read with a thing the run's request names that its operation takes
- [r11] While a read binding takes a shared referent, when the specification service runs a graph that holds the read binding with the shared referent, the graph runner shall read the read binding with the shared referent.

### [g12] A read binding is not read with a thing the run's request names that its operation does not take
- [r12] When the specification service runs a graph that holds a read binding with a shared referent that the read binding does not take, the graph runner shall not read the read binding with the shared referent.

### [g13] A read the shop refuses fails the run as broken, naming the read binding and the error
- [r13] If the shop refuses the request to read a read binding with an error, then the graph runner shall fail the request and name the read binding and the error.
