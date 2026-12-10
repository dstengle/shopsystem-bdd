---
id: capability/missingmass.io/shopsystem/shopsystem-bdd/graph-runner
kind: capability
title: Graph runner
narrator: the person
group: service
module: graph-runner
specifies: service graph runner
language: codified-2
retired: []
unbuilt: [r16, r17]
---

# Graph runner

## Purpose
An operation's graph run through a driven port, the graph runner: from the request of its entry node's operation, a graph transition taken on the outcome, the refusal reason or the condition of the thing the run's request names, the things a fan-out ranges over and a forwarded thing taken on, and a run refused naming each node run already done with its outcome and cost.

## Behaviour
### [g1] A run takes the graph transition that leaves a node on the outcome of the node's run
- [r1] While a graph node has a node run that has an operation outcome and a graph transition that leaves the graph node holds the operation outcome and the graph transition holds no precondition and the graph transition reaches another graph node, when the specification service runs a graph that holds the graph transition, the graph runner shall keep a node run of the graph node.
Relied on by: graphs#r60

### [g2] A run takes the graph transition that leaves a node on the refusal reason of the node's run
- [r2] While a graph node has a node run that has a replied reason and a graph transition that leaves the graph node holds the replied reason and the graph transition holds no precondition and the graph transition reaches another graph node, when the specification service runs a graph that holds the graph transition, the graph runner shall keep a node run of the graph node.
Relied on by: graphs#r60

### [g3] A run takes a graph transition with a precondition only while the thing its request names satisfies the precondition
- [r3] While a graph node has a node run that has an operation outcome and a graph transition that leaves the graph node holds the operation outcome and the graph transition binds a shared referent and the graph transition holds a precondition that the shared referent satisfies and the graph transition reaches another graph node, when the specification service runs a graph that holds the graph transition with the shared referent, the graph runner shall keep a node run of the graph node.
Relied on by: graphs#r60

### [g4] A run does not take a graph transition whose precondition the thing its request names does not satisfy
- [r4] While a graph transition binds a shared referent and the graph transition holds a precondition and the shared referent satisfies no precondition that the graph transition holds and the graph transition reaches a graph node and one graph transition reaches the graph node, when the specification service runs a graph that holds the graph transition with the shared referent, the graph runner shall not keep a node run of the graph node.
Relied on by: graphs#r60

### [g5] A run requests the node a fan-out reaches once for each thing the fan-out ranges over
- [r5] While a graph holds a graph transition that holds a fan-out and the graph transition reaches a graph node and the fan-out holds a read object, when the specification service runs the graph, the graph runner shall keep a node run of the graph node that takes the read object.
Relied on by: graphs#r60

### [g6] A forwarding transition's node acts on the thing the node it leaves acted on
- [r6] While a graph holds a graph transition that forwards a forwarded referent and the graph transition leaves a graph node that has a node run that takes a read object and the graph transition reaches another graph node, when the specification service runs the graph, the graph runner shall keep a node run of the graph node that takes the read object.
Relied on by: graphs#r60

### [g7] A run without the thing a transition binds is refused
- [r7] While a graph holds a graph transition for a requirement and the graph transition binds a shared referent, if the specification service runs the graph without a shared referent, then the graph runner shall refuse the request and name the requirement and the shared referent.
Relied on by: graphs#r60

### [g8] A node outcome no transition takes refuses the run, naming each node run with its outcome and cost
- [r8] While a graph holds a graph node that ends with an operation outcome and no graph transition that leaves the graph node holds the operation outcome, if the specification service runs the graph, then the graph runner shall refuse the request and name the graph node, the operation outcome, every node run of the graph, the operation outcome of every node run of the graph and the cost of every node run of the graph.
Relied on by: graphs#r60

### [g9] A fan-out without its trigger referent refuses the run, naming each node run with its outcome and cost
- [r9] While a graph holds a graph transition that holds a fan-out and the graph transition reaches a graph node and the fan-out holds a trigger referent, if the specification service runs the graph without a trigger referent, then the graph runner shall refuse the request and name the graph node, the trigger referent, every node run of the graph, the operation outcome of every node run of the graph and the cost of every node run of the graph.
Relied on by: graphs#r60

