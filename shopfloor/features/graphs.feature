# generated from spec/capabilities/graphs.md by features generate; do not edit
Feature: Graphs
  Narrator: the person

  @g1 @r1
  Scenario: A graph holds a node for each operation a requirement's trigger requests, with the operation's outcomes
    Given a requirement r1
    And a specification s1
    And the specification s1 holds the requirement r1
    And an operation o1
    And the requirement r1 governs the operation o1
    And a graph node g1
    And a graph g2
    And an operation outcome o2
    And the operation o1 has the operation outcome o2
    And an operation outcome o3
    And the operation o1 has the operation outcome o3
    And an operation outcome o4
    And the operation o1 does not have the operation outcome o4
    When the person compiles the specification s1
    Then the graph node g1 is for the operation o1
    And the graph node g1 holds the operation outcome o2
    And the graph node g1 holds the operation outcome o3
    And the graph node g1 does not hold the operation outcome o4
    And the specification service returns the graph g2
    And the graph g2 holds the graph node g1

  @g2 @r2
  Scenario: A graph holds a node for each operation a requirement's response requests, with the operation's outcomes
    Given a requirement r1
    And a specification s1
    And the specification s1 holds the requirement r1
    And an operation o1
    And the requirement r1 requests the operation o1
    And a graph node g1
    And a graph g2
    And an operation outcome o2
    And the operation o1 has the operation outcome o2
    And an operation outcome o3
    And the operation o1 has the operation outcome o3
    And an operation outcome o4
    And the operation o1 does not have the operation outcome o4
    When the person compiles the specification s1
    Then the graph node g1 is for the operation o1
    And the graph node g1 holds the operation outcome o2
    And the graph node g1 holds the operation outcome o3
    And the graph node g1 does not hold the operation outcome o4
    And the specification service returns the graph g2
    And the graph g2 holds the graph node g1

  @g3 @r3
  Scenario: A graph holds a node for each operation a requirement's trigger replies to, with the operation's outcomes
    Given a requirement r1
    And a specification s1
    And the specification s1 holds the requirement r1
    And a replied operation r2
    And the requirement r1 has the replied operation r2
    And a graph node g1
    And a graph g2
    And an operation outcome o1
    And the replied operation r2 has the operation outcome o1
    And an operation outcome o2
    And the replied operation r2 has the operation outcome o2
    And an operation outcome o3
    And the replied operation r2 does not have the operation outcome o3
    When the person compiles the specification s1
    Then the graph node g1 is for the replied operation r2
    And the graph node g1 holds the operation outcome o1
    And the graph node g1 holds the operation outcome o2
    And the graph node g1 does not hold the operation outcome o3
    And the specification service returns the graph g2
    And the graph g2 holds the graph node g1

  @g4 @r4
  Scenario: A requirement whose trigger is a request of one operation and whose response requests another is a transition that leaves the first operation's node
    Given a requirement r1
    And a specification s1
    And the specification s1 holds the requirement r1
    And an operation o1
    And the requirement r1 requests the operation o1
    And an operation o2
    And the requirement r1 governs the operation o2
    And a graph transition g1
    And a graph g2
    When the person compiles the specification s1
    Then the graph transition g1 is for the requirement r1
    And the graph node g3 is for the operation o2
    And the graph transition g1 leaves the graph node g3
    And the specification service returns the graph g2
    And the graph g2 holds the graph transition g1

  @g5 @r5
  Scenario: A requirement whose trigger is a reply of one operation and whose response requests another is a transition that leaves the replied operation's node
    Given a requirement r1
    And a specification s1
    And the specification s1 holds the requirement r1
    And an operation o1
    And the requirement r1 requests the operation o1
    And a replied operation r2
    And the requirement r1 has the replied operation r2
    And a graph transition g1
    And a graph g2
    When the person compiles the specification s1
    Then the graph transition g1 is for the requirement r1
    And the graph node g3 is for the replied operation r2
    And the graph transition g1 leaves the graph node g3
    And the specification service returns the graph g2
    And the graph g2 holds the graph transition g1

  @g6 @r6
  Scenario: A transition reaches the node of the operation its requirement's response requests
    Given a requirement r1
    And a specification s1
    And the specification s1 holds the requirement r1
    And an operation o1
    And the requirement r1 requests the operation o1
    And a trigger t1
    And the requirement r1 has the trigger t1
    And a graph transition g1
    And a graph g2
    When the person compiles the specification s1
    Then the graph transition g1 is for the requirement r1
    And the graph node g3 is for the operation o1
    And the graph transition g1 reaches the graph node g3
    And the specification service returns the graph g2
    And the graph g2 holds the graph transition g1

  @g7 @r7
  Scenario: A transition names the outcome its requirement's trigger is on
    Given a requirement r1
    And a specification s1
    And the specification s1 holds the requirement r1
    And an operation o1
    And the requirement r1 requests the operation o1
    And an operation outcome o2
    And the requirement r1 handles the operation outcome o2
    And a graph transition g1
    And a graph g2
    When the person compiles the specification s1
    Then the graph transition g1 is for the requirement r1
    And the graph transition g1 holds the operation outcome o2
    And the specification service returns the graph g2
    And the graph g2 holds the graph transition g1

  @g8 @r8
  Scenario: A transition names the refusal reason its requirement's trigger is on
    Given a requirement r1
    And a specification s1
    And the specification s1 holds the requirement r1
    And an operation o1
    And the requirement r1 requests the operation o1
    And a replied reason r2
    And the requirement r1 has the replied reason r2
    And a graph transition g1
    And a graph g2
    When the person compiles the specification s1
    Then the graph transition g1 is for the requirement r1
    And the graph transition g1 holds the replied reason r2
    And the specification service returns the graph g2
    And the graph g2 holds the graph transition g1

  @g9 @r9
  Scenario: A transition names its requirement's guard
    Given a requirement r1
    And a specification s1
    And the specification s1 holds the requirement r1
    And an operation o1
    And the requirement r1 requests the operation o1
    And a precondition p1
    And the requirement r1 has the precondition p1
    And a graph transition g1
    And a graph g2
    When the person compiles the specification s1
    Then the graph transition g1 is for the requirement r1
    And the graph transition g1 holds the precondition p1
    And the specification service returns the graph g2
    And the graph g2 holds the graph transition g1

  @g10 @r10
  Scenario: A graph names each outcome of a node that no transition leaves
    Given a requirement r1
    And a specification s1
    And the specification s1 holds the requirement r1
    And an operation outcome o2
    And no requirement handles the operation outcome o2
    And an operation o1
    And the operation o1 has the operation outcome o2
    And the requirement r1 requests the operation o1
    When the person compiles the specification s1
    Then the specification service returns the graph g1
    And the specification service names the operation outcome o2

  @g11 @r11
  Scenario: A graph names each node that no transition and no actor's request reaches
    Given a requirement r1
    And a specification s2
    And the specification s2 holds the requirement r1
    And a service s1
    And the service s1 triggers the requirement r1
    And an operation o1
    And no requirement requests the operation o1
    And the requirement r1 governs the operation o1
    When the person compiles the specification s2
    Then the specification service returns the graph g1
    And the specification service names the operation o1

  @g12 @r12
  Scenario: A graph compiled in the Mermaid format conforms to a Mermaid flowchart
    Given a specification s1
    When the person compiles the specification s1 with the Mermaid format
    Then the specification service returns the graph g1
    And the graph g1 conforms to the Mermaid flowchart

  @g13 @r13
  Scenario: A graph compiled for one capability holds the nodes of that capability's requirements
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And an operation o1
    And the requirement r1 governs the operation o1
    And a specification s1
    And a graph node g1
    And a graph g2
    And an operation outcome o2
    And the operation o1 has the operation outcome o2
    And an operation outcome o3
    And the operation o1 has the operation outcome o3
    And an operation outcome o4
    And the operation o1 does not have the operation outcome o4
    When the person compiles the specification s1 with the capability c1
    Then the graph node g1 is for the operation o1
    And the graph node g1 holds the operation outcome o2
    And the graph node g1 holds the operation outcome o3
    And the graph node g1 does not hold the operation outcome o4
    And the specification service returns the graph g2
    And the graph g2 holds the graph node g1

  @g14 @r14
  Scenario: A graph names each outcome of the node of an operation a requirement's trigger requests that no transition leaves
    Given a requirement r1
    And a specification s1
    And the specification s1 holds the requirement r1
    And an operation outcome o2
    And no requirement handles the operation outcome o2
    And an operation o1
    And the operation o1 has the operation outcome o2
    And the requirement r1 governs the operation o1
    When the person compiles the specification s1
    Then the specification service returns the graph g1
    And the specification service names the operation outcome o2

  @g15 @r15
  Scenario: A specification compiled with the gherkin target generates the feature of each of its capabilities, as features generate does
    Given a specification s1
    And a capability c1
    And the specification s1 holds the capability c1
    And a capability c2
    And the specification s1 holds the capability c2
    When the person compiles the specification s1 with the gherkin target
    Then the specification service generates the feature f1
    And the capability c1 has the feature f1
    And the specification service generates the feature f2
    And the capability c2 has the feature f2

  @g18 @r18
  Scenario: A compile target the compiler does not have is refused, naming it and the compile targets the compiler has
    Given a compile target c1
    And this compiler does not have the compile target c1
    And a specification s1
    And a compile target c2
    And this compiler has the compile target c2
    And a compile target c3
    And this compiler has the compile target c3
    And a compile target c4
    And this compiler does not have the compile target c4
    When the person compiles the specification s1 with the compile target c1
    Then the specification service refuses this request
    And the specification service names the compile target c1
    And the specification service names the compile target c2
    And the specification service names the compile target c3
    And the specification service does not name the compile target c4

  @g19 @r19
  Scenario: A specification compiled with the graph target in the Mermaid format returns a graph that conforms to a Mermaid flowchart
    Given a specification s1
    When the person compiles the specification s1 with the graph target and the Mermaid format
    Then the specification service returns the graph g1
    And the graph g1 conforms to the Mermaid flowchart

  @g22 @r22
  Scenario: A graph compiled for a graph declaration's operation enters at that operation's node, whose outcomes are the graph's exits
    Given a graph declaration g1
    And an operation o1
    And the operation o1 has the graph declaration g1
    And a specification s1
    And an operation outcome o2
    And the operation o1 has the operation outcome o2
    And an operation outcome o3
    And the operation o1 has the operation outcome o3
    And an operation outcome o4
    And the operation o1 does not have the operation outcome o4
    When the person compiles the specification s1 with the graph target and the operation o1
    Then the entry node e1 holds the operation outcome o2
    And the entry node e1 holds the operation outcome o3
    And the entry node e1 does not hold the operation outcome o4
    And the specification service returns the graph g2
    And the graph g2 has the entry node e1

  @g23 @r23
  Scenario: An operation a member requirement requests is one node of the graph, also when a graph declaration is behind it
    Given a requirement r1
    And a specification s1
    And the specification s1 holds the requirement r1
    And a graph declaration g1
    And an operation o1
    And the operation o1 has the graph declaration g1
    And the requirement r1 requests the operation o1
    And a graph declaration g2
    And an operation o2
    And the operation o2 has the graph declaration g2
    And the graph declaration g2 holds the requirement r1
    And a graph transition g3
    And a graph g4
    When the person compiles the specification s1 with the graph target and the operation o2
    Then the graph transition g3 is for the requirement r1
    And the requirement r1 requests the operation o3
    And the graph node g5 is for the operation o3
    And the graph transition g3 reaches the graph node g5
    And the specification service returns the graph g4
    And the graph g4 holds the graph transition g3

  @g24 @r24
  Scenario: A graph compiled for an operation with no graph declaration is refused, naming the operation and the declared graphs
    Given an operation o1
    And the operation o1 has no graph declaration
    And a specification s1
    And a graph declaration g1
    And the specification s1 holds the graph declaration g1
    And a graph declaration g2
    And the specification s1 holds the graph declaration g2
    And a graph declaration g3
    And the specification s1 does not hold the graph declaration g3
    When the person compiles the specification s1 with the graph target and the operation o1
    Then the specification service refuses this request
    And the specification service names the operation o1
    And the specification service names the graph declaration g1
    And the specification service names the graph declaration g2
    And the specification service does not name the graph declaration g3

  @g25 @r25
  Scenario: A graph compiled for a graph declaration's operation holds a transition for each requirement the declaration holds
    Given a graph declaration g1
    And an operation o1
    And the operation o1 has the graph declaration g1
    And a requirement r1
    And a specification s1
    And the specification s1 holds the requirement r1
    And the graph declaration g1 holds the requirement r1
    And a graph transition g2
    And a graph g3
    When the person compiles the specification s1 with the graph target and the operation o1
    Then the graph transition g2 is for the requirement r1
    And the specification service returns the graph g3
    And the graph g3 holds the graph transition g2

  @g26 @r26
  Scenario: A graph compiled for a graph declaration's operation holds no transition for a requirement the declaration does not hold
    Given a graph declaration g1
    And an operation o1
    And the operation o1 has the graph declaration g1
    And a requirement r1
    And a specification s1
    And the specification s1 holds the requirement r1
    And the graph declaration g1 does not hold the requirement r1
    And the requirement r1 exists
    When the person compiles the specification s1 with the graph target and the operation o1
    Then the specification service returns the graph g2
    And the graph g2 does not hold the requirement r1

  @g27 @r27
  Scenario: A program compiled for a graph declaration's operation holds a node for each operation a member requirement requests
    Given a requirement r1
    And a specification s1
    And the specification s1 holds the requirement r1
    And an operation o1
    And the requirement r1 requests the operation o1
    And a graph declaration g1
    And an operation o2
    And the operation o2 has the graph declaration g1
    And the graph declaration g1 holds the requirement r1
    And a graph node g2
    And a program p1
    When the person compiles the specification s1 with the langgraph target and the operation o2
    Then the requirement r1 requests the operation o3
    And the graph node g2 is for the operation o3
    And the specification service returns the program p1
    And the program p1 holds the graph node g2

  @g28 @r28
  Scenario: A program compiled for a graph declaration's operation holds an edge for each member requirement
    Given a graph declaration g1
    And an operation o1
    And the operation o1 has the graph declaration g1
    And a requirement r1
    And a specification s1
    And the specification s1 holds the requirement r1
    And the graph declaration g1 holds the requirement r1
    And a graph transition g2
    And a program p1
    When the person compiles the specification s1 with the langgraph target and the operation o1
    Then the graph transition g2 is for the requirement r1
    And the specification service returns the program p1
    And the program p1 holds the graph transition g2

  @g29 @r29
  Scenario: A program's edge is taken on the outcome its requirement's trigger names
    Given a graph declaration g1
    And an operation o1
    And the operation o1 has the graph declaration g1
    And a requirement r1
    And a specification s1
    And the specification s1 holds the requirement r1
    And the graph declaration g1 holds the requirement r1
    And an operation outcome o2
    And the requirement r1 handles the operation outcome o2
    And a graph transition g2
    And a program p1
    When the person compiles the specification s1 with the langgraph target and the operation o1
    Then the graph transition g2 is for the requirement r1
    And the graph transition g2 holds the operation outcome o2
    And the specification service returns the program p1
    And the program p1 holds the graph transition g2

  @g30 @r30
  Scenario: A program's edge is taken on the refusal reason its requirement's trigger names
    Given a graph declaration g1
    And an operation o1
    And the operation o1 has the graph declaration g1
    And a requirement r1
    And a specification s1
    And the specification s1 holds the requirement r1
    And the graph declaration g1 holds the requirement r1
    And a replied reason r2
    And the requirement r1 has the replied reason r2
    And a graph transition g2
    And a program p1
    When the person compiles the specification s1 with the langgraph target and the operation o1
    Then the graph transition g2 is for the requirement r1
    And the graph transition g2 holds the replied reason r2
    And the specification service returns the program p1
    And the program p1 holds the graph transition g2

  @g31 @r31
  Scenario: A program's node for a service operation runs the script command its node binding names
    Given a requirement r1
    And a specification s1
    And the specification s1 holds the requirement r1
    And a node binding n1
    And a script command s2
    And the node binding n1 invokes the script command s2
    And an operation o1
    And the operation o1 has the node binding n1
    And the requirement r1 requests the operation o1
    And a graph declaration g1
    And an operation o2
    And the operation o2 has the graph declaration g1
    And the graph declaration g1 holds the requirement r1
    And a graph node g2
    And a program p1
    When the person compiles the specification s1 with the langgraph target and the operation o2
    Then the graph node g2 invokes the script command s2
    And the specification service returns the program p1
    And the program p1 holds the graph node g2

  @g32 @r32
  Scenario: A program's node for an agent operation runs the plugin agent its node binding names
    Given a requirement r1
    And a specification s1
    And the specification s1 holds the requirement r1
    And a node binding n1
    And a plugin agent p1
    And the node binding n1 invokes the plugin agent p1
    And an operation o1
    And the operation o1 has the node binding n1
    And the requirement r1 requests the operation o1
    And a graph declaration g1
    And an operation o2
    And the operation o2 has the graph declaration g1
    And the graph declaration g1 holds the requirement r1
    And a graph node g2
    And a program p2
    When the person compiles the specification s1 with the langgraph target and the operation o2
    Then the graph node g2 invokes the plugin agent p1
    And the specification service returns the program p2
    And the program p2 holds the graph node g2

  @g33 @r33
  Scenario: A program with a node that has no node binding is refused, naming the operation
    Given a requirement r1
    And a specification s1
    And the specification s1 holds the requirement r1
    And an operation o1
    And the operation o1 has no node binding
    And the requirement r1 requests the operation o1
    And a graph declaration g1
    And an operation o2
    And the operation o2 has the graph declaration g1
    And the graph declaration g1 holds the requirement r1
    And an operation o3
    And the requirement r1 requests the operation o3
    And an operation o4
    And the requirement r1 requests the operation o4
    And an operation o5
    And the requirement r1 does not request the operation o5
    When the person compiles the specification s1 with the langgraph target and the operation o2
    Then the specification service refuses this request
    And the specification service names the operation o3
    And the specification service names the operation o4
    And the specification service does not name the operation o5

  @g34 @r34
  Scenario: A program's edge evaluates its requirement's While condition from the condition's logical form
    Given a graph declaration g1
    And an operation o1
    And the operation o1 has the graph declaration g1
    And a requirement r1
    And a specification s1
    And the specification s1 holds the requirement r1
    And the graph declaration g1 holds the requirement r1
    And a precondition p1
    And the requirement r1 has the precondition p1
    And a graph transition g2
    And a program p2
    When the person compiles the specification s1 with the langgraph target and the operation o1
    Then the graph transition g2 is for the requirement r1
    And the precondition p1 has the logical form l1
    And the graph transition g2 evaluates the logical form l1
    And the specification service returns the program p2
    And the program p2 holds the graph transition g2

  @g35 @r35
  Scenario: A program whose condition reads a model attribute no read binding supplies is refused, naming the attribute
    Given a graph declaration g1
    And an operation o1
    And the operation o1 has the graph declaration g1
    And a precondition p1
    And a requirement r1
    And the requirement r1 has the precondition p1
    And a model attribute m1
    And no read binding supplies the model attribute m1
    And the precondition p1 refers to the model attribute m1
    And the graph declaration g1 holds the requirement r1
    And a specification s1
    When the person compiles the specification s1 with the langgraph target and the operation o1
    Then the specification service refuses this request
    And the specification service names the model attribute m1

  @g36 @r36
  Scenario: A member requirement that reaches an outcome of the graph's operation is a transition that reaches that outcome's exit node
    Given a graph declaration g1
    And an operation o1
    And the operation o1 has the graph declaration g1
    And a requirement r1
    And a specification s1
    And the specification s1 holds the requirement r1
    And the graph declaration g1 holds the requirement r1
    And an operation outcome o2
    And the operation o1 has the operation outcome o2
    And the requirement r1 reaches the operation outcome o2
    And a graph transition g2
    And a graph g3
    When the person compiles the specification s1 with the graph target and the operation o1
    Then the graph transition g2 is for the requirement r1
    And the exit node e1 is for the operation outcome o2
    And the graph transition g2 reaches the exit node e1
    And the specification service returns the graph g3
    And the graph g3 holds the graph transition g2

  @g37 @r37
  Scenario: An outcome of the graph's operation that no member requirement reaches is drawn as a missing exit
    Given a graph declaration g1
    And an operation o1
    And the operation o1 has the graph declaration g1
    And an operation outcome o2
    And no requirement in the graph declaration g1 reaches the operation outcome o2
    And the operation o1 has the operation outcome o2
    And a specification s1
    And a missing exit m1
    And a graph g2
    When the person compiles the specification s1 with the graph target and the operation o1
    Then the missing exit m1 is for the operation outcome o2
    And the specification service returns the graph g2
    And the graph g2 holds the missing exit m1

  @g38 @r38
  Scenario: A graph compiled for a graph declaration's operation holds an exit node for each outcome of that operation
    Given a graph declaration g1
    And an operation o1
    And the operation o1 has the graph declaration g1
    And an operation outcome o2
    And the operation o1 has the operation outcome o2
    And a specification s1
    And an exit node e1
    And a graph g2
    When the person compiles the specification s1 with the graph target and the operation o1
    Then the exit node e1 is for the operation outcome o2
    And the specification service returns the graph g2
    And the graph g2 holds the exit node e1

  @g39 @r39
  Scenario: A program's edge evaluates its requirement's While condition of the thing its trigger names, not of any thing a read binding returns
    Given a graph declaration g1
    And an operation o1
    And the operation o1 has the graph declaration g1
    And a requirement r1
    And a specification s1
    And the specification s1 holds the requirement r1
    And the graph declaration g1 holds the requirement r1
    And a shared referent s2
    And the requirement r1 has the shared referent s2
    And a graph transition g2
    And a program p1
    When the person compiles the specification s1 with the langgraph target and the operation o1
    Then the graph transition g2 is for the requirement r1
    And the graph transition g2 binds the shared referent s2
    And the specification service returns the program p1
    And the program p1 holds the graph transition g2

  @g40 @r40
  Scenario: A program compiled from a graph adapter contract with a line out of its form is refused, naming the line
    Given a contract line c1
    And the contract line c1 does not conform to the graph adapter contract form
    And this graph adapter contract holds the contract line c1
    And a specification s1
    When the person compiles the specification s1 with the langgraph target
    Then the specification service refuses this request
    And the specification service names the contract line c1

  @g43 @r43
  Scenario: A program compiled for an operation that does not take a shared referent of a member requirement is refused, naming the requirement and the referent
    Given a graph declaration g1
    And an operation o1
    And the operation o1 has the graph declaration g1
    And a requirement r1
    And a specification s1
    And the specification s1 holds the requirement r1
    And the graph declaration g1 holds the requirement r1
    And a shared referent s2
    And the operation o1 does not take the shared referent s2
    And the requirement r1 has the shared referent s2
    When the person compiles the specification s1 with the langgraph target and the operation o1
    Then the specification service refuses this request
    And the specification service names the requirement r1
    And the specification service names the shared referent s2

  @g44 @r44
  Scenario: A program run with a request that does not name a shared referent of a graph transition refuses it, naming the requirement and the referent, instead of binding it to nothing
    Given a graph transition g1
    And a requirement r1
    And the graph transition g1 is for the requirement r1
    And a program p1
    And the program p1 holds the graph transition g1
    And a shared referent s1
    And the graph transition g1 binds the shared referent s1
    When the person runs the program p1 without a shared referent
    Then the program runtime refuses this request
    And the program runtime names the requirement r1
    And the program runtime names the shared referent s1

  @g45 @r45
  Scenario: A program compiled from a graph adapter contract with a read binding that supplies no model attribute is refused, naming its line
    Given a read binding r1
    And the read binding r1 supplies no model attribute
    And a contract line c1
    And the contract line c1 holds the read binding r1
    And this graph adapter contract holds the contract line c1
    And a specification s1
    When the person compiles the specification s1 with the langgraph target
    Then the specification service refuses this request
    And the specification service names the contract line c1

  @g46 @r46
  Scenario: A specification compiled with the gherkin target and an operation is refused, naming the operation and the gherkin target
    Given a specification s1
    And an operation o1
    When the person compiles the specification s1 with the gherkin target and the operation o1
    Then the specification service refuses this request
    And the specification service names the operation o1
    And the specification service names the gherkin target

  @g47 @r47
  Scenario: A specification compiled with the gherkin target in the Mermaid format is refused, naming the Mermaid format and the gherkin target
    Given a specification s1
    When the person compiles the specification s1 with the gherkin target and the Mermaid format
    Then the specification service refuses this request
    And the specification service names the Mermaid format
    And the specification service names the gherkin target

  @g48 @r48
  Scenario: A program's node runs its plugin agent with the permission mode its node binding grants
    Given a requirement r1
    And a specification s1
    And the specification s1 holds the requirement r1
    And a node binding n1
    And a permission mode p1
    And the node binding n1 grants the permission mode p1
    And an operation o1
    And the operation o1 has the node binding n1
    And the requirement r1 requests the operation o1
    And a graph declaration g1
    And an operation o2
    And the operation o2 has the graph declaration g1
    And the graph declaration g1 holds the requirement r1
    And a graph node g2
    And a program p2
    When the person compiles the specification s1 with the langgraph target and the operation o2
    Then the graph node g2 grants the permission mode p1
    And the specification service returns the program p2
    And the program p2 holds the graph node g2

  @g49 @r49
  Scenario: A program's node runs its plugin agent with the allowed tools its node binding grants
    Given a requirement r1
    And a specification s1
    And the specification s1 holds the requirement r1
    And a node binding n1
    And an allowed tool a1
    And the node binding n1 grants the allowed tool a1
    And an operation o1
    And the operation o1 has the node binding n1
    And the requirement r1 requests the operation o1
    And a graph declaration g1
    And an operation o2
    And the operation o2 has the graph declaration g1
    And the graph declaration g1 holds the requirement r1
    And a graph node g2
    And a program p1
    When the person compiles the specification s1 with the langgraph target and the operation o2
    Then the graph node g2 grants the allowed tool a1
    And the specification service returns the program p1
    And the program p1 holds the graph node g2

  @g51 @r51
  Scenario: A program runs the node a forwarding edge reaches with the read object the node run it leaves took, not an argument fixed per operation
    Given a graph transition g1
    And a forwarded referent f1
    And the graph transition g1 forwards the forwarded referent f1
    And a program p1
    And the program p1 holds the graph transition g1
    And a node run n1
    And a read object r1
    And the node run n1 takes the read object r1
    And a graph node g2
    And the graph node g2 has the node run n1
    And the graph transition g1 leaves the graph node g2
    And a graph node g3
    And the graph transition g1 reaches the graph node g3
    When the person runs the program p1
    Then the program runtime keeps the node run n2
    And the graph node g3 has the node run n2
    And the node run n2 takes the read object r1

  @g52 @r52
  Scenario: A program's edge whose requirement requests an operation of every thing holds the fan-out
    Given a graph declaration g1
    And an operation o1
    And the operation o1 has the graph declaration g1
    And a requirement r1
    And a specification s1
    And the specification s1 holds the requirement r1
    And the graph declaration g1 holds the requirement r1
    And a logical form l1
    And the requirement r1 has the logical form l1
    And a fan-out f1
    And the logical form l1 holds the fan-out f1
    And a graph transition g2
    And a program p1
    When the person compiles the specification s1 with the langgraph target and the operation o1
    Then the graph transition g2 is for the requirement r1
    And the graph transition g2 holds the fan-out f1
    And the specification service returns the program p1
    And the program p1 holds the graph transition g2

  @g53 @r53
  Scenario: A program's edge forwards the thing its trigger's request names to the node it reaches
    Given a graph declaration g1
    And an operation o1
    And the operation o1 has the graph declaration g1
    And a requirement r1
    And a specification s1
    And the specification s1 holds the requirement r1
    And the graph declaration g1 holds the requirement r1
    And a forwarded referent f1
    And the requirement r1 has the forwarded referent f1
    And a graph transition g2
    And a program p1
    When the person compiles the specification s1 with the langgraph target and the operation o1
    Then the graph transition g2 is for the requirement r1
    And the graph transition g2 forwards the forwarded referent f1
    And the specification service returns the program p1
    And the program p1 holds the graph transition g2

  @g54 @r54
  Scenario: A program runs the node an edge with a fan-out reaches once for each read object of the fan-out
    Given a fan-out f1
    And a graph transition g1
    And the graph transition g1 holds the fan-out f1
    And a program p1
    And the program p1 holds the graph transition g1
    And a graph node g2
    And the graph transition g1 reaches the graph node g2
    And a read object r1
    And the fan-out f1 holds the read object r1
    When the person runs the program p1
    Then the program runtime keeps the node run n1
    And the graph node g2 has the node run n1
    And the node run n1 takes the read object r1

  @g55 @r55
  Scenario: A program's agent prompt holds the node reply of the node its transition leaves
    Given a requirement r1
    And a specification s1
    And the specification s1 holds the requirement r1
    And a node binding n1
    And a plugin agent p1
    And the node binding n1 invokes the plugin agent p1
    And an operation o1
    And the operation o1 has the node binding n1
    And the requirement r1 requests the operation o1
    And a trigger t1
    And the requirement r1 has the trigger t1
    And a graph declaration g1
    And an operation o2
    And the operation o2 has the graph declaration g1
    And the graph declaration g1 holds the requirement r1
    And a node reply n2
    And an agent prompt a1
    And a graph node g2
    And a program p2
    When the person compiles the specification s1 with the langgraph target and the operation o2
    Then the requirement r1 requests the operation o3
    And the graph node g2 is for the operation o3
    And the graph node g2 has the agent prompt a1
    And the graph transition g3 is for the requirement r1
    And the graph transition g3 has the node reply n2
    And the agent prompt a1 holds the node reply n2
    And the specification service returns the program p2
    And the program p2 holds the graph node g2

  @g56 @r56
  Scenario: A program's node for an agent operation has an agent prompt of that operation that holds each referent the operation takes, not one prompt over the run's inputs
    Given a requirement r1
    And a specification s1
    And the specification s1 holds the requirement r1
    And an operation o1
    And a referent r2
    And the operation o1 takes the referent r2
    And the requirement r1 requests the operation o1
    And a node binding n1
    And a plugin agent p1
    And the node binding n1 invokes the plugin agent p1
    And the operation o1 has the node binding n1
    And a graph declaration g1
    And an operation o2
    And the operation o2 has the graph declaration g1
    And the graph declaration g1 holds the requirement r1
    And a graph node g2
    And a program p2
    When the person compiles the specification s1 with the langgraph target and the operation o2
    Then the requirement r1 requests the operation o3
    And the agent prompt a1 is for the operation o3
    And the agent prompt a1 holds the referent r2
    And the graph node g2 has the agent prompt a1
    And the specification service returns the program p2
    And the program p2 holds the graph node g2

  @g57 @r57
  Scenario: A program run whose node ends with an outcome no transition leaving the node takes is refused, naming the node, the outcome and the node runs that already ran with the outcome and cost of each
    Given a graph node g1
    And an operation outcome o1
    And the graph node g1 ends with the operation outcome o1
    And a program p1
    And the program p1 holds the graph node g1
    And no graph transition leaves the graph node g1
    And a node run n1
    And the program p1 has the node run n1
    And a node run n2
    And the program p1 has the node run n2
    And a node run n3
    And the program p1 does not have the node run n3
    And a node run n4
    And the program p1 has the node run n4
    And a node run n5
    And the program p1 has the node run n5
    And a node run n6
    And the program p1 has the node run n6
    And a node run n7
    And the program p1 has the node run n7
    When the person runs the program p1
    Then the program runtime refuses this request
    And the program runtime names the graph node g1
    And the program runtime names the operation outcome o1
    And the program runtime names the node run n1
    And the program runtime names the node run n2
    And the program runtime does not name the node run n3
    And the program runtime names the operation outcome o2
    And the node run n4 has the operation outcome o2
    And the program runtime names the operation outcome o3
    And the node run n5 has the operation outcome o3
    And the program runtime names the cost c1
    And the node run n6 has the cost c1
    And the program runtime names the cost c2
    And the node run n7 has the cost c2

  @g60 @r60
  Scenario: A program run without a trigger referent of a fan-out is refused, naming the node the fan-out reaches, the referent and the node runs that already ran with the outcome and cost of each
    Given a fan-out f1
    And a graph transition g1
    And the graph transition g1 holds the fan-out f1
    And a program p1
    And the program p1 holds the graph transition g1
    And a graph node g2
    And the graph transition g1 reaches the graph node g2
    And a trigger referent t1
    And the fan-out f1 holds the trigger referent t1
    And a node run n1
    And the program p1 has the node run n1
    And a node run n2
    And the program p1 has the node run n2
    And a node run n3
    And the program p1 does not have the node run n3
    And a node run n4
    And the program p1 has the node run n4
    And a node run n5
    And the program p1 has the node run n5
    And a node run n6
    And the program p1 has the node run n6
    And a node run n7
    And the program p1 has the node run n7
    When the person runs the program p1 without a trigger referent
    Then the program runtime refuses this request
    And the program runtime names the graph node g2
    And the program runtime names the trigger referent t1
    And the program runtime names the node run n1
    And the program runtime names the node run n2
    And the program runtime does not name the node run n3
    And the program runtime names the operation outcome o1
    And the node run n4 has the operation outcome o1
    And the program runtime names the operation outcome o2
    And the node run n5 has the operation outcome o2
    And the program runtime names the cost c1
    And the node run n6 has the cost c1
    And the program runtime names the cost c2
    And the node run n7 has the cost c2

  @g61 @r61
  Scenario: A program run whose fan-out holds no read object is refused, naming the node the fan-out reaches, the fan-out and the node runs that already ran with the outcome and cost of each
    Given a fan-out f1
    And a graph transition g1
    And the graph transition g1 holds the fan-out f1
    And a program p1
    And the program p1 holds the graph transition g1
    And a graph node g2
    And the graph transition g1 reaches the graph node g2
    And the fan-out f1 holds no read object
    And a node run n1
    And the program p1 has the node run n1
    And a node run n2
    And the program p1 has the node run n2
    And a node run n3
    And the program p1 does not have the node run n3
    And a node run n4
    And the program p1 has the node run n4
    And a node run n5
    And the program p1 has the node run n5
    And a node run n6
    And the program p1 has the node run n6
    And a node run n7
    And the program p1 has the node run n7
    When the person runs the program p1
    Then the program runtime refuses this request
    And the program runtime names the graph node g2
    And the program runtime names the fan-out f1
    And the program runtime names the node run n1
    And the program runtime names the node run n2
    And the program runtime does not name the node run n3
    And the program runtime names the operation outcome o1
    And the node run n4 has the operation outcome o1
    And the program runtime names the operation outcome o2
    And the node run n5 has the operation outcome o2
    And the program runtime names the cost c1
    And the node run n6 has the cost c1
    And the program runtime names the cost c2
    And the node run n7 has the cost c2

  @g62 @r62
  Scenario: A read whose object lacks a model attribute its read binding supplies is refused, naming the read binding, the object and the attribute, instead of binding a referent to nothing
    Given a read binding r1
    And a model attribute m1
    And the read binding r1 supplies the model attribute m1
    And a reply path r2
    And the read binding r1 has the reply path r2
    And a read object r3
    And the read object r3 does not have the model attribute m1
    And the reply path r2 holds the read object r3
    And a shared referent s1
    When the program runtime reads the read binding r1 with the shared referent s1
    Then the program runtime refuses this request
    And the program runtime names the read binding r1
    And the program runtime names the read object r3
    And the program runtime names the model attribute m1

  @g63 @r63
  Scenario: A program run with a shared referent reads each of its read bindings with that referent, so each read's command is given the id of the thing the run's request names
    Given a program p1
    And a shared referent s1
    And a read binding r1
    And the program p1 holds the read binding r1
    And a read binding r2
    And the program p1 holds the read binding r2
    And a read binding r3
    And the program p1 does not hold the read binding r3
    When the person runs the program p1 with the shared referent s1
    Then the program runtime reads the read binding r1 with the shared referent s1
    And the program runtime reads the read binding r2 with the shared referent s1
    And the program runtime does not read the read binding r3 with the shared referent s1

  @g64 @r64
  Scenario: A read returns the objects at its read binding's reply path in the command's reply, each in its model form, not the whole reply as one object
    Given the read binding `r1` holds:
      """
      {"command": "work batch status --json", "reply path": "batch.tasks", "reply": {"batch": {"id": "batch-303", "status": "open", "tasks": [{"id": "batch-303-t1", "item": "i1290"}, {"id": "batch-303-t2", "item": "i1291"}]}}}
      """
    And the shared referent `s1` holds "batch-303"
    And a read binding r1
    And a shared referent s1
    And a read object r2
    And a reply path r3
    And the read binding r1 has the reply path r3
    And the reply path r3 holds the read object r2
    And a read object r4
    And a reply path r5
    And the read binding r1 has the reply path r5
    And the reply path r5 holds the read object r4
    And a read object r6
    And a reply path r7
    And the read binding r1 has the reply path r7
    And the reply path r7 does not hold the read object r6
    When the program runtime reads the read binding r1 with the shared referent s1
    Then the program runtime returns the read object r2
    And the program runtime returns the read object r4
    And the program runtime does not return the read object r6
