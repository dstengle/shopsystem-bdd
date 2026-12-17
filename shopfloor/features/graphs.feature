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

  @g61 @r61
  Scenario: A run the graph runner completes keeps each node run of the graph
    Given a graph g1
    And the specification service runs the graph g1
    And a node run n1
    And the graph g1 has the node run n1
    And a node run n2
    And the graph g1 has the node run n2
    And a node run n3
    And the graph g1 does not have the node run n3
    When the graph runner completes the request to run the graph g1
    Then the specification service keeps the node run n1
    And the specification service keeps the node run n2
    And the specification service does not keep the node run n3

  @g62 @r62
  Scenario: A run the graph runner refuses keeps each node run of the graph
    Given a graph g1
    And the specification service runs the graph g1
    And a node run n1
    And the graph g1 has the node run n1
    And a node run n2
    And the graph g1 has the node run n2
    And a node run n3
    And the graph g1 does not have the node run n3
    When the graph runner refuses the request to run the graph g1
    Then the specification service keeps the node run n1
    And the specification service keeps the node run n2
    And the specification service does not keep the node run n3

  @g65 @r65
  Scenario: A graph compiled from a fan-out with two whose clauses keeps both as the fan-out's restrictions
    Given a graph declaration g1
    And an operation o1
    And the operation o1 has the graph declaration g1
    And a requirement r1
    And a specification s1
    And the specification s1 holds the requirement r1
    And the graph declaration g1 holds the requirement r1
    And the requirement r1 uses `fan-out-request`
    And the requirement r1 uses `rc-whose-and`
    And a graph g2
    And a graph transition g3
    And a fan-out f1
    And a restriction r2
    And a restriction r3
    When the person compiles the specification s1 with the graph target and the operation o1
    Then the graph transition g3 is for the requirement r1
    And the fan-out f1 holds the restriction r2
    And the fan-out f1 holds the restriction r3
    And the graph transition g3 holds the fan-out f1
    And the specification service returns the graph g2
    And the graph g2 holds the graph transition g3

  @g66 @r66
  Scenario: A graph compiled for a graph declaration's operation names each member requirement that no routing decision of the declaration takes
    Given a graph declaration g1
    And an operation o1
    And the operation o1 has the graph declaration g1
    And a requirement r1
    And a specification s1
    And the specification s1 holds the requirement r1
    And the graph declaration g1 holds the requirement r1
    And no routing decision of the graph declaration g1 takes the requirement r1
    When the person compiles the specification s1 with the graph target and the operation o1
    Then the specification service returns the graph g2
    And the specification service names the requirement r1

  @g67 @r67
  Scenario: A graph compiled for a graph declaration's operation names each routing decision of the declaration that takes no member requirement
    Given a graph declaration g1
    And an operation o1
    And the operation o1 has the graph declaration g1
    And a requirement r2
    And the graph declaration g1 does not hold the requirement r2
    And a routing decision r1
    And the routing decision r1 takes the requirement r2
    And the graph declaration g1 has the routing decision r1
    And a specification s1
    When the person compiles the specification s1 with the graph target and the operation o1
    Then the specification service returns the graph g2
    And the specification service names the routing decision r1
    And the specification service names the requirement r2

  @g68 @r68
  Scenario: The langgraph target refuses a graph declaration's operation with a member requirement that no routing decision takes, naming the requirement
    Given a graph declaration g1
    And an operation o1
    And the operation o1 has the graph declaration g1
    And a requirement r1
    And a specification s1
    And the specification s1 holds the requirement r1
    And the graph declaration g1 holds the requirement r1
    And no routing decision of the graph declaration g1 takes the requirement r1
    When the person compiles the specification s1 with the langgraph target and the operation o1
    Then the specification service refuses this request
    And the specification service names the requirement r1

  @g69 @r69
  Scenario: The langgraph target refuses a graph declaration's operation with a routing decision that takes no member requirement, naming the routing decision
    Given a graph declaration g1
    And an operation o1
    And the operation o1 has the graph declaration g1
    And a requirement r2
    And the graph declaration g1 does not hold the requirement r2
    And a routing decision r1
    And the routing decision r1 takes the requirement r2
    And the graph declaration g1 has the routing decision r1
    And a specification s1
    When the person compiles the specification s1 with the langgraph target and the operation o1
    Then the specification service refuses this request
    And the specification service names the routing decision r1
    And the specification service names the requirement r2

  @g70 @r70
  Scenario: A graph is started with the things its entry operation takes
    Given a graph g1
    And a shared referent s1
    When the person starts the graph g1 with the shared referent s1
    Then the specification service runs the graph g1 with the shared referent s1

  @g71 @r71
  Scenario: A graph compiled for a graph declaration's operation names each outcome of an operation its member requirements request that no member requirement handles
    Given a requirement r1
    And a specification s1
    And the specification s1 holds the requirement r1
    And an operation outcome o2
    And an operation o1
    And the operation o1 has the operation outcome o2
    And the requirement r1 requests the operation o1
    And a graph declaration g1
    And an operation o3
    And the operation o3 has the graph declaration g1
    And the graph declaration g1 holds the requirement r1
    And no requirement in the graph declaration g1 handles the operation outcome o2
    When the person compiles the specification s1 with the graph target and the operation o3
    Then the specification service returns the graph g2
    And the specification service names the operation outcome o2

  @g72 @r72
  Scenario: A graph compiled for a graph declaration's operation names each refusal reason of an operation its member requirements request that no member requirement replies to
    Given a requirement r1
    And a specification s1
    And the specification s1 holds the requirement r1
    And a replied reason r2
    And an operation outcome o2
    And the operation outcome o2 has the replied reason r2
    And an operation o1
    And the operation o1 has the operation outcome o2
    And the requirement r1 requests the operation o1
    And a graph declaration g1
    And an operation o3
    And the operation o3 has the graph declaration g1
    And the graph declaration g1 holds the requirement r1
    And no requirement in the graph declaration g1 has the replied reason r2
    When the person compiles the specification s1 with the graph target and the operation o3
    Then the specification service returns the graph g2
    And the specification service names the operation outcome o2
    And the specification service names the replied reason r2

  @g73 @r73
  Scenario: The langgraph target returns the wiring and names each outcome of an operation its member requirements request that no member requirement handles
    Given a requirement r1
    And a specification s1
    And the specification s1 holds the requirement r1
    And an operation outcome o2
    And an operation o1
    And the operation o1 has the operation outcome o2
    And the requirement r1 requests the operation o1
    And a graph declaration g1
    And an operation o3
    And the operation o3 has the graph declaration g1
    And the graph declaration g1 holds the requirement r1
    And no requirement in the graph declaration g1 handles the operation outcome o2
    When the person compiles the specification s1 with the langgraph target and the operation o3
    Then the specification service returns the graph g2
    And the specification service names the operation outcome o2

  @g74 @r74
  Scenario: The langgraph target returns the wiring and names each refusal reason of an operation its member requirements request that no member requirement replies to
    Given a requirement r1
    And a specification s1
    And the specification s1 holds the requirement r1
    And a replied reason r2
    And an operation outcome o2
    And the operation outcome o2 has the replied reason r2
    And an operation o1
    And the operation o1 has the operation outcome o2
    And the requirement r1 requests the operation o1
    And a graph declaration g1
    And an operation o3
    And the operation o3 has the graph declaration g1
    And the graph declaration g1 holds the requirement r1
    And no requirement in the graph declaration g1 has the replied reason r2
    When the person compiles the specification s1 with the langgraph target and the operation o3
    Then the specification service returns the graph g2
    And the specification service names the operation outcome o2
    And the specification service names the replied reason r2

  @g75 @r75
  Scenario: A graph compiled for a graph declaration's operation holds an exit node for each outcome of the operation and never names that outcome as a gap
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
    And the specification service does not name the operation outcome o2

  @g76 @r76
  Scenario: A graph compiled for a graph declaration's operation has an entry node with each outcome of the operation and names each gap as one name of the gap form
    Given a graph declaration g1
    And an operation o1
    And the operation o1 has the graph declaration g1
    And a specification s1
    And a gap g2
    And the gap g2 does not conform to the gap form
    And an operation outcome o2
    And the operation o1 has the operation outcome o2
    And an operation outcome o3
    And the operation o1 has the operation outcome o3
    And an operation outcome o4
    And the operation o1 does not have the operation outcome o4
    When the person compiles the specification s1 with the graph target and the operation o1
    Then the specification service does not name the gap g2
    And the entry node e1 holds the operation outcome o2
    And the entry node e1 holds the operation outcome o3
    And the entry node e1 does not hold the operation outcome o4
    And the specification service returns the graph g3
    And the graph g3 has the entry node e1

  @g77 @r77
  Scenario: A member requirement that reaches an outcome its graph's operation does not have reaches an exit node for that outcome, which is named
    Given a graph declaration g1
    And an operation o1
    And the operation o1 has the graph declaration g1
    And a requirement r1
    And a specification s1
    And the specification s1 holds the requirement r1
    And the graph declaration g1 holds the requirement r1
    And an operation outcome o2
    And the operation o1 does not have the operation outcome o2
    And the requirement r1 reaches the operation outcome o2
    And a graph transition g2
    And a graph g3
    When the person compiles the specification s1 with the graph target and the operation o1
    Then the graph transition g2 is for the requirement r1
    And the exit node e1 is for the operation outcome o2
    And the graph transition g2 reaches the exit node e1
    And the specification service returns the graph g3
    And the graph g3 holds the graph transition g2
    And the specification service names the operation outcome o2

  @g78 @r78
  Scenario: A graph compiled in the Mermaid format whose member requirement reaches an outcome its operation does not have conforms to a Mermaid flowchart
    Given a graph declaration g1
    And an operation o1
    And the operation o1 has the graph declaration g1
    And a requirement r1
    And a specification s1
    And the specification s1 holds the requirement r1
    And the graph declaration g1 holds the requirement r1
    And an operation outcome o2
    And the operation o1 does not have the operation outcome o2
    And the requirement r1 reaches the operation outcome o2
    When the person compiles the specification s1 with the graph target and the operation o1 and the Mermaid format
    Then the specification service returns the graph g2
    And the graph g2 conforms to the Mermaid flowchart
    And the specification service names the operation outcome o2

  @g81 @r81
  Scenario: A shipped graph renewed is the graph of the specification's graph declaration
    Given a graph declaration g1
    And an operation o1
    And the graph declaration g1 is for the operation o1
    And this specification holds the graph declaration g1
    And a shipped graph s1
    And the shipped graph s1 is for the operation o1
    When the person renews the shipped graph s1
    Then the specification service keeps the shipped graph s2
    And the shipped graph s2 does not differ from the graph declaration g1

  @g82 @r82
  Scenario: A shipped graph that has fallen behind the specification's graph declaration fails its audit
    Given a graph declaration g1
    And an operation o1
    And the graph declaration g1 is for the operation o1
    And this specification holds the graph declaration g1
    And a shipped graph s1
    And the shipped graph s1 is for the operation o1
    And the shipped graph s1 differs from the graph declaration g1
    When the person renews the shipped graph s1 with the audit
    Then the specification service fails this check
    And the specification service names the shipped graph s1
    And the specification service does not change a file

  @g83 @r83
  Scenario: One graph node is started alone for a request of its operation
    Given a graph node g1
    And a request r1
    When the person starts the graph node g1 for the request r1
    Then the specification service runs the graph node g1 for the request r1

  @g84 @r84
  Scenario: A graph node the graph runner runs returns its node run
    Given a graph node g1
    And a request r2
    And the specification service runs the graph node g1 for the request r2
    And a node run n1
    And the graph node g1 has the node run n1
    When the graph runner completes the request to run the graph node g1 for the request r2
    Then the specification service returns the node run n1

  @g85 @r85
  Scenario: A graph compiled with the langgraph target holds each agent tool the node binding of a graph node grants, on the graph node
    Given a node binding n1
    And an operation o1
    And the node binding n1 is for the operation o1
    And an adapter contract a1
    And the adapter contract a1 holds the node binding n1
    And an agent tool a2
    And the node binding n1 grants the agent tool a2
    And a requirement r1
    And a specification s1
    And the specification s1 holds the requirement r1
    And the requirement r1 requests the operation o1
    And a graph declaration g1
    And an operation o2
    And the operation o2 has the graph declaration g1
    And the graph declaration g1 holds the requirement r1
    And a graph node g2
    And a graph g3
    When the person compiles the specification s1 with the langgraph target and the operation o2
    Then the requirement r1 requests the operation o3
    And the graph node g2 is for the operation o3
    And the graph node g2 has the agent tool a2
    And the specification service returns the graph g3
    And the graph g3 holds the graph node g2

  @g86 @r86
  Scenario: A graph compiled with the langgraph target holds the reviewer a node binding has, on the graph node
    Given a node binding n1
    And an operation o1
    And the node binding n1 is for the operation o1
    And an adapter contract a1
    And the adapter contract a1 holds the node binding n1
    And a reviewer r1
    And the node binding n1 has the reviewer r1
    And a requirement r2
    And a specification s1
    And the specification s1 holds the requirement r2
    And the requirement r2 requests the operation o1
    And a graph declaration g1
    And an operation o2
    And the operation o2 has the graph declaration g1
    And the graph declaration g1 holds the requirement r2
    And a graph node g2
    And a graph g3
    When the person compiles the specification s1 with the langgraph target and the operation o2
    Then the requirement r2 requests the operation o3
    And the graph node g2 is for the operation o3
    And the graph node g2 has the reviewer r1
    And the specification service returns the graph g3
    And the graph g3 holds the graph node g2

  @g87 @r87
  Scenario: A graph compiled with the langgraph target gives a graph node the agent model of a node setting that overrides its node binding
    Given a node binding n1
    And an operation o1
    And the node binding n1 is for the operation o1
    And an adapter contract a1
    And the adapter contract a1 holds the node binding n1
    And a node setting n2
    And a settings file s1
    And the settings file s1 holds the node setting n2
    And the node setting n2 overrides the node binding n1
    And an agent model a2
    And the node setting n2 has the agent model a2
    And a requirement r1
    And a specification s2
    And the specification s2 holds the requirement r1
    And the requirement r1 requests the operation o1
    And a graph declaration g1
    And an operation o2
    And the operation o2 has the graph declaration g1
    And the graph declaration g1 holds the requirement r1
    And a graph node g2
    And a graph g3
    When the person compiles the specification s2 with the langgraph target and the operation o2
    Then the requirement r1 requests the operation o3
    And the graph node g2 is for the operation o3
    And the graph node g2 has the agent model a2
    And the specification service returns the graph g3
    And the graph g3 holds the graph node g2

  @g88 @r88
  Scenario: A graph compiled with the langgraph target gives a graph node the agent model of its agent role, where no node setting gives it its own
    Given a node binding n1
    And an operation o1
    And the node binding n1 is for the operation o1
    And an adapter contract a1
    And the adapter contract a1 holds the node binding n1
    And an agent role a2
    And the node binding n1 has the agent role a2
    And a settings file s1
    And the settings file s1 holds the agent role a2
    And an agent model a3
    And the agent role a2 has the agent model a3
    And no node setting overrides the node binding n1
    And a requirement r1
    And a specification s2
    And the specification s2 holds the requirement r1
    And the requirement r1 requests the operation o1
    And a graph declaration g1
    And an operation o2
    And the operation o2 has the graph declaration g1
    And the graph declaration g1 holds the requirement r1
    And a graph node g2
    And a graph g3
    When the person compiles the specification s2 with the langgraph target and the operation o2
    Then the requirement r1 requests the operation o3
    And the graph node g2 is for the operation o3
    And the graph node g2 has the agent model a3
    And the specification service returns the graph g3
    And the graph g3 holds the graph node g2

  @g89 @r89
  Scenario: A graph compiled with the langgraph target gives a graph node opus, where no settings file holds its agent role and no node setting gives it its own agent model
    Given a node binding n1
    And an operation o1
    And the node binding n1 is for the operation o1
    And an adapter contract a1
    And the adapter contract a1 holds the node binding n1
    And an agent role a2
    And the node binding n1 has the agent role a2
    And no settings file holds the agent role a2
    And no node setting overrides the node binding n1
    And a requirement r1
    And a specification s1
    And the specification s1 holds the requirement r1
    And the requirement r1 requests the operation o1
    And a graph declaration g1
    And an operation o2
    And the operation o2 has the graph declaration g1
    And the graph declaration g1 holds the requirement r1
    And a graph node g2
    And a graph g3
    When the person compiles the specification s1 with the langgraph target and the operation o2
    Then the requirement r1 requests the operation o3
    And the graph node g2 is for the operation o3
    And the variant of the agent model a3 is `opus`
    And the graph node g2 has the agent model a3
    And the specification service returns the graph g3
    And the graph g3 holds the graph node g2

  @g90 @r90
  Scenario: A graph compiled with the langgraph target gives a graph node the agent effort of a node setting that overrides its node binding
    Given a node binding n1
    And an operation o1
    And the node binding n1 is for the operation o1
    And an adapter contract a1
    And the adapter contract a1 holds the node binding n1
    And a node setting n2
    And a settings file s1
    And the settings file s1 holds the node setting n2
    And the node setting n2 overrides the node binding n1
    And an agent effort a2
    And the node setting n2 has the agent effort a2
    And a requirement r1
    And a specification s2
    And the specification s2 holds the requirement r1
    And the requirement r1 requests the operation o1
    And a graph declaration g1
    And an operation o2
    And the operation o2 has the graph declaration g1
    And the graph declaration g1 holds the requirement r1
    And a graph node g2
    And a graph g3
    When the person compiles the specification s2 with the langgraph target and the operation o2
    Then the requirement r1 requests the operation o3
    And the graph node g2 is for the operation o3
    And the graph node g2 has the agent effort a2
    And the specification service returns the graph g3
    And the graph g3 holds the graph node g2

  @g91 @r91
  Scenario: A graph compiled with the langgraph target gives a graph node the agent effort of its agent role, where no node setting gives it its own
    Given a node binding n1
    And an operation o1
    And the node binding n1 is for the operation o1
    And an adapter contract a1
    And the adapter contract a1 holds the node binding n1
    And an agent role a2
    And the node binding n1 has the agent role a2
    And a settings file s1
    And the settings file s1 holds the agent role a2
    And an agent effort a3
    And the agent role a2 has the agent effort a3
    And no node setting overrides the node binding n1
    And a requirement r1
    And a specification s2
    And the specification s2 holds the requirement r1
    And the requirement r1 requests the operation o1
    And a graph declaration g1
    And an operation o2
    And the operation o2 has the graph declaration g1
    And the graph declaration g1 holds the requirement r1
    And a graph node g2
    And a graph g3
    When the person compiles the specification s2 with the langgraph target and the operation o2
    Then the requirement r1 requests the operation o3
    And the graph node g2 is for the operation o3
    And the graph node g2 has the agent effort a3
    And the specification service returns the graph g3
    And the graph g3 holds the graph node g2

  @g92 @r92
  Scenario: A graph compiled with the langgraph target gives a graph node the plugin agent of a node setting that overrides its node binding
    Given a node binding n1
    And an operation o1
    And the node binding n1 is for the operation o1
    And an adapter contract a1
    And the adapter contract a1 holds the node binding n1
    And a node setting n2
    And a settings file s1
    And the settings file s1 holds the node setting n2
    And the node setting n2 overrides the node binding n1
    And a plugin agent p1
    And the node setting n2 has the plugin agent p1
    And a requirement r1
    And a specification s2
    And the specification s2 holds the requirement r1
    And the requirement r1 requests the operation o1
    And a graph declaration g1
    And an operation o2
    And the operation o2 has the graph declaration g1
    And the graph declaration g1 holds the requirement r1
    And a graph node g2
    And a graph g3
    When the person compiles the specification s2 with the langgraph target and the operation o2
    Then the requirement r1 requests the operation o3
    And the graph node g2 is for the operation o3
    And the graph node g2 has the plugin agent p1
    And the specification service returns the graph g3
    And the graph g3 holds the graph node g2

  @g93 @r93
  Scenario: A graph compiled with the langgraph target gives a graph node the plugin agent of its agent role, where no node setting gives it its own
    Given a node binding n1
    And an operation o1
    And the node binding n1 is for the operation o1
    And an adapter contract a1
    And the adapter contract a1 holds the node binding n1
    And an agent role a2
    And the node binding n1 has the agent role a2
    And a settings file s1
    And the settings file s1 holds the agent role a2
    And a plugin agent p1
    And the agent role a2 has the plugin agent p1
    And no node setting overrides the node binding n1
    And a requirement r1
    And a specification s2
    And the specification s2 holds the requirement r1
    And the requirement r1 requests the operation o1
    And a graph declaration g1
    And an operation o2
    And the operation o2 has the graph declaration g1
    And the graph declaration g1 holds the requirement r1
    And a graph node g2
    And a graph g3
    When the person compiles the specification s2 with the langgraph target and the operation o2
    Then the requirement r1 requests the operation o3
    And the graph node g2 is for the operation o3
    And the graph node g2 has the plugin agent p1
    And the specification service returns the graph g3
    And the graph g3 holds the graph node g2

  @g94 @r94
  Scenario: A graph compiled with the langgraph target gives a graph node the plugin agent of its node binding, where no settings file holds its agent role and no node setting gives it its own
    Given a node binding n1
    And an operation o1
    And the node binding n1 is for the operation o1
    And an adapter contract a1
    And the adapter contract a1 holds the node binding n1
    And an agent role a2
    And the node binding n1 has the agent role a2
    And a plugin agent p1
    And the node binding n1 has the plugin agent p1
    And no settings file holds the agent role a2
    And no node setting overrides the node binding n1
    And a requirement r1
    And a specification s1
    And the specification s1 holds the requirement r1
    And the requirement r1 requests the operation o1
    And a graph declaration g1
    And an operation o2
    And the operation o2 has the graph declaration g1
    And the graph declaration g1 holds the requirement r1
    And a graph node g2
    And a graph g3
    When the person compiles the specification s1 with the langgraph target and the operation o2
    Then the requirement r1 requests the operation o3
    And the graph node g2 is for the operation o3
    And the graph node g2 has the plugin agent p1
    And the specification service returns the graph g3
    And the graph g3 holds the graph node g2