### [g10] A fan-out over no thing refuses the run, naming each node run with its outcome and cost
- [r10] While a graph holds a graph transition that holds a fan-out and the graph transition reaches a graph node and the fan-out holds no read object, if the specification service runs the graph, then the graph runner shall refuse the request and name the graph node, the fan-out, every node run of the graph, the operation outcome of every node run of the graph and the cost of every node run of the graph.
Relied on by: graphs#r60

### [g13] A node outcome whose one transition's precondition the thing its request names does not satisfy refuses the run, naming each node run with its outcome and cost
- [r13] While a graph transition binds a shared referent and the graph transition holds a precondition and the shared referent satisfies no precondition that the graph transition holds and the graph transition leaves a graph node and the graph transition holds an operation outcome and the graph node has a node run that has the operation outcome and one graph transition that leaves the graph node holds the operation outcome, if the specification service runs a graph that holds the graph transition with the shared referent, then the graph runner shall refuse the request and name the graph node, the operation outcome, every node run of the graph, the operation outcome of every node run of the graph and the cost of every node run of the graph.
Relied on by: graphs#r60

### [g11] A node reached from a refused node run takes the refusal's reason as its question
- [r11] While a graph holds a graph transition that leaves a graph node that has a node run that has a replied reason and the graph transition reaches another graph node, when the specification service runs the graph, the graph runner shall keep a node run of the graph node that takes a question that holds the replied reason.
Relied on by: graphs#r60

### [g14] A run takes a graph transition that inherits a referent only while the thing the node it leaves acted on satisfies its precondition
- [r14] While a graph transition leaves a graph node that has a node run that takes a read object and the graph transition inherits a shared referent and the graph transition holds a precondition that the shared referent satisfies and the graph transition reaches another graph node, when the specification service runs a graph that holds the graph transition, the graph runner shall keep a node run of the graph node.
Relied on by: graphs#r60

```given
the precondition `p1` holds "the status of the note is draft"
the read object `r1` holds "note-1, a note whose status is draft"
the graph `g4` holds "a run whose request names note-2, a note whose status is active"
```

### [g15] A run does not take a graph transition that inherits a referent the thing the node it leaves acted on is, when that thing does not satisfy its precondition
- [r15] While a graph transition inherits a shared referent and the graph transition holds a precondition and the shared referent satisfies no precondition that the graph transition holds and the graph transition reaches a graph node and one graph transition reaches the graph node, when the specification service runs a graph that holds the graph transition, the graph runner shall not keep a node run of the graph node.
Relied on by: graphs#r60

### [g16] A run requests the node a fan-out reaches for each thing that meets both of its whose clauses
- [r16] While a graph holds a graph transition that holds a fan-out and the graph transition reaches a graph node and the fan-out holds two restrictions that a read object satisfies, when the specification service runs the graph, the graph runner shall keep a node run of the graph node that takes the read object.
Relied on by: graphs#r60

```given
the restriction `r1` holds "whose triage is `fix now`"
the restriction `r3` holds "whose status is `open`"
the read object `r2` holds "finding-1, a review finding whose triage is `fix now` and whose status is `open`"
the fan-out `f1` holds:
  | review finding | triage | status |
  | finding-1 | fix now | open |
  | finding-2 | fix now | corrected |
  | finding-3 | observation | open |
```

### [g17] A run does not request the node a fan-out reaches for a thing that meets only one of its whose clauses
- [r17] While a graph holds a graph transition that holds a fan-out and the graph transition reaches a graph node and the fan-out holds a restriction that a read object satisfies and the fan-out holds another restriction that the read object does not satisfy, if the specification service runs the graph, then the graph runner shall not keep a node run of the graph node that takes the read object.
Relied on by: graphs#r60

```given
the restriction `r1` holds "whose triage is `fix now`"
the restriction `r3` holds "whose status is `open`"
the read object `r2` holds "finding-2, a review finding whose triage is `fix now` and whose status is `corrected`"
the fan-out `f1` holds:
  | review finding | triage | status |
  | finding-1 | fix now | open |
  | finding-2 | fix now | corrected |
  | finding-3 | observation | open |
```

