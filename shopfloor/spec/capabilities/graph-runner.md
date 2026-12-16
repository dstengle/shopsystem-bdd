---
id: capability/missingmass.io/shopsystem/shopsystem-bdd/graph-runner
kind: capability
title: Graph runner
narrator: the person
group: service
module: graph-runner
specifies: service graph runner
language: codified-2
retired: [g1, r1, g7, r7, g2, r2, g3, r3, g4, r4, g5, r5, g6, r6, g9, r9, g10, r10, g11, r11, g13, r13, g14, r14, g15, r15, g16, r16, g17, r17, g8, r8, g24, r24, g25, r25]
unbuilt: [r39]
---

# Graph runner

## Purpose
An operation's graph run through a driven port, the graph runner: from the request of its entry node's operation, a graph transition taken on the outcome, the refusal reason or the condition of the thing the run's request names, the things a fan-out ranges over and a forwarded thing taken on, and a run refused naming each node run already done with its outcome and cost.

## Behaviour
### [g18] A run keeps a node run for each next request its routing returns, taking the things it holds and the reply it follows
- [r18] While a node run of a graph has a next request for an operation, when the specification service runs the graph, the graph runner shall keep a node run that takes the next request.
Relied on by: graphs#r70

### [g19] A run routes each node run of its graph, with its outcome, its reason and its reply
- [r19] While a graph holds a graph node that has a node run, when the specification service runs the graph, the graph runner shall route the node run.
Relied on by: graphs#r70

### [g20] A run without a thing its entry operation takes is refused, naming the operation and the thing
- [r20] While an operation takes a shared referent, if the specification service runs a graph for the operation without a shared referent, then the graph runner shall refuse the request and name the operation and the shared referent.
Relied on by: graphs#r70

### [g21] A routing that returns an exit node ends the run with the outcome of the exit node
- [r21] While a node run of a graph has an exit node for an operation outcome, when the specification service runs the graph, the graph runner shall return the operation outcome.
Relied on by: graphs#r70

### [g22] A run that ends with no exit node is refused, naming its last node runs
- [r22] While a graph has no node run that has an exit node and the graph has no node run that has a next request that no node run takes, if the specification service runs the graph, then the graph runner shall refuse the request and name every node run of the graph that has no next request and the `run ending with no exit` reason.
Relied on by: graphs#r70

### [g23] graph-runner's node-outcome refusal (r8) is relied on by graphs#r70, the line a run is started by, not the retired graphs#r60, so spec check's v_pb3 and v_pb4 pass
- [r23] While a graph holds a graph node that ends with an operation outcome and no graph transition that leaves the graph node holds the operation outcome, if the specification service runs the graph, then the graph runner shall refuse the request and name the graph node, the operation outcome, every node run of the graph, the operation outcome of every node run of the graph and the cost of every node run of the graph.
Relied on by: graphs#r70

### [g26] A node run of a node whose binding grants an agent tool has the agent tool
- [r26] While an adapter contract holds a node binding for an operation and the node binding grants an agent tool and a graph holds a graph node for the operation, when the specification service runs the graph, the graph runner shall keep a node run of the graph node that has the agent tool.
Relied on by: graphs#r70

### [g27] A node run of a node whose binding grants a read-only agent tool has an agent prompt that names it as a lookup to combine in one call
- [r27] While an adapter contract holds a node binding for an operation and the node binding grants an agent tool whose effect is `read-only` and a graph holds a graph node for the operation, when the specification service runs the graph, the graph runner shall keep a node run of the graph node that has an agent prompt that holds the agent tool.
Relied on by: graphs#r70

### [g28] A node run of a node whose binding grants a read-only agent tool denies a call of the tool that writes a file
- [r28] While an adapter contract holds a node binding for an operation and the node binding grants an agent tool whose effect is `read-only` and the effect of a tool call for the agent tool is `writing` and a graph holds a graph node for the operation, when the specification service runs the graph, the graph runner shall keep a node run of the graph node that denies the tool call.
Relied on by: graphs#r70

