---
id: capability/missingmass.io/shopsystem/shopsystem-bdd/graphs
kind: capability
title: Graphs
narrator: the person
group: service
module: specification
specifies: service language
language: codified-2
retired: [g50, r50, g29, r29, g30, r30, g34, r34, g39, r39, g44, r44, g51, r51, g54, r54, g57, r57, g58, r58, g59, r59]
unbuilt: [r60, r61, r62]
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

### [g27] A program compiled for a graph declaration's operation holds a node for each operation a member requirement requests
- [r27] While a requirement in a specification requests an operation, when the person compiles the specification with the langgraph target and an operation whose graph declaration holds the requirement, the specification service shall return a program that holds a graph node for an operation that the requirement requests.

### [g28] A program compiled for a graph declaration's operation holds an edge for each member requirement
- [r28] While a graph declaration of an operation holds a requirement in a specification, when the person compiles the specification with the langgraph target and the operation, the specification service shall return a program that holds a graph transition for the requirement.

### [g31] A program's node for a service operation runs the script command its node binding names
- [r31] While a requirement in a specification requests an operation that has a node binding that invokes a script command, when the person compiles the specification with the langgraph target and an operation whose graph declaration holds the requirement, the specification service shall return a program that holds a graph node that invokes the script command.

### [g32] A program's node for an agent operation runs the plugin agent its node binding names
- [r32] While a requirement in a specification requests an operation that has a node binding that invokes a plugin agent, when the person compiles the specification with the langgraph target and an operation whose graph declaration holds the requirement, the specification service shall return a program that holds a graph node that invokes the plugin agent.

### [g33] A program with a node that has no node binding is refused, naming the operation
- [r33] While a requirement in a specification requests an operation that has no node binding, if the person compiles the specification with the langgraph target and an operation whose graph declaration holds the requirement, then the specification service shall refuse the request and name every operation that the requirement requests.

### [g35] A program whose condition reads a model attribute no read binding supplies is refused, naming the attribute
- [r35] If the person compiles a specification with the langgraph target and an operation whose graph declaration holds a requirement whose precondition refers to a model attribute that no read binding supplies, then the specification service shall refuse the request and name the model attribute.

### [g36] A member requirement that reaches an outcome of the graph's operation is a transition that reaches that outcome's exit node
- [r36] While a graph declaration of an operation holds a requirement in a specification and the requirement reaches an operation outcome of the operation, when the person compiles the specification with the graph target and the operation, the specification service shall return a graph that holds a graph transition for the requirement that reaches an exit node for the operation outcome.

### [g37] An outcome of the graph's operation that no member requirement reaches is drawn as a missing exit
- [r37] While an operation has a graph declaration and the operation has an operation outcome that no requirement in the graph declaration reaches, when the person compiles a specification with the graph target and the operation, the specification service shall return a graph that holds a missing exit for the operation outcome.

### [g38] A graph compiled for a graph declaration's operation holds an exit node for each outcome of that operation
- [r38] While an operation has a graph declaration and the operation has an operation outcome, when the person compiles a specification with the graph target and the operation, the specification service shall return a graph that holds an exit node for the operation outcome.

### [g40] A program compiled from a graph adapter contract with a line out of its form is refused, naming the line
- [r40] While the graph adapter contract holds a contract line that does not conform to the graph adapter contract form, if the person compiles a specification with the langgraph target, then the specification service shall refuse the request and name the contract line.

### [g43] A program compiled for an operation that does not take a shared referent of a member requirement is refused, naming the requirement and the referent
- [r43] While a graph declaration of an operation holds a requirement in a specification and the requirement has a shared referent that the operation does not take, if the person compiles the specification with the langgraph target and the operation, then the specification service shall refuse the request and name the requirement and the shared referent.

### [g45] A program compiled from a graph adapter contract with a read binding that supplies no model attribute is refused, naming its line
- [r45] While the graph adapter contract holds a contract line that holds a read binding that supplies no model attribute, if the person compiles a specification with the langgraph target, then the specification service shall refuse the request and name the contract line.

### [g46] A specification compiled with the gherkin target and an operation is refused, naming the operation and the gherkin target
- [r46] If the person compiles a specification with the gherkin target and an operation, then the specification service shall refuse the request and name the operation and the gherkin target.

### [g47] A specification compiled with the gherkin target in the Mermaid format is refused, naming the Mermaid format and the gherkin target
- [r47] If the person compiles a specification with the gherkin target and the Mermaid format, then the specification service shall refuse the request and name the Mermaid format and the gherkin target.

### [g48] A program's node runs its plugin agent with the permission mode its node binding grants
- [r48] While a requirement in a specification requests an operation that has a node binding that grants a permission mode, when the person compiles the specification with the langgraph target and an operation whose graph declaration holds the requirement, the specification service shall return a program that holds a graph node that grants the permission mode.

### [g49] A program's node runs its plugin agent with the allowed tools its node binding grants
- [r49] While a requirement in a specification requests an operation that has a node binding that grants an allowed tool, when the person compiles the specification with the langgraph target and an operation whose graph declaration holds the requirement, the specification service shall return a program that holds a graph node that grants the allowed tool.

### [g52] A program's edge whose requirement requests an operation of every thing holds the fan-out
- [r52] While a graph declaration of an operation holds a requirement in a specification and the logical form of the requirement holds a fan-out, when the person compiles the specification with the langgraph target and the operation, the specification service shall return a program that holds a graph transition for the requirement that holds the fan-out.

### [g53] A program's edge forwards the thing its trigger's request names to the node it reaches
- [r53] While a graph declaration of an operation holds a requirement in a specification and the requirement has a forwarded referent, when the person compiles the specification with the langgraph target and the operation, the specification service shall return a program that holds a graph transition for the requirement that forwards the forwarded referent.

### [g55] A program's agent prompt holds the node reply of the node its transition leaves
- [r55] While a requirement in a specification requests an operation that has a node binding that invokes a plugin agent and the requirement has a trigger, when the person compiles the specification with the langgraph target and an operation whose graph declaration holds the requirement, the specification service shall return a program that holds a graph node for an operation that the requirement requests whose agent prompt holds the node reply of a graph transition for the requirement.

### [g56] A program's node for an agent operation has an agent prompt of that operation that holds each referent the operation takes, not one prompt over the run's inputs
- [r56] While a requirement in a specification requests an operation that takes a referent and the operation has a node binding that invokes a plugin agent, when the person compiles the specification with the langgraph target and an operation whose graph declaration holds the requirement, the specification service shall return a program that holds a graph node that has an agent prompt for an operation that the requirement requests that holds the referent.

### [g60] A run of a graph is requested of the graph runner with the things the person's request names
- [r60] When the person starts a graph with a shared referent and a trigger referent, the specification service shall run the graph with the shared referent and the trigger referent.

### [g61] A run the graph runner completes keeps each node run of the graph
- [r61] When the graph runner completes the request to run a graph, the specification service shall keep every node run of the graph.

### [g62] A run the graph runner refuses keeps each node run of the graph
- [r62] If the graph runner refuses the request to run a graph, then the specification service shall keep every node run of the graph.

