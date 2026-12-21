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
