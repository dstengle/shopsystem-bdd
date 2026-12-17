---
id: capability/missingmass.io/shopsystem/shopsystem-bdd/graphs
kind: capability
title: Graphs
narrator: the person
group: service
module: specification
specifies: service language
language: codified-2
retired: [g50, r50, g29, r29, g30, r30, g34, r34, g39, r39, g44, r44, g51, r51, g54, r54, g57, r57, g58, r58, g59, r59, g43, r43, g27, r27, g28, r28, g31, r31, g32, r32, g33, r33, g35, r35, g40, r40, g45, r45, g48, r48, g49, r49, g52, r52, g53, r53, g55, r55, g56, r56, g63, r63, g60, r60, g64, r64, g38, r38, g22, r22, g79, r79, g80, r80]
unbuilt: [r85, r86, r87, r88, r89, r90, r91, r92, r93, r94]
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

### [g23] An operation a member requirement requests is one node of the graph, also when a graph declaration is behind it
- [r23] While a requirement in a specification requests an operation that has a graph declaration, when the person compiles the specification with the graph target and an operation whose graph declaration holds the requirement, the specification service shall return a graph that holds a graph transition for the requirement that reaches a graph node for an operation that the requirement requests.

### [g24] A graph compiled for an operation with no graph declaration is refused, naming the operation and the declared graphs
- [r24] If the person compiles a specification with the graph target and an operation that has no graph declaration, then the specification service shall refuse the request and name the operation and every graph declaration in the specification.

### [g25] A graph compiled for a graph declaration's operation holds a transition for each requirement the declaration holds
- [r25] While a graph declaration of an operation holds a requirement in a specification, when the person compiles the specification with the graph target and the operation, the specification service shall return a graph that holds a graph transition for the requirement.

### [g26] A graph compiled for a graph declaration's operation holds no transition for a requirement the declaration does not hold
- [r26] While an operation has a graph declaration and a requirement in a specification that the graph declaration does not hold exists, when the person compiles the specification with the graph target and the operation, the specification service shall return a graph that does not hold the requirement.

### [g36] A member requirement that reaches an outcome of the graph's operation is a transition that reaches that outcome's exit node
- [r36] While a graph declaration of an operation holds a requirement in a specification and the requirement reaches an operation outcome of the operation, when the person compiles the specification with the graph target and the operation, the specification service shall return a graph that holds a graph transition for the requirement that reaches an exit node for the operation outcome.

### [g37] An outcome of the graph's operation that no member requirement reaches is drawn as a missing exit
- [r37] While an operation has a graph declaration and the operation has an operation outcome that no requirement in the graph declaration reaches, when the person compiles a specification with the graph target and the operation, the specification service shall return a graph that holds a missing exit for the operation outcome.

### [g46] A specification compiled with the gherkin target and an operation is refused, naming the operation and the gherkin target
- [r46] If the person compiles a specification with the gherkin target and an operation, then the specification service shall refuse the request and name the operation and the gherkin target.

### [g47] A specification compiled with the gherkin target in the Mermaid format is refused, naming the Mermaid format and the gherkin target
- [r47] If the person compiles a specification with the gherkin target and the Mermaid format, then the specification service shall refuse the request and name the Mermaid format and the gherkin target.

### [g61] A run the graph runner completes keeps each node run of the graph
- [r61] When the graph runner completes the request to run a graph, the specification service shall keep every node run of the graph.

### [g62] A run the graph runner refuses keeps each node run of the graph
- [r62] If the graph runner refuses the request to run a graph, then the specification service shall keep every node run of the graph.

### [g65] A graph compiled from a fan-out with two whose clauses keeps both as the fan-out's restrictions
- [r65] While a graph declaration of an operation holds a requirement in a specification and the requirement uses `fan-out-request` and `rc-whose-and`, when the person compiles the specification with the graph target and the operation, the specification service shall return a graph that holds a graph transition for the requirement that holds a fan-out that holds two restrictions.

### [g66] A graph compiled for a graph declaration's operation names each member requirement that no routing decision of the declaration takes
- [r66] While a graph declaration of an operation holds a requirement in a specification and no routing decision of the graph declaration takes the requirement, when the person compiles the specification with the graph target and the operation, the specification service shall return a graph and name the requirement.

### [g67] A graph compiled for a graph declaration's operation names each routing decision of the declaration that takes no member requirement
- [r67] While a graph declaration of an operation has a routing decision that takes a requirement that the graph declaration does not hold, when the person compiles a specification with the graph target and the operation, the specification service shall return a graph and name the routing decision and the requirement.

