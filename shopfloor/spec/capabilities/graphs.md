---
id: capability/missingmass.io/shopsystem/shopsystem-bdd/graphs
kind: capability
title: Graphs
narrator: the person
group: service
module: specification
specifies: service language
language: codified-2
retired: []
unbuilt: [r22, r23, r24, r25, r26]
---

# Graphs

## Purpose
A specification's requirement lines, or one capability's, compiled into a graph of the operations they name and the transitions between them, and the graph rendered as a Mermaid flowchart.

## Behaviour
### [g1] A graph holds a node for each operation a requirement's trigger requests, with the operation's outcomes
- [r1] While a requirement in a specification governs an operation, when the person compiles the specification, the specification service shall return a graph that holds a graph node for the operation that holds every operation outcome of the operation.

### [g2] A graph holds a node for each operation a requirement's response requests, with the operation's outcomes
- [r2] While a requirement in a specification requests an operation, when the person compiles the specification, the specification service shall return a graph that holds a graph node for the operation that holds every operation outcome of the operation.

### [g3] A graph holds a node for each operation a requirement's trigger replies to, with the operation's outcomes
- [r3] While a requirement in a specification has a replied operation, when the person compiles the specification, the specification service shall return a graph that holds a graph node for the replied operation that holds every operation outcome of the replied operation.

### [g4] A requirement whose trigger is a request of one operation and whose response requests another is a transition that leaves the first operation's node
- [r4] While a requirement in a specification requests an operation and the requirement governs another operation, when the person compiles the specification, the specification service shall return a graph that holds a graph transition for the requirement that leaves a graph node for the operation.

### [g5] A requirement whose trigger is a reply of one operation and whose response requests another is a transition that leaves the replied operation's node
- [r5] While a requirement in a specification requests an operation and the requirement has a replied operation, when the person compiles the specification, the specification service shall return a graph that holds a graph transition for the requirement that leaves a graph node for the replied operation.

### [g6] A transition reaches the node of the operation its requirement's response requests
- [r6] While a requirement in a specification requests an operation and the requirement has a trigger, when the person compiles the specification, the specification service shall return a graph that holds a graph transition for the requirement that reaches a graph node for the operation.

### [g7] A transition names the outcome its requirement's trigger is on
- [r7] While a requirement in a specification requests an operation and the requirement handles an operation outcome, when the person compiles the specification, the specification service shall return a graph that holds a graph transition for the requirement that holds the operation outcome.

### [g8] A transition names the refusal reason its requirement's trigger is on
- [r8] While a requirement in a specification requests an operation and the requirement has a replied reason, when the person compiles the specification, the specification service shall return a graph that holds a graph transition for the requirement that holds the replied reason.

### [g9] A transition names its requirement's guard
- [r9] While a requirement in a specification requests an operation and the requirement has a precondition, when the person compiles the specification, the specification service shall return a graph that holds a graph transition for the requirement that holds the precondition.

### [g10] A graph names each outcome of a node that no transition leaves
- [r10] While a requirement in a specification requests an operation that has an operation outcome that no requirement handles, when the person compiles the specification, the specification service shall return a graph and name the operation outcome.

### [g11] A graph names each node that no transition and no actor's request reaches
- [r11] While a service triggers a requirement in a specification and the requirement governs an operation that no requirement requests, when the person compiles the specification, the specification service shall return a graph and name the operation.

### [g12] A graph compiled in the Mermaid format conforms to a Mermaid flowchart
- [r12] When the person compiles a specification with the Mermaid format, the specification service shall return a graph that conforms to the Mermaid flowchart.

### [g13] A graph compiled for one capability holds the nodes of that capability's requirements
- [r13] While a requirement of a capability governs an operation, when the person compiles a specification with the capability, the specification service shall return a graph that holds a graph node for the operation that holds every operation outcome of the operation.

### [g14] A graph names each outcome of the node of an operation a requirement's trigger requests that no transition leaves
- [r14] While a requirement in a specification governs an operation that has an operation outcome that no requirement handles, when the person compiles the specification, the specification service shall return a graph and name the operation outcome.

### [g15] A specification compiled with the gherkin target generates the feature of each of its capabilities, as features generate does
- [r15] When the person compiles a specification with the gherkin target, the specification service shall generate the feature of every capability in the specification.

### [g18] A compile target the compiler does not have is refused, naming it and the compile targets the compiler has
- [r18] If the person compiles a specification with a compile target that the compiler does not have, then the specification service shall refuse the request and name the compile target and every compile target of the compiler.

### [g19] A specification compiled with the graph target in the Mermaid format returns a graph that conforms to a Mermaid flowchart
- [r19] When the person compiles a specification with the graph target and the Mermaid format, the specification service shall return a graph that conforms to the Mermaid flowchart.

### [g22] A graph compiled for a graph declaration's operation enters at that operation's node, whose outcomes are the graph's exits
- [r22] While an operation has a graph declaration, when the person compiles a specification with the graph target and the operation, the specification service shall return a graph whose entry node holds every operation outcome of the operation.

### [g23] An operation a member requirement requests is one node of the graph, also when a graph declaration is behind it
- [r23] While a requirement in a specification requests an operation that has a graph declaration, when the person compiles the specification with the graph target and an operation whose graph declaration holds the requirement, the specification service shall return a graph that holds a graph transition for the requirement that reaches a graph node for an operation that the requirement requests.

### [g24] A graph compiled for an operation with no graph declaration is refused, naming the operation and the declared graphs
- [r24] If the person compiles a specification with the graph target and an operation that has no graph declaration, then the specification service shall refuse the request and name the operation and every graph declaration in the specification.

### [g25] A graph compiled for a graph declaration's operation holds a transition for each requirement the declaration holds
- [r25] While a graph declaration of an operation holds a requirement in a specification, when the person compiles the specification with the graph target and the operation, the specification service shall return a graph that holds a graph transition for the requirement.

### [g26] A graph compiled for a graph declaration's operation holds no transition for a requirement the declaration does not hold
- [r26] While an operation has a graph declaration and a requirement in a specification that the graph declaration does not hold exists, when the person compiles the specification with the graph target and the operation, the specification service shall return a graph that does not hold the requirement.

