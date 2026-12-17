---
id: capability/missingmass.io/shopsystem/shopsystem-bdd/graph-runner
kind: capability
title: Graph runner
narrator: the person
group: service
module: graph-runner
specifies: service graph runner
language: codified-2
retired: [g1, r1, g7, r7, g2, r2, g3, r3, g4, r4, g5, r5, g6, r6, g9, r9, g10, r10, g11, r11, g13, r13, g14, r14, g15, r15, g16, r16, g17, r17, g8, r8, g24, r24, g25, r25, g30, r30, g31, r31, g34, r34, g35, r35, g36, r36, g26, r26, g27, r27, g28, r28, g29, r29, g38, r38, g32, r32, g33, r33]
unbuilt: [r40, r41, r42, r43, r44, r45, r46]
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

### [g39] One graph node is run alone for a request, its node run kept in a run log with the agent model and the agent effort it ran on
- [r39] When the specification service runs a graph node for a request, the graph runner shall keep a run log that holds a node run of the graph node, keep an agent model of the node run, keep an agent effort of the node run and complete the request.
Relied on by: graphs#r83

### [g40] A node run of a graph node that has an agent tool has the agent tool
- [r40] While a graph node has an agent tool, when the specification service runs the graph node for a request, the graph runner shall keep a node run that has the agent tool.
Relied on by: graphs#r83

### [g41] A node run of a graph node that has a read-only agent tool has an agent prompt that names it as a lookup to combine in one call
- [r41] While a graph node has an agent tool whose effect is `read-only`, when the specification service runs the graph node for a request, the graph runner shall keep a node run that has an agent prompt that holds the agent tool.
Relied on by: graphs#r83

### [g42] A node run of a graph node that has a read-only agent tool denies a call of the tool that writes
- [r42] While a graph node has an agent tool whose effect is `read-only` and the effect of a tool call for the agent tool is `writing`, when the specification service runs the graph node for a request, the graph runner shall keep a node run that denies the tool call.
Relied on by: graphs#r83

### [g43] A node run of a graph node that has the reviewer role has an agent prompt that tells the reviewer to read files in slices
- [r43] While a graph node has a reviewer, when the specification service runs the graph node for a request, the graph runner shall keep a node run that has an agent prompt that holds a slice rule.
Relied on by: graphs#r83

### [g44] A node run of a graph node that has an agent model runs on the agent model
- [r44] While a graph node has an agent model, when the specification service runs the graph node for a request, the graph runner shall keep a node run that has the agent model.
Relied on by: graphs#r83

### [g45] A node run of a graph node that has an agent effort runs at the agent effort
- [r45] While a graph node has an agent effort, when the specification service runs the graph node for a request, the graph runner shall keep a node run that has the agent effort.
Relied on by: graphs#r83

### [g46] A node run of a graph node that has a plugin agent runs the plugin agent
- [r46] While a graph node has a plugin agent, when the specification service runs the graph node for a request, the graph runner shall keep a node run that has the plugin agent.
Relied on by: graphs#r83

