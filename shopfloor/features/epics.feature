# generated from spec/capabilities/epics.md by features generate; do not edit
Feature: Epics
  Narrator: the person

  @g1 @r1
  Scenario: An epic opened is kept as a draft with its title, its goal and its quote
    Given an epic e1
    And a title t1
    And a goal g1
    And a quote q1
    When the person opens the epic e1 with the title t1 and the goal g1 and the quote q1
    Then the epic e1 has the title t1
    And the epics service keeps the epic e1
    And the epic e1 has the goal g1
    And the epic e1 has the quote q1
    And the status of the epic e1 is `draft`

  @g2 @r2
  Scenario: An epic is not opened without a title
    Given an epic e1
    When the person opens the epic e1 without a title
    Then the epics service refuses this request
    And the epics service names the title t1
    And the epic e1 has the title t1

  @g3 @r3
  Scenario: An epic is not opened without a goal
    Given an epic e1
    When the person opens the epic e1 without a goal
    Then the epics service refuses this request
    And the epics service names the goal g1
    And the epic e1 has the goal g1

  @g4 @r4
  Scenario: A draft epic started becomes started
    Given an epic e1
    And the status of the epic e1 is `draft`
    When the person starts the epic e1
    Then the epics service sets the status of the epic e1 to `started`
    And the epics service keeps the epic e1

  @g5 @r5
  Scenario: Only a draft epic is started
    Given an epic e1
    And the status of the epic e1 is not `draft`
    When the person starts the epic e1
    Then the epics service refuses this request
    And the epics service names the epic e1

  @g6 @r6
  Scenario: An item joined to an epic that is not closed is in the epic
    Given an epic e1
    And the status of the epic e1 is not `closed`
    And an item i1
    And no epic holds the item i1
    When the person joins the item i1 to the epic e1
    Then the epic e1 holds the item i1
    And the epics service keeps the epic e1

  @g7 @r7
  Scenario: An item is not joined to an epic that does not exist
    Given an epic e1
    And the epic e1 does not exist
    And an item i1
    When the person joins the item i1 to the epic e1
    Then the epics service refuses this request
    And the epics service names the epic e1

  @g8 @r8
  Scenario: An item is not joined to a closed epic
    Given an epic e1
    And the status of the epic e1 is `closed`
    And an item i1
    When the person joins the item i1 to the epic e1
    Then the epics service refuses this request
    And the epics service names the epic e1

  @g9 @r9
  Scenario: An item in an epic is not joined to another epic
    Given an item i1
    And an epic e1
    And the epic e1 holds the item i1
    And an epic e2
    When the person joins the item i1 to the epic e2
    Then the epics service refuses this request
    And the epics service names the epic e2

  @g10 @r10
  Scenario: An item removed from an epic is no longer in it
    Given an item i1
    And an epic e1
    And the epic e1 holds the item i1
    When the person removes the item i1 from the epic e1
    Then the epics service keeps the epic e2
    And the epic e2 does not hold the item i1

  @g11 @r11
  Scenario: An item not in an epic is not removed from it
    Given an epic e1
    And the epic e1 exists
    And an item i1
    And the epic e1 does not hold the item i1
    And the item i1 exists
    When the person removes the item i1 from the epic e1
    Then the epics service refuses this request
    And the epics service names the item i1

  @g12 @r12
  Scenario: An epic that is not closed becomes closed when closed
    Given an epic e1
    And the status of the epic e1 is not `closed`
    When the person closes the epic e1
    Then the epics service sets the status of the epic e1 to `closed`
    And the epics service keeps the epic e1

  @g13 @r13
  Scenario: A closed epic is not closed again
    Given an epic e1
    And the status of the epic e1 is `closed`
    When the person closes the epic e1
    Then the epics service refuses this request
    And the epics service names the epic e1

  @g14 @r14
  Scenario: An epic shown gives its title, its goal, its quotes and its items with their statuses
    Given an epic e1
    And a title t1
    And the epic e1 has the title t1
    And a goal g1
    And the epic e1 has the goal g1
    And a quote q1
    And the epic e1 has the quote q1
    And a quote q2
    And the epic e1 has the quote q2
    And a quote q3
    And the epic e1 does not have the quote q3
    And an item i1
    And the epic e1 holds the item i1
    And an item i2
    And the epic e1 holds the item i2
    And an item i3
    And the epic e1 does not hold the item i3
    And an item i4
    And the epic e1 holds the item i4
    And an item i5
    And the epic e1 holds the item i5
    When the person shows the epic e1
    Then the epics service returns the epic e1
    And the epics service returns the title t1
    And the epics service returns the goal g1
    And the epics service returns the quote q1
    And the epics service returns the quote q2
    And the epics service does not return the quote q3
    And the epics service returns the item i1
    And the epics service returns the item i2
    And the epics service does not return the item i3
    And the epics service returns the status of the item i4
    And the epics service returns the status of the item i5

  @g15 @r15
  Scenario: An epic shown gives an item after the prerequisite it depends on
    Given a prerequisite p1
    And an epic e1
    And the epic e1 holds the prerequisite p1
    And a dependency d1
    And the dependency d1 is on the prerequisite p1
    And an item i1
    And the item i1 has the dependency d1
    And the epic e1 holds the item i1
    When the person shows the epic e1
    Then the prerequisite p1 precedes the item i1
    And the epics service returns the prerequisite p1

  @g16 @r16
  Scenario: An epic that does not exist is not shown
    Given an epic e1
    And the epic e1 does not exist
    When the person shows the epic e1
    Then the epics service refuses this request
    And the epics service names the epic e1

  @g17 @r17
  Scenario: An epic that is not closed ranked takes the rank the person gives
    Given an epic e1
    And the status of the epic e1 is not `closed`
    When the person ranks the epic e1 with the rank `2`
    Then the epics service keeps the epic e1

  @g18 @r18
  Scenario: A closed epic is not ranked
    Given an epic e1
    And the status of the epic e1 is `closed`
    When the person ranks the epic e1
    Then the epics service refuses this request
    And the epics service names the epic e1

  @g19 @r19
  Scenario: An epic that does not exist is not ranked
    Given an epic e1
    And the epic e1 does not exist
    When the person ranks the epic e1
    Then the epics service refuses this request
    And the epics service names the epic e1

  @g20 @r20
  Scenario: The roadmap gives each epic that is not closed with its title, its status and its items with their statuses
    Given an epic e1
    And the status of the epic e1 is not `closed`
    And a title t1
    And the epic e1 has the title t1
    And an item i1
    And the epic e1 holds the item i1
    And an item i2
    And the epic e1 holds the item i2
    And an item i3
    And the epic e1 does not hold the item i3
    And an item i4
    And the epic e1 holds the item i4
    And an item i5
    And the epic e1 holds the item i5
    When the person shows the roadmap
    Then the epics service returns the epic e1
    And the epics service returns the title t1
    And the epics service returns the status of the epic e1
    And the epics service returns the item i1
    And the epics service returns the item i2
    And the epics service does not return the item i3
    And the epics service returns the status of the item i4
    And the epics service returns the status of the item i5

  @g21 @r21
  Scenario: A release note leaves out an epic that did not move
    Given a release note r1
    And the release note r1 exists
    And an epic e1
    And the epic e1 holds no item in the release note r1
    When the person drafts the release note r1
    Then the epics service does not return the epic e1

  @g22 @r22
  Scenario: The roadmap gives the epics in rank order
    Given an epic e1
    And the status of the epic e1 is not `closed`
    And the rank of the epic e1 is `2`
    And an epic e2
    And the status of the epic e2 is not `closed`
    And the rank of the epic e2 is `3`
    And an epic e3
    And the status of the epic e3 is not `closed`
    And the rank of the epic e3 is `1`
    When the person shows the roadmap
    Then the epics service returns the epic e1
    And the epics service returns the epic e2
    And the epics service returns the epic e3
    And the epics service returns every epic, ordered by rank, in ascending order

  @g24 @r24
  Scenario: The roadmap gives an item of an epic after the prerequisite it depends on
    Given an epic e1
    And the status of the epic e1 is not `closed`
    And a prerequisite p1
    And the epic e1 holds the prerequisite p1
    And a dependency d1
    And the dependency d1 is on the prerequisite p1
    And an item i1
    And the item i1 has the dependency d1
    And the epic e1 holds the item i1
    When the person shows the roadmap
    Then the prerequisite p1 precedes the item i1
    And the epics service returns the prerequisite p1

  @g25 @r25
  Scenario: The roadmap gives an item of an epic with no dependency before an item of the epic of lower value
    Given an epic e1
    And the status of the epic e1 is not `closed`
    And an item i1
    And the value of the item i1 is `high-value`
    And the item i1 has no dependency
    And the epic e1 holds the item i1
    And an item i2
    And the value of the item i2 is `low-value`
    And the epic e1 holds the item i2
    When the person shows the roadmap
    Then the value of the item i2 is `low-value`
    And the value of the item i1 is `high-value`
    And the item i1 precedes the item i2
    And the epics service returns the item i2

  @g26 @r26
  Scenario: The roadmap gives the items in no epic after the items of the epics
    Given an epic e1
    And the status of the epic e1 is not `closed`
    And an item i1
    And the epic e1 holds the item i1
    And an item i2
    And no epic holds the item i2
    When the person shows the roadmap
    Then the epic e1 holds the item i1
    And the item i1 precedes the item i2
    And the epics service returns the item i2

  @g27 @r27
  Scenario: A release note gives each epic that moved with its delivered item under it
    Given an item i1
    And a release note r1
    And the release note r1 holds the item i1
    And an epic e1
    And the epic e1 holds the item i1
    When the person drafts the release note r1
    Then the epics service returns the epic e1
    And the epics service returns the item i1

  @g28 @r28
  Scenario: A release note says which epic that moved is closed
    Given an epic e1
    And the status of the epic e1 is `closed`
    And an item i1
    And a release note r1
    And the release note r1 holds the item i1
    And the epic e1 holds the item i1
    When the person drafts the release note r1
    Then the epics service returns the epic e1
    And the epics service returns the status of the epic e1

  @g29 @r29
  Scenario: A release note gives the delivered items in no epic
    Given an item i1
    And a release note r1
    And the release note r1 holds the item i1
    And no epic holds the item i1
    When the person drafts the release note r1
    Then the epics service returns the item i1

  @g30 @r30
  Scenario: A release note gives the items in no epic after the epics
    Given an item i1
    And a release note r1
    And the release note r1 holds the item i1
    And an epic e1
    And the epic e1 holds the item i1
    And an item i2
    And the release note r1 holds the item i2
    And no epic holds the item i2
    When the person drafts the release note r1
    Then the epic e1 precedes the item i2
    And the epics service returns the epic e1

  @g32 @r32
  Scenario: A follow-up of an item in an epic joins the epic
    Given an item i1
    And an epic e1
    And the epic e1 holds the item i1
    And a session s1
    And a follow-up f1
    When the session s1 notes the follow-up f1 from the follow-up f1
    Then the epic e1 holds the follow-up f1
    And the epics service keeps the epic e1

  @g33 @r33
  Scenario: The flow names no item outside every started epic
    Given an item i1
    And no epic holds the item i1
    And a session s1
    When the session s1 shows the flow
    Then the epics service does not return the item i1

  @g35 @r35
  Scenario: The flow names a shaped item of a started epic to ready
    Given an epic e1
    And the status of the epic e1 is `started`
    And an item i1
    And the status of the item i1 is `shaped`
    And the epic e1 holds the item i1
    And a session s1
    When the session s1 shows the flow
    Then the epics service returns the item i1
    And the epics service returns the flow step f1
    And the instruction of the flow step f1 is `ready item`

  @g36 @r36
  Scenario: The flow names a ready item of a started epic to batch
    Given an epic e1
    And the status of the epic e1 is `started`
    And an item i1
    And the status of the item i1 is `ready`
    And the epic e1 holds the item i1
    And a session s1
    When the session s1 shows the flow
    Then the epics service returns the item i1
    And the epics service returns the flow step f1
    And the instruction of the flow step f1 is `batch item`

  @g37 @r37
  Scenario: The clusters give an idea in the cluster of the idea it depends on
    Given a prerequisite p1
    And the status of the prerequisite p1 is `idea`
    And no epic holds the prerequisite p1
    And an item i1
    And the status of the item i1 is `idea`
    And no epic holds the item i1
    And a dependency d1
    And the dependency d1 is on the prerequisite p1
    And the item i1 has the dependency d1
    And a session s1
    When the session s1 shows the clusters
    Then the cluster c1 holds the prerequisite p1
    And the cluster c1 holds the item i1
    And the epics service returns the item i1

  @g38 @r38
  Scenario: The clusters give each idea in no epic in one cluster
    Given an item i1
    And the status of the item i1 is `idea`
    And no epic holds the item i1
    And a session s1
    When the session s1 shows the clusters
    Then the cluster c1 holds the item i1
    And the epics service returns the item i1

  @g39 @r39
  Scenario: The clusters leave out an item in an epic
    Given an item i1
    And an epic e1
    And the epic e1 holds the item i1
    And a session s1
    When the session s1 shows the clusters
    Then the epics service does not return the item i1

  @g40 @r40
  Scenario: The clusters leave out an item that is not an idea
    Given an item i1
    And the status of the item i1 is not `idea`
    And a session s1
    When the session s1 shows the clusters
    Then the epics service does not return the item i1

  @g41 @r41
  Scenario: The clusters give each idea with the capability it belongs to
    Given an item i1
    And the status of the item i1 is `idea`
    And no epic holds the item i1
    And a capability c1
    And the item i1 belongs to the capability c1
    And a session s1
    When the session s1 shows the clusters
    Then the epics service returns the item i1
    And the item i1 belongs to the capability c1
    And the epics service returns the capability c1

  @g42 @r42
  Scenario: A follow-up of an item moves forward the product feature the item moves forward
    Given an item i1
    And a product feature p1
    And the item i1 moves forward the product feature p1
    And a session s1
    And a follow-up f1
    When the session s1 notes the follow-up f1 from the follow-up f1
    Then the follow-up f1 moves forward the product feature p1
    And the epics service keeps the follow-up f1

  @g43 @r43
  Scenario: The flow names a refined item of a started epic to shape
    Given an epic e1
    And the status of the epic e1 is `started`
    And an item i1
    And the status of the item i1 is `refined`
    And the epic e1 holds the item i1
    And a session s1
    When the session s1 shows the flow
    Then the epics service returns the item i1
    And the epics service returns the flow step f1
    And the instruction of the flow step f1 is `shape item`

  @g44 @r44
  Scenario: The flow names an idea of a started epic with a question on it to ask the person, with the question
    Given an epic e1
    And the status of the epic e1 is `started`
    And an item i1
    And the status of the item i1 is `idea`
    And the epic e1 holds the item i1
    And a question q1
    And the question q1 is on the item i1
    And the question q1 exists
    And a session s1
    When the session s1 shows the flow
    Then the epics service returns the item i1
    And the question q1 is on the item i1
    And the epics service returns the question q1
    And the epics service returns the flow step f1
    And the instruction of the flow step f1 is `ask the person`

  @g45 @r45
  Scenario: The flow gives the ideas to ask the person about together, before the other items
    Given an epic e1
    And the status of the epic e1 is `started`
    And an item i1
    And the status of the item i1 is `idea`
    And the epic e1 holds the item i1
    And a question q1
    And the question q1 is on the item i1
    And the question q1 exists
    And an item i2
    And the status of the item i2 is `refined`
    And the epic e1 holds the item i2
    And a session s1
    When the session s1 shows the flow
    Then the status of the item i2 is `refined`
    And the status of the item i1 is `idea`
    And the item i1 precedes the item i2
    And the epics service returns the item i2

  @g46 @r46
  Scenario: The flow names an idea of a started epic with no question on it to refine
    Given an epic e1
    And the status of the epic e1 is `started`
    And an item i1
    And the status of the item i1 is `idea`
    And the epic e1 holds the item i1
    And no question is on the item i1
    And a session s1
    When the session s1 shows the flow
    Then the epics service returns the item i1
    And the epics service returns the flow step f1
    And the instruction of the flow step f1 is `refine item`