### [g29] A node run of a node whose binding has the reviewer role has an agent prompt that tells the reviewer to read files in slices
- [r29] While an adapter contract holds a node binding for an operation and the node binding has a reviewer and a graph holds a graph node for the operation, when the specification service runs the graph, the graph runner shall keep a node run of the graph node that has an agent prompt that holds a slice rule.
Relied on by: graphs#r70

### [g38] A node run of a node whose agent role has an agent model in the settings file runs on it, where no node setting gives the node its own
- [r38] While an adapter contract holds a node binding for an operation and the node binding has an agent role and a settings file holds the agent role and the agent role has an agent model and no node setting that has an agent model overrides the node binding and a graph holds a graph node for the operation, when the specification service runs the graph, the graph runner shall keep a node run of the graph node that has the agent model.
Relied on by: graphs#r70

### [g30] A node run of a node whose agent role no settings file holds runs on opus, where no node setting gives the node its own agent model
- [r30] While an adapter contract holds a node binding for an operation and the node binding has an agent role and no settings file holds the agent role and no node setting that has an agent model overrides the node binding and a graph holds a graph node for the operation, when the specification service runs the graph, the graph runner shall keep a node run of the graph node that has an agent model whose variant is `opus`.
Relied on by: graphs#r70

### [g31] A node run runs on the agent model a node setting gives its node, in place of its agent role's
- [r31] While an adapter contract holds a node binding for an operation and a settings file holds a node setting and the node setting overrides the node binding and the node setting has an agent model and a graph holds a graph node for the operation, when the specification service runs the graph, the graph runner shall keep a node run of the graph node that has the agent model.
Relied on by: graphs#r70

### [g32] A node run runs at the agent effort a node setting gives its node, in place of its agent role's
- [r32] While an adapter contract holds a node binding for an operation and a settings file holds a node setting and the node setting overrides the node binding and the node setting has an agent effort and a graph holds a graph node for the operation, when the specification service runs the graph, the graph runner shall keep a node run of the graph node that has the agent effort.
Relied on by: graphs#r70

### [g33] A node run runs the plugin agent a node setting gives its node, in place of its agent role's and its binding's
- [r33] While an adapter contract holds a node binding for an operation and a settings file holds a node setting and the node setting overrides the node binding and the node setting has a plugin agent and a graph holds a graph node for the operation, when the specification service runs the graph, the graph runner shall keep a node run of the graph node that has the plugin agent.
Relied on by: graphs#r70

### [g34] A node run of a node whose agent role has an agent effort in the settings file runs at it, where no node setting gives the node its own
- [r34] While an adapter contract holds a node binding for an operation and the node binding has an agent role and a settings file holds the agent role and the agent role has an agent effort and no node setting that has an agent effort overrides the node binding and a graph holds a graph node for the operation, when the specification service runs the graph, the graph runner shall keep a node run of the graph node that has the agent effort.
Relied on by: graphs#r70

### [g35] A node run of a node whose agent role has a plugin agent in the settings file runs it, where no node setting gives the node its own
- [r35] While an adapter contract holds a node binding for an operation and the node binding has an agent role and a settings file holds the agent role and the agent role has a plugin agent and no node setting that has a plugin agent overrides the node binding and a graph holds a graph node for the operation, when the specification service runs the graph, the graph runner shall keep a node run of the graph node that has the plugin agent.
Relied on by: graphs#r70

### [g36] A node run of a node whose agent role no settings file holds runs its binding's plugin agent, where no node setting gives the node its own
- [r36] While an adapter contract holds a node binding for an operation and the node binding has an agent role and the node binding has a plugin agent and no settings file holds the agent role and no node setting that has a plugin agent overrides the node binding and a graph holds a graph node for the operation, when the specification service runs the graph, the graph runner shall keep a node run of the graph node that has the plugin agent.
Relied on by: graphs#r70

### [g39] One graph node is run alone for a request, its node run kept in a run log with the agent model and the agent effort it ran on
- [r39] When the specification service runs a graph node for a request, the graph runner shall keep a run log that holds a node run of the graph node, keep an agent model of the node run, keep an agent effort of the node run and complete the request.
Relied on by: graphs#r83

