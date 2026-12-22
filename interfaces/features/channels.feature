# generated from spec/capabilities/channels.md by features generate; do not edit
Feature: Channels
  Narrator: the person

  @r1
  Scenario: A page drawn with no fault passes its check
    Given a page p1
    And a channel c1
    And an address a1
    When the person checks the page p1 with the channel c1 and the address a1 and a kind
    Then the channels service completes this request

  @r2
  Scenario: An element its surface shows or offers that is not drawn in its place is a fault
    Given a place p1
    And a page p2
    And the page p2 has the place p1
    And a surface s2
    And the place p1 has the surface s2
    And a surface state s1
    And the surface s2 has the surface state s1
    And an element e1
    And the surface state s1 holds the element e1
    And a drawing d1
    And the drawing d1 does not hold the element e1
    And the place p1 has the drawing d1
    And the kind of the surface state s1 is `filled`
    When the person checks the page p2 with the kind `filled`
    Then the channels service fails this check
    And the channels service names the element e1
    And the channels service names the place p1

  @r3
  Scenario: An element the channel says no role and name for is a fault
    Given a browser b1
    And the browser b1 exists
    And a place p1
    And a page p2
    And the page p2 has the place p1
    And a surface s2
    And the place p1 has the surface s2
    And a surface state s1
    And the surface s2 has the surface state s1
    And an element e1
    And the surface state s1 holds the element e1
    And no role of the place p1 concerns the element e1
    And the kind of the surface state s1 is `filled`
    When the person checks the page p2 with the kind `filled`
    Then the channels service fails this check
    And the channels service names the element e1
    And the channels service names the place p1

  @r4
  Scenario: A place that is not drawn is a fault
    Given a page p1
    And the page p1 exists
    And a browser b1
    And the browser b1 exists
    And a place p2
    And the place p2 has no drawing
    And the page p1 has the place p2
    When the person checks the page p1
    Then the channels service fails this check
    And the channels service names the place p2

  @r5
  Scenario: A page that does not exist is not checked
    Given a page p1
    And the page p1 does not exist
    When the person checks the page p1
    Then the channels service refuses this request
    And the channels service names the page p1

  @r6
  Scenario: A page at an address that does not answer is not checked
    Given an address a1
    And the reachability of the address a1 is `not reachable`
    And a page p1
    When the person checks the page p1 with the address a1
    Then the channels service refuses this request
    And the channels service names the address a1

  @r7
  Scenario: A page is not checked where there is no browser
    Given no browser exists
    And a page p1
    When the person checks the page p1
    Then the channels service refuses this request
    And the channels service names the browser b1
    And the channels service names the browser package b2
    And the browser b1 has the browser package b2

  @r8
  Scenario: A page of a channel that does not exist is not checked
    Given a channel c1
    And the channel c1 does not exist
    And a page p1
    When the person checks the page p1 with the channel c1
    Then the channels service refuses this request
    And the channels service names the channel c1

  @r9
  Scenario: A place whose surface has no filled state is a fault when its page is checked as filled
    Given a place p2
    And a page p1
    And the page p1 has the place p2
    And a surface s1
    And the place p2 has the surface s1
    And no surface state of the surface s1 whose kind is `filled` exists
    When the person checks the page p1 with the kind `filled`
    Then the channels service fails this check
    And the channels service names the kind
    And the channels service names the place p2

  @r10
  Scenario: A place whose surface says its filled state does not apply is a fault when its page is checked as filled
    Given a place p1
    And a page p2
    And the page p2 has the place p1
    And a surface s1
    And the place p1 has the surface s1
    And a surface state s2
    And the surface s1 has the surface state s2
    And a surface state s3
    And the surface s1 has the surface state s3
    And the kind of the surface state s3 is `filled`
    And the applicability of the surface state s3 is `not applicable`
    When the person checks the page p2 with the kind `filled`
    Then the channels service fails this check
    And the channels service names the kind
    And the channels service names the place p1

  @r11
  Scenario: A place whose surface has no empty state is a fault when its page is checked as empty
    Given a place p2
    And a page p1
    And the page p1 has the place p2
    And a surface s1
    And the place p2 has the surface s1
    And no surface state of the surface s1 whose kind is `empty` exists
    When the person checks the page p1 with the kind `empty`
    Then the channels service fails this check
    And the channels service names the kind
    And the channels service names the place p2

  @r12
  Scenario: A place whose surface says its empty state does not apply is a fault when its page is checked as empty
    Given a place p1
    And a page p2
    And the page p2 has the place p1
    And a surface s1
    And the place p1 has the surface s1
    And a surface state s2
    And the surface s1 has the surface state s2
    And a surface state s3
    And the surface s1 has the surface state s3
    And the kind of the surface state s3 is `empty`
    And the applicability of the surface state s3 is `not applicable`
    When the person checks the page p2 with the kind `empty`
    Then the channels service fails this check
    And the channels service names the kind
    And the channels service names the place p1

  @r13
  Scenario: A place whose surface has no refused state is a fault when its page is checked as refused
    Given a place p2
    And a page p1
    And the page p1 has the place p2
    And a surface s1
    And the place p2 has the surface s1
    And no surface state of the surface s1 whose kind is `refused` exists
    When the person checks the page p1 with the kind `refused`
    Then the channels service fails this check
    And the channels service names the kind
    And the channels service names the place p2

  @r14
  Scenario: A place whose surface says its refused state does not apply is a fault when its page is checked as refused
    Given a place p1
    And a page p2
    And the page p2 has the place p1
    And a surface s1
    And the place p1 has the surface s1
    And a surface state s2
    And the surface s1 has the surface state s2
    And a surface state s3
    And the surface s1 has the surface state s3
    And the kind of the surface state s3 is `refused`
    And the applicability of the surface state s3 is `not applicable`
    When the person checks the page p2 with the kind `refused`
    Then the channels service fails this check
    And the channels service names the kind
    And the channels service names the place p1

  @r15
  Scenario: A channel whose standing rules all hold on every page passes their check
    Given a channel c1
    When the person checks the standing rules of the channel c1
    Then the channels service completes this request

  @r17
  Scenario: An uncertain finding is returned apart and is no fault
    Given a page p1
    And a channel c1
    And the channel c1 has the page p1
    And a finding f1
    And the certainty of the finding f1 is `uncertain`
    And the page p1 has the finding f1
    When the person checks the standing rules of the channel c1
    Then the channels service returns the finding f1

  @r19
  Scenario: A waiver that lets off nothing is reported as unused
    Given a registry r1
    And a channel c1
    And the channel c1 has the registry r1
    And a waiver w1
    And the waiver w1 waives no finding
    And the registry r1 holds the waiver w1
    When the person checks the standing rules of the channel c1
    Then the channels service names the waiver w1

  @r20
  Scenario: The standing rules of a channel that does not exist are not checked
    Given a channel c1
    And the channel c1 does not exist
    When the person checks the standing rules of the channel c1
    Then the channels service refuses this request
    And the channels service names the channel c1

  @r21
  Scenario: The standing rules of a channel with no registry are not checked
    Given a channel c1
    And the channel c1 has no registry
    When the person checks the standing rules of the channel c1
    Then the channels service refuses this request
    And the channels service names the registry r1

  @r22
  Scenario: The standing rules of a channel with a page that does not answer are not checked
    Given a page p1
    And a channel c1
    And the channel c1 has the page p1
    And an address a1
    And the reachability of the address a1 is `not reachable`
    And the page p1 has the address a1
    When the person checks the standing rules of the channel c1
    Then the channels service refuses this request
    And the channels service names the address a1

  @r23
  Scenario: The standing rules of a channel are not checked where there is no accessibility checker
    Given no accessibility checker exists
    And a channel c1
    When the person checks the standing rules of the channel c1
    Then the channels service refuses this request
    And the channels service names the accessibility checker a1

  @r24
  Scenario: A channel whose flows have no fault passes their check
    Given a channel c1
    When the person checks the flows of the channel c1
    Then the channels service completes this request

  @r25
  Scenario: A page of a flow that cannot be reached from its entry page is a fault
    Given a channel c1
    And the channel c1 exists
    And a flow f1
    And the channel c1 has the flow f1
    And a page p1
    And the flow f1 does not reach the page p1
    And the flow f1 has the page p1
    When the person checks the flows of the channel c1
    Then the channels service fails this check
    And the channels service names the flow f1
    And the channels service names the page p1

  @r26
  Scenario: A page of a flow other than a done page with no step out is a dead end and a fault
    Given a channel c1
    And the channel c1 exists
    And a flow f1
    And the channel c1 has the flow f1
    And a page p1
    And the flow f1 does not end at the page p1
    And the flow f1 has the page p1
    And no step of the flow f1 leaves the page p1
    When the person checks the flows of the channel c1
    Then the channels service fails this check
    And the channels service names the flow f1
    And the channels service names the page p1

  @r27
  Scenario: A done page that cannot be reached from the entry page is a task that cannot be finished and a fault
    Given a channel c1
    And the channel c1 exists
    And a flow f1
    And the channel c1 has the flow f1
    And a page p1
    And the flow f1 does not reach the page p1
    And the flow f1 ends at the page p1
    When the person checks the flows of the channel c1
    Then the channels service fails this check
    And the channels service names the task t1
    And the flow f1 has the task t1
    And the channels service names the page p1

  @r29
  Scenario: A step from a page the channel does not have is a fault
    Given a channel c1
    And the channel c1 exists
    And a flow f1
    And the channel c1 has the flow f1
    And a step s1
    And the flow f1 has the step s1
    And a page p1
    And the channel c1 does not have the page p1
    And the step s1 leaves the page p1
    When the person checks the flows of the channel c1
    Then the channels service fails this check
    And the channels service names the step s1
    And the channels service names the page p1

  @r30
  Scenario: A step to a page the channel does not have is a fault
    Given a channel c1
    And the channel c1 exists
    And a flow f1
    And the channel c1 has the flow f1
    And a step s1
    And the flow f1 has the step s1
    And a page p1
    And the channel c1 does not have the page p1
    And the step s1 enters the page p1
    When the person checks the flows of the channel c1
    Then the channels service fails this check
    And the channels service names the step s1
    And the channels service names the page p1

  @r31
  Scenario: The flows of a channel that does not exist are not checked
    Given a channel c1
    And the channel c1 does not exist
    When the person checks the flows of the channel c1
    Then the channels service refuses this request
    And the channels service names the channel c1

  @r32
  Scenario: The flows of a channel with no flow are not checked
    Given a channel c1
    And the channel c1 has no flow
    When the person checks the flows of the channel c1
    Then the channels service refuses this request
    And the channels service names the channel c1

  @r33
  Scenario: A page a flow reaches and from which no done page can be reached is a fault
    Given a channel c1
    And the channel c1 exists
    And a flow f1
    And the channel c1 has the flow f1
    And a page p1
    And the flow f1 does not finish from the page p1
    And the flow f1 reaches the page p1
    And a step s1
    And the flow f1 has the step s1
    And the step s1 leaves the page p1
    When the person checks the flows of the channel c1
    Then the channels service fails this check
    And the channels service names the flow f1
    And the channels service names the page p1

  @r34
  Scenario: An uncertain finding in a frame of a page names the frame
    Given a page p1
    And a channel c1
    And the channel c1 has the page p1
    And a finding f1
    And the certainty of the finding f1 is `uncertain`
    And the page p1 has the finding f1
    And a frame f2
    And the frame f2 holds the finding f1
    When the person checks the standing rules of the channel c1
    Then the channels service returns the finding f1
    And the channels service names the frame f2

  @r35
  Scenario: A frame the accessibility checker cannot run in is an uncertain finding
    Given a page p1
    And a channel c1
    And the channel c1 has the page p1
    And a frame f1
    And no accessibility checker runs in the frame f1
    And the page p1 has the frame f1
    When the person checks the standing rules of the channel c1
    Then the channels service returns the finding f2
    And the certainty of the finding f2 is `uncertain`
    And the channels service names the frame f1

  @r36
  Scenario: A standing rule that was not run is named
    Given a registry r1
    And a channel c1
    And the channel c1 has the registry r1
    And a standing rule s1
    And no accessibility checker runs the standing rule s1
    And the registry r1 holds the standing rule s1
    When the person checks the standing rules of the channel c1
    Then the channels service names the standing rule s1

  @r37
  Scenario: A standing rule that was run and found nothing is returned as one that holds
    Given a registry r1
    And a channel c1
    And the channel c1 has the registry r1
    And an accessibility checker a1
    And a standing rule s1
    And the accessibility checker a1 runs the standing rule s1
    And the registry r1 holds the standing rule s1
    And no finding has the standing rule s1
    When the person checks the standing rules of the channel c1
    Then the channels service returns the standing rule s1

  @r38
  Scenario: The standing rules of a channel with no page are not checked
    Given a channel c1
    And the channel c1 has no page
    When the person checks the standing rules of the channel c1
    Then the channels service refuses this request
    And the channels service names the channel c1

  @r43
  Scenario: A page of a flow whose surface does not exist is a fault
    Given a channel c1
    And the channel c1 exists
    And a flow f1
    And the channel c1 has the flow f1
    And a page p1
    And the flow f1 has the page p1
    And a surface s1
    And a place p2
    And the place p2 has the surface s1
    And the surface s1 does not exist
    And the page p1 has the place p2
    When the person checks the flows of the channel c1
    Then the channels service fails this check
    And the channels service names the surface s1
    And the channels service names the page p1

  @r44
  Scenario: A page of a flow whose surface cannot be read is a fault
    Given a channel c1
    And the channel c1 exists
    And a flow f1
    And the channel c1 has the flow f1
    And a page p1
    And the flow f1 has the page p1
    And a place p2
    And the page p1 has the place p2
    And a surface s1
    And the place p2 has the surface s1
    And the surface s1 exists
    And the surface s1 does not conform to the surface form
    When the person checks the flows of the channel c1
    Then the channels service fails this check
    And the channels service names the surface s1
    And the channels service names the page p1

  @r45
  Scenario: A step whose operation the page it leaves offers in no surface state that applies is a fault
    Given a channel c1
    And the channel c1 exists
    And a flow f1
    And the channel c1 has the flow f1
    And a step s1
    And the flow f1 has the step s1
    And a page p1
    And the step s1 leaves the page p1
    And the page p1 has no place
    And an operation o1
    And the step s1 has the operation o1
    When the person checks the flows of the channel c1
    Then the channels service fails this check
    And the channels service names the step s1
    And the channels service names the operation o1

  @r46
  Scenario: A page at an address that answers and does not finish loading is not checked
    Given an address a1
    And the reachability of the address a1 is `reachable`
    And the loading of the address a1 is `not loaded`
    And a page p1
    When the person checks the page p1 with the address a1
    Then the channels service refuses this request
    And the channels service names the address a1
    And the channels service names the reachability of the address a1
    And the channels service names the loading of the address a1

  @r47
  Scenario: A frame inside another frame that the accessibility checker cannot run in is named by its path
    Given a page p1
    And a channel c1
    And the channel c1 has the page p1
    And a frame f1
    And the page p1 has the frame f1
    And a frame f2
    And the frame f1 holds the frame f2
    And the page p1 has the frame f2
    And no accessibility checker runs in the frame f2
    When the person checks the standing rules of the channel c1
    Then the channels service returns the finding f3
    And the certainty of the finding f3 is `uncertain`
    And the channels service names the path p2
    And the frame f2 has the path p2

  @r48
  Scenario: A definite finding of a standing rule on a page that no waiver lets off is a fault, where every page is loaded
    Given an accessibility checker a1
    And the accessibility checker a1 exists
    And a channel c1
    And the channel c1 exists
    And a registry r1
    And the channel c1 has the registry r1
    And no page of the channel c1 has an address whose reachability is `not reachable`
    And no page of the channel c1 has an address whose loading is `not loaded`
    And a page p1
    And the channel c1 has the page p1
    And a finding f1
    And the certainty of the finding f1 is `definite`
    And the page p1 has the finding f1
    And no waiver waives the finding f1
    When the person checks the standing rules of the channel c1
    Then the channels service fails this check
    And the channels service names the standing rule s1
    And the finding f1 has the standing rule s1
    And the channels service names the page p1
    And the channels service names the finding f1

  @r49
  Scenario: A waiver with no reason is a fault of the registry of a channel that has a page, where every page is loaded
    Given an accessibility checker a1
    And the accessibility checker a1 exists
    And a channel c1
    And the channel c1 exists
    And a page p1
    And the channel c1 has the page p1
    And no page of the channel c1 has an address whose reachability is `not reachable`
    And no page of the channel c1 has an address whose loading is `not loaded`
    And a registry r1
    And the channel c1 has the registry r1
    And a waiver w1
    And the waiver w1 has no reason
    And the registry r1 holds the waiver w1
    When the person checks the standing rules of the channel c1
    Then the channels service fails this check
    And the channels service names the waiver w1

  @r50
  Scenario: A definite finding in a frame of a page is a fault that names the frame, where every page is loaded
    Given an accessibility checker a1
    And the accessibility checker a1 exists
    And a channel c1
    And the channel c1 exists
    And a registry r1
    And the channel c1 has the registry r1
    And no page of the channel c1 has an address whose reachability is `not reachable`
    And no page of the channel c1 has an address whose loading is `not loaded`
    And a page p1
    And the channel c1 has the page p1
    And a finding f1
    And the certainty of the finding f1 is `definite`
    And the page p1 has the finding f1
    And a frame f2
    And the frame f2 holds the finding f1
    And no waiver waives the finding f1
    When the person checks the standing rules of the channel c1
    Then the channels service fails this check
    And the channels service names the finding f1
    And the channels service names the frame f2

  @r51
  Scenario: The standing rules of a channel with a page that answers and does not finish loading are not checked
    Given a page p1
    And a channel c1
    And the channel c1 has the page p1
    And an address a1
    And the reachability of the address a1 is `reachable`
    And the page p1 has the address a1
    And the loading of the address a1 is `not loaded`
    When the person checks the standing rules of the channel c1
    Then the channels service refuses this request
    And the channels service names the address a1
    And the channels service names the reachability of the address a1
    And the channels service names the loading of the address a1

  @r52
  Scenario: A done page of a flow that has no place is a fault
    Given a channel c1
    And the channel c1 exists
    And a flow f1
    And the channel c1 has the flow f1
    And a page p1
    And the flow f1 reaches the page p1
    And the flow f1 ends at the page p1
    And the page p1 has no place
    When the person checks the flows of the channel c1
    Then the channels service fails this check
    And the channels service names the flow f1
    And the channels service names the page p1