### [g68] The langgraph target refuses a graph declaration's operation with a member requirement that no routing decision takes, naming the requirement
- [r68] While a graph declaration of an operation holds a requirement in a specification and no routing decision of the graph declaration takes the requirement, if the person compiles the specification with the langgraph target and the operation, then the specification service shall refuse the request and name the requirement.

### [g69] The langgraph target refuses a graph declaration's operation with a routing decision that takes no member requirement, naming the routing decision
- [r69] While a graph declaration of an operation has a routing decision that takes a requirement that the graph declaration does not hold, if the person compiles a specification with the langgraph target and the operation, then the specification service shall refuse the request and name the routing decision and the requirement.

### [g70] A graph is started with the things its entry operation takes
- [r70] When the person starts a graph with a shared referent, the specification service shall run the graph with the shared referent.

### [g71] A graph compiled for a graph declaration's operation names each outcome of an operation its member requirements request that no member requirement handles
- [r71] While a requirement in a specification requests an operation that has an operation outcome and a graph declaration of another operation holds the requirement and no requirement in the graph declaration handles the operation outcome, when the person compiles the specification with the graph target and the operation, the specification service shall return a graph and name the operation outcome.

### [g72] A graph compiled for a graph declaration's operation names each refusal reason of an operation its member requirements request that no member requirement replies to
- [r72] While a requirement in a specification requests an operation that has an operation outcome that has a replied reason and a graph declaration of another operation holds the requirement and no requirement in the graph declaration has the replied reason, when the person compiles the specification with the graph target and the operation, the specification service shall return a graph and name the operation outcome and the replied reason.

### [g73] The langgraph target returns the wiring and names each outcome of an operation its member requirements request that no member requirement handles
- [r73] While a requirement in a specification requests an operation that has an operation outcome and a graph declaration of another operation holds the requirement and no requirement in the graph declaration handles the operation outcome, when the person compiles the specification with the langgraph target and the operation, the specification service shall return a graph and name the operation outcome.

### [g74] The langgraph target returns the wiring and names each refusal reason of an operation its member requirements request that no member requirement replies to
- [r74] While a requirement in a specification requests an operation that has an operation outcome that has a replied reason and a graph declaration of another operation holds the requirement and no requirement in the graph declaration has the replied reason, when the person compiles the specification with the langgraph target and the operation, the specification service shall return a graph and name the operation outcome and the replied reason.

### [g75] A graph compiled for a graph declaration's operation holds an exit node for each outcome of the operation and never names that outcome as a gap
- [r75] While an operation has a graph declaration and the operation has an operation outcome, when the person compiles a specification with the graph target and the operation, the specification service shall return a graph that holds an exit node for the operation outcome and not name the operation outcome.

### [g76] A graph compiled for a graph declaration's operation has an entry node with each outcome of the operation and names each gap as one name of the gap form
- [r76] While an operation has a graph declaration, when the person compiles a specification with the graph target and the operation, the specification service shall not name a gap that does not conform to the gap form and return a graph whose entry node holds every operation outcome of the operation.

### [g77] A member requirement that reaches an outcome its graph's operation does not have reaches an exit node for that outcome, which is named
- [r77] While a graph declaration of an operation holds a requirement in a specification and the requirement reaches an operation outcome that the operation does not have, when the person compiles the specification with the graph target and the operation, the specification service shall return a graph that holds a graph transition for the requirement that reaches an exit node for the operation outcome and name the operation outcome.

### [g78] A graph compiled in the Mermaid format whose member requirement reaches an outcome its operation does not have conforms to a Mermaid flowchart
- [r78] While a graph declaration of an operation holds a requirement in a specification and the requirement reaches an operation outcome that the operation does not have, when the person compiles the specification with the graph target and the operation and the Mermaid format, the specification service shall return a graph that conforms to the Mermaid flowchart and name the operation outcome.

### [g81] A shipped graph renewed is the graph of the specification's graph declaration
- [r81] While this specification holds a graph declaration for an operation, when the person renews a shipped graph for the operation, the specification service shall keep a shipped graph that does not differ from the graph declaration.

### [g82] A shipped graph that has fallen behind the specification's graph declaration fails its audit
- [r82] While this specification holds a graph declaration for an operation and a shipped graph for the operation differs from the graph declaration, if the person renews the shipped graph with the audit, then the specification service shall fail the check, name the shipped graph and change no file.

### [g83] One graph node is started alone for a request of its operation
- [r83] When the person starts a graph node for a request, the specification service shall run the graph node for the request.

### [g84] A graph node the graph runner runs returns its node run
- [r84] When the graph runner completes the request to run a graph node for a request, the specification service shall return the node run.

### [g85] A graph compiled with the langgraph target holds each agent tool the node binding of a graph node grants, on the graph node
- [r85] While an adapter contract holds a node binding for an operation and the node binding grants an agent tool and a requirement in a specification requests the operation and a graph declaration of another operation holds the requirement, when the person compiles the specification with the langgraph target and the operation, the specification service shall return a graph that holds a graph node for an operation that the requirement requests that has the agent tool.

### [g86] A graph compiled with the langgraph target holds the reviewer a node binding has, on the graph node
- [r86] While an adapter contract holds a node binding for an operation and the node binding has a reviewer and a requirement in a specification requests the operation and a graph declaration of another operation holds the requirement, when the person compiles the specification with the langgraph target and the operation, the specification service shall return a graph that holds a graph node for an operation that the requirement requests that has the reviewer.

### [g87] A graph compiled with the langgraph target gives a graph node the agent model of a node setting that overrides its node binding
- [r87] While an adapter contract holds a node binding for an operation and a settings file holds a node setting and the node setting overrides the node binding and the node setting has an agent model and a requirement in a specification requests the operation and a graph declaration of another operation holds the requirement, when the person compiles the specification with the langgraph target and the operation, the specification service shall return a graph that holds a graph node for an operation that the requirement requests that has the agent model.

### [g88] A graph compiled with the langgraph target gives a graph node the agent model of its agent role, where no node setting gives it its own
- [r88] While an adapter contract holds a node binding for an operation and the node binding has an agent role and a settings file holds the agent role and the agent role has an agent model and no node setting that has an agent model overrides the node binding and a requirement in a specification requests the operation and a graph declaration of another operation holds the requirement, when the person compiles the specification with the langgraph target and the operation, the specification service shall return a graph that holds a graph node for an operation that the requirement requests that has the agent model.

### [g89] A graph compiled with the langgraph target gives a graph node opus, where no settings file holds its agent role and no node setting gives it its own agent model
- [r89] While an adapter contract holds a node binding for an operation and the node binding has an agent role and no settings file holds the agent role and no node setting that has an agent model overrides the node binding and a requirement in a specification requests the operation and a graph declaration of another operation holds the requirement, when the person compiles the specification with the langgraph target and the operation, the specification service shall return a graph that holds a graph node for an operation that the requirement requests that has an agent model whose variant is `opus`.

### [g90] A graph compiled with the langgraph target gives a graph node the agent effort of a node setting that overrides its node binding
- [r90] While an adapter contract holds a node binding for an operation and a settings file holds a node setting and the node setting overrides the node binding and the node setting has an agent effort and a requirement in a specification requests the operation and a graph declaration of another operation holds the requirement, when the person compiles the specification with the langgraph target and the operation, the specification service shall return a graph that holds a graph node for an operation that the requirement requests that has the agent effort.

### [g91] A graph compiled with the langgraph target gives a graph node the agent effort of its agent role, where no node setting gives it its own
- [r91] While an adapter contract holds a node binding for an operation and the node binding has an agent role and a settings file holds the agent role and the agent role has an agent effort and no node setting that has an agent effort overrides the node binding and a requirement in a specification requests the operation and a graph declaration of another operation holds the requirement, when the person compiles the specification with the langgraph target and the operation, the specification service shall return a graph that holds a graph node for an operation that the requirement requests that has the agent effort.

### [g92] A graph compiled with the langgraph target gives a graph node the plugin agent of a node setting that overrides its node binding
- [r92] While an adapter contract holds a node binding for an operation and a settings file holds a node setting and the node setting overrides the node binding and the node setting has a plugin agent and a requirement in a specification requests the operation and a graph declaration of another operation holds the requirement, when the person compiles the specification with the langgraph target and the operation, the specification service shall return a graph that holds a graph node for an operation that the requirement requests that has the plugin agent.

### [g93] A graph compiled with the langgraph target gives a graph node the plugin agent of its agent role, where no node setting gives it its own
- [r93] While an adapter contract holds a node binding for an operation and the node binding has an agent role and a settings file holds the agent role and the agent role has a plugin agent and no node setting that has a plugin agent overrides the node binding and a requirement in a specification requests the operation and a graph declaration of another operation holds the requirement, when the person compiles the specification with the langgraph target and the operation, the specification service shall return a graph that holds a graph node for an operation that the requirement requests that has the plugin agent.

### [g94] A graph compiled with the langgraph target gives a graph node the plugin agent of its node binding, where no settings file holds its agent role and no node setting gives it its own
- [r94] While an adapter contract holds a node binding for an operation and the node binding has an agent role and the node binding has a plugin agent and no settings file holds the agent role and no node setting that has a plugin agent overrides the node binding and a requirement in a specification requests the operation and a graph declaration of another operation holds the requirement, when the person compiles the specification with the langgraph target and the operation, the specification service shall return a graph that holds a graph node for an operation that the requirement requests that has the plugin agent.

