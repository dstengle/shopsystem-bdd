# generated from spec/capabilities/items.md by features generate; do not edit
Feature: Items
  Narrator: the person

  @g1 @r1
  Scenario: A shaped item that meets the readiness bar is readied
    Given an item i1
    And the status of the item i1 is `shaped`
    And the item i1 meets this readiness bar
    When the person readies the item i1
    Then the backlog service sets the status of the item i1 to `ready`

  @g2 @r2
  Scenario: An item that does not meet the readiness bar is refused, naming each bar check it does not meet
    Given an item i1
    And the status of the item i1 is `shaped`
    And the item i1 does not meet this readiness bar
    And a bar check b1
    And the item i1 does not meet the bar check b1
    And a bar check b2
    And the item i1 does not meet the bar check b2
    When the person readies the item i1
    Then the backlog service refuses this request
    And the backlog service names the bar check b1
    And the backlog service names the bar check b2

  @g4 @r4
  Scenario: Readying an item asks the person nothing
    Given an item i1
    When the person readies the item i1
    Then the backlog service does not ask a question

  @g5 @r5
  Scenario: An item a term of which violates a rule is not readied
    Given an item i1
    And the status of the item i1 is `shaped`
    And a term t1
    And the item i1 holds the term t1
    And a rule r1
    And the term t1 violates the rule r1
    When the person readies the item i1
    Then the backlog service refuses this request
    And the backlog service names the term t1
    And the backlog service names the rule r1

  @g6 @r6
  Scenario: An item a requirement of which has no translation is not readied
    Given an item i1
    And the status of the item i1 is `shaped`
    And a requirement r1
    And the item i1 holds the requirement r1
    And the requirement r1 has no translation
    When the person readies the item i1
    Then the backlog service refuses this request
    And the backlog service names the requirement r1

  @g7 @r7
  Scenario: An item a universal condition of which has no translation is not readied
    Given `universal` does not exist
    And an item i1
    And the status of the item i1 is `shaped`
    And a universal condition u1
    And the item i1 holds the universal condition u1
    And the universal condition u1 has no translation
    When the person readies the item i1
    Then the backlog service refuses this request
    And the backlog service names the universal condition u1

  @g8 @r8
  Scenario: Every requirement of an item that has no parse and every one that has no translation is named at once
    Given an item i1
    And the status of the item i1 is `shaped`
    And a requirement r1
    And the item i1 holds the requirement r1
    And the requirement r1 has no parse
    And a requirement r2
    And the item i1 holds the requirement r2
    And the requirement r2 has no translation
    And a requirement r3
    And the item i1 holds the requirement r3
    And the requirement r3 has no parse
    And a requirement r4
    And the item i1 holds the requirement r4
    And the requirement r4 has no parse
    And a requirement r5
    And the requirement r5 has no parse
    And the item i1 does not hold the requirement r5
    And a requirement r6
    And the item i1 holds the requirement r6
    And the requirement r6 has no translation
    And a requirement r7
    And the item i1 holds the requirement r7
    And the requirement r7 has no translation
    And a requirement r8
    And the requirement r8 has no translation
    And the item i1 does not hold the requirement r8
    When the person readies the item i1
    Then the backlog service refuses this request
    And the backlog service names the requirement r3
    And the backlog service names the requirement r4
    And the backlog service does not name the requirement r5
    And the backlog service names the requirement r6
    And the backlog service names the requirement r7
    And the backlog service does not name the requirement r8

  @g9 @r9
  Scenario: A shaped item that holds a chore and no requirement is readied
    Given an item i1
    And the status of the item i1 is `shaped`
    And a chore c1
    And the item i1 holds the chore c1
    And the item i1 holds no requirement
    When the person readies the item i1
    Then the backlog service sets the status of the item i1 to `ready`

  @g10 @r10
  Scenario: An item a requirement group of which violates a rule is not readied
    Given an item i1
    And the status of the item i1 is `shaped`
    And a requirement group r1
    And the item i1 holds the requirement group r1
    And a rule r2
    And the requirement group r1 violates the rule r2
    When the person readies the item i1
    Then the backlog service refuses this request
    And the backlog service names the requirement group r1
    And the backlog service names the rule r2

  @g11 @r11
  Scenario: A dependency linked to an item is kept
    Given an item i1
    When the person links the item i1
    Then the backlog service keeps the dependency d1
    And the dependency d1 is on the item i1

  @g13 @r13
  Scenario: An idea noted is kept as an item
    Given an idea i1
    When the person notes the idea i1
    Then the backlog service keeps the item i2
    And the status of the item i2 is `idea`

  @g16 @r16
  Scenario: An item rated keeps its value, urgency and size
    Given an item i1
    When the person rates the item i1 with the value `high-value` and the urgency `low-urgency` and the size `small`
    Then the backlog service sets the value of the item i1 to `high-value`
    And the backlog service sets the urgency of the item i1 to `low-urgency`
    And the backlog service sets the size of the item i1 to `small`
    And the backlog service keeps the item i1

  @g17 @r17
  Scenario: The backlog gives an open item's dependencies
    Given an item i1
    And the status of the item i1 is not `delivered`
    And a dependency d1
    And the dependency d1 is on the item i1
    And the dependency d1 exists
    And an item i2
    And the item i2 has the dependency d1
    When the person lists this backlog
    Then the backlog service returns the item i2
    And the backlog service returns the dependency d1

  @g20 @r20
  Scenario: An item that needs input answered becomes shaped
    Given an item i1
    And the status of the item i1 is `needs-input`
    When the person answers the item i1
    Then the backlog service sets the status of the item i1 to `shaped`
    And the backlog service keeps the item i1

  @g21 @r21
  Scenario: The backlog gives the questions of an item that needs input
    Given an item i1
    And the status of the item i1 is `needs-input`
    And a question q1
    And the question q1 is on the item i1
    And a question q2
    And the question q2 is on the item i1
    And a question q3
    And the question q3 is not on the item i1
    When the person lists this backlog
    Then the backlog service returns the item i1
    And the backlog service returns the question q1
    And the backlog service returns the question q2
    And the backlog service does not return the question q3

  @g23 @r23
  Scenario: An idea is kept while the shared store does not answer
    Given the availability of this shared store is `unreachable`
    And an idea i1
    When the person notes the idea i1
    Then the backlog service keeps the item i2
    And the status of the item i2 is `idea`
    And the backlog service names this shared store
    And the backlog service completes this request

  @g24 @r24
  Scenario: No idea is noted in the workspace of a task
    Given a workspace w1
    And a task t1
    And the task t1 has the workspace w1
    And the workspace w1 holds this repository
    And an idea i1
    When the person notes the idea i1
    Then the backlog service refuses this request
    And the backlog service names the task t1

  @g25 @r25
  Scenario: An idea noted in a workspace keeps its shared workspace of another name
    Given a workspace name w2
    And a workspace w1
    And the workspace w1 has the workspace name w2
    And the workspace w1 holds this repository
    And a shared workspace s1
    And the workspace w1 has the shared workspace s1
    And a workspace name w3
    And the shared workspace s1 has the workspace name w3
    And an idea i1
    When the person notes the idea i1
    Then the backlog service keeps the item i2
    And the status of the item i2 is `idea`
    And the backlog service keeps the shared workspace s1

  @g26 @r26
  Scenario: The backlog gives each item's title, status, provenance and ratings
    Given an item i1
    And the item i1 exists
    And a title t1
    And the item i1 has the title t1
    When the person lists this backlog
    Then the backlog service returns the item i1
    And the backlog service returns the title t1
    And the backlog service returns the status of the item i1
    And the backlog service returns the provenance of the item i1
    And the backlog service returns the value of the item i1
    And the backlog service returns the urgency of the item i1
    And the backlog service returns the size of the item i1

  @g28 @r28
  Scenario: The backlog names the note an idea with no shaping note waits on
    Given an item i1
    And the status of the item i1 is `idea`
    And the item i1 has no shaping note
    When the person lists this backlog
    Then the backlog service returns the item i1
    And the backlog service names the note

  @g30 @r30
  Scenario: An item with a request line not settled is not readied
    Given an item i1
    And the status of the item i1 is `shaped`
    And a request line r1
    And the item i1 has the request line r1
    And the line outcome of the request line r1 is not `accepted`
    And the line outcome of the request line r1 is not `refused`
    And the line outcome of the request line r1 is not `withdrawn`
    And a session s1
    When the session s1 readies the item i1
    Then the backlog service refuses this request
    And the backlog service names the request line r1

  @g31 @r31
  Scenario: A ready item reopened becomes shaped
    Given an item i1
    And the status of the item i1 is `ready`
    When the person reopens the item i1
    Then the backlog service sets the status of the item i1 to `shaped`
    And the backlog service keeps the item i1

  @g32 @r32
  Scenario: Only a ready item is reopened
    Given an item i1
    And the status of the item i1 is not `ready`
    When the person reopens the item i1
    Then the backlog service refuses this request
    And the backlog service names the item i1

  @g34 @r34
  Scenario: A closed item is not merged (case 1)
    Given an item i1
    And the status of the item i1 is `delivered`
    When the person merges the item i1
    Then the backlog service refuses this request
    And the backlog service names the item i1

  @g34 @r34
  Scenario: A closed item is not merged (case 2)
    Given an item i1
    And the status of the item i1 is `refused`
    When the person merges the item i1
    Then the backlog service refuses this request
    And the backlog service names the item i1

  @g34 @r34
  Scenario: A closed item is not merged (case 3)
    Given an item i1
    And the status of the item i1 is `withdrawn`
    When the person merges the item i1
    Then the backlog service refuses this request
    And the backlog service names the item i1

  @g35 @r35
  Scenario: A ready item that meets the readiness bar is checked again
    Given an item i1
    And the status of the item i1 is `ready`
    And the item i1 meets this readiness bar
    When the person readies the item i1
    Then the backlog service completes this request
    And the backlog service keeps the item i1

  @g36 @r36
  Scenario: A ready item that does not meet the readiness bar is refused, naming each bar check it does not meet
    Given an item i1
    And the status of the item i1 is `ready`
    And the item i1 does not meet this readiness bar
    And a bar check b1
    And the item i1 does not meet the bar check b1
    And a bar check b2
    And the item i1 does not meet the bar check b2
    When the person readies the item i1
    Then the backlog service refuses this request
    And the backlog service names the bar check b1
    And the backlog service names the bar check b2

  @g37 @r37
  Scenario: An item that is neither shaped nor ready is not readied
    Given an item i1
    And the status of the item i1 is not `shaped`
    And the status of the item i1 is not `ready`
    When the person readies the item i1
    Then the backlog service refuses this request
    And the backlog service names the item i1

  @g39 @r39
  Scenario: A closed item takes no note (case 1)
    Given an item i1
    And the status of the item i1 is `delivered`
    When the person annotates the item i1
    Then the backlog service refuses this request
    And the backlog service names the item i1

  @g39 @r39
  Scenario: A closed item takes no note (case 2)
    Given an item i1
    And the status of the item i1 is `refused`
    When the person annotates the item i1
    Then the backlog service refuses this request
    And the backlog service names the item i1

  @g39 @r39
  Scenario: A closed item takes no note (case 3)
    Given an item i1
    And the status of the item i1 is `withdrawn`
    When the person annotates the item i1
    Then the backlog service refuses this request
    And the backlog service names the item i1

  @g40 @r40
  Scenario: An item a requirement of which uses a construct the construct catalogue does not define is not readied
    Given an item i1
    And the status of the item i1 is `shaped`
    And a requirement r1
    And the item i1 holds the requirement r1
    And a construct c1
    And the construct c1 has no catalogue entry
    And the requirement r1 uses the construct c1
    When the person readies the item i1
    Then the backlog service refuses this request
    And the backlog service names the requirement r1
    And the backlog service names the construct c1

  @g41 @r41
  Scenario: An item a model line of which violates a rule is not readied
    Given an item i1
    And the status of the item i1 is `shaped`
    And a model line m1
    And the item i1 holds the model line m1
    And a rule r1
    And the model line m1 violates the rule r1
    When the person readies the item i1
    Then the backlog service refuses this request
    And the backlog service names the model line m1
    And the backlog service names the rule r1

  @g43 @r43
  Scenario: An item is not merged into itself
    Given a successor s1
    And a reason r1
    When the person merges the successor s1 with the successor s1 and the reason r1
    Then the backlog service refuses this request
    And the backlog service names the successor s1

  @g45 @r45
  Scenario: An item is not merged into a closed successor (case 1)
    Given a successor s1
    And the status of the successor s1 is `delivered`
    And an item i1
    And the status of the item i1 is `idea`
    And a reason r1
    When the person merges the item i1 with the successor s1 and the reason r1
    Then the backlog service refuses this request
    And the backlog service names the successor s1

  @g45 @r45
  Scenario: An item is not merged into a closed successor (case 2)
    Given a successor s1
    And the status of the successor s1 is `delivered`
    And an item i1
    And the status of the item i1 is `shaped`
    And a reason r1
    When the person merges the item i1 with the successor s1 and the reason r1
    Then the backlog service refuses this request
    And the backlog service names the successor s1

  @g45 @r45
  Scenario: An item is not merged into a closed successor (case 3)
    Given a successor s1
    And the status of the successor s1 is `delivered`
    And an item i1
    And the status of the item i1 is `ready`
    And a reason r1
    When the person merges the item i1 with the successor s1 and the reason r1
    Then the backlog service refuses this request
    And the backlog service names the successor s1

  @g45 @r45
  Scenario: An item is not merged into a closed successor (case 4)
    Given a successor s1
    And the status of the successor s1 is `delivered`
    And an item i1
    And the status of the item i1 is `needs-input`
    And a reason r1
    When the person merges the item i1 with the successor s1 and the reason r1
    Then the backlog service refuses this request
    And the backlog service names the successor s1

  @g45 @r45
  Scenario: An item is not merged into a closed successor (case 5)
    Given a successor s1
    And the status of the successor s1 is `refused`
    And an item i1
    And the status of the item i1 is `idea`
    And a reason r1
    When the person merges the item i1 with the successor s1 and the reason r1
    Then the backlog service refuses this request
    And the backlog service names the successor s1

  @g45 @r45
  Scenario: An item is not merged into a closed successor (case 6)
    Given a successor s1
    And the status of the successor s1 is `refused`
    And an item i1
    And the status of the item i1 is `shaped`
    And a reason r1
    When the person merges the item i1 with the successor s1 and the reason r1
    Then the backlog service refuses this request
    And the backlog service names the successor s1

  @g45 @r45
  Scenario: An item is not merged into a closed successor (case 7)
    Given a successor s1
    And the status of the successor s1 is `refused`
    And an item i1
    And the status of the item i1 is `ready`
    And a reason r1
    When the person merges the item i1 with the successor s1 and the reason r1
    Then the backlog service refuses this request
    And the backlog service names the successor s1

  @g45 @r45
  Scenario: An item is not merged into a closed successor (case 8)
    Given a successor s1
    And the status of the successor s1 is `refused`
    And an item i1
    And the status of the item i1 is `needs-input`
    And a reason r1
    When the person merges the item i1 with the successor s1 and the reason r1
    Then the backlog service refuses this request
    And the backlog service names the successor s1

  @g45 @r45
  Scenario: An item is not merged into a closed successor (case 9)
    Given a successor s1
    And the status of the successor s1 is `withdrawn`
    And an item i1
    And the status of the item i1 is `idea`
    And a reason r1
    When the person merges the item i1 with the successor s1 and the reason r1
    Then the backlog service refuses this request
    And the backlog service names the successor s1

  @g45 @r45
  Scenario: An item is not merged into a closed successor (case 10)
    Given a successor s1
    And the status of the successor s1 is `withdrawn`
    And an item i1
    And the status of the item i1 is `shaped`
    And a reason r1
    When the person merges the item i1 with the successor s1 and the reason r1
    Then the backlog service refuses this request
    And the backlog service names the successor s1

  @g45 @r45
  Scenario: An item is not merged into a closed successor (case 11)
    Given a successor s1
    And the status of the successor s1 is `withdrawn`
    And an item i1
    And the status of the item i1 is `ready`
    And a reason r1
    When the person merges the item i1 with the successor s1 and the reason r1
    Then the backlog service refuses this request
    And the backlog service names the successor s1

  @g45 @r45
  Scenario: An item is not merged into a closed successor (case 12)
    Given a successor s1
    And the status of the successor s1 is `withdrawn`
    And an item i1
    And the status of the item i1 is `needs-input`
    And a reason r1
    When the person merges the item i1 with the successor s1 and the reason r1
    Then the backlog service refuses this request
    And the backlog service names the successor s1

  @g46 @r46
  Scenario: An in-batch item is not merged
    Given an item i1
    And the status of the item i1 is `in-batch`
    When the person merges the item i1
    Then the backlog service refuses this request
    And the backlog service names the item i1

  @g47 @r47
  Scenario: An in-batch item takes no note
    Given an item i1
    And the status of the item i1 is `in-batch`
    When the person annotates the item i1
    Then the backlog service refuses this request
    And the backlog service names the item i1

  @g49 @r49
  Scenario: A closed item is not retitled (case 1)
    Given an item i1
    And the status of the item i1 is `delivered`
    When the person retitles the item i1
    Then the backlog service refuses this request
    And the backlog service names the item i1

  @g49 @r49
  Scenario: A closed item is not retitled (case 2)
    Given an item i1
    And the status of the item i1 is `refused`
    When the person retitles the item i1
    Then the backlog service refuses this request
    And the backlog service names the item i1

  @g49 @r49
  Scenario: A closed item is not retitled (case 3)
    Given an item i1
    And the status of the item i1 is `withdrawn`
    When the person retitles the item i1
    Then the backlog service refuses this request
    And the backlog service names the item i1

  @g50 @r50
  Scenario: An item split keeps a new item that holds the chosen requirement and derives from it (case 1)
    Given an item i1
    And the status of the item i1 is `idea`
    And a requirement r1
    And the item i1 holds the requirement r1
    And an item i2
    When the person splits the item i1 with the requirement r1
    Then the backlog service keeps the item i2
    And the item i2 holds the requirement r1
    And the backlog service names the item i2

  @g50 @r50
  Scenario: An item split keeps a new item that holds the chosen requirement and derives from it (case 2)
    Given an item i1
    And the status of the item i1 is `shaped`
    And a requirement r1
    And the item i1 holds the requirement r1
    And an item i2
    When the person splits the item i1 with the requirement r1
    Then the backlog service keeps the item i2
    And the item i2 holds the requirement r1
    And the backlog service names the item i2

  @g51 @r51
  Scenario: An item is not split with a requirement of another item (case 1)
    Given a requirement r1
    And an item i1
    And the item i1 holds the requirement r1
    And an item i2
    And the status of the item i2 is `idea`
    When the person splits the item i2 with the requirement r1
    Then the backlog service refuses this request
    And the backlog service names the requirement r1

  @g51 @r51
  Scenario: An item is not split with a requirement of another item (case 2)
    Given a requirement r1
    And an item i1
    And the item i1 holds the requirement r1
    And an item i2
    And the status of the item i2 is `shaped`
    When the person splits the item i2 with the requirement r1
    Then the backlog service refuses this request
    And the backlog service names the requirement r1

  @g52 @r52
  Scenario: An item that is neither an idea nor shaped is not split
    Given an item i1
    And the status of the item i1 is not `idea`
    And the status of the item i1 is not `shaped`
    When the person splits the item i1
    Then the backlog service refuses this request
    And the backlog service names the item i1

  @g53 @r53
  Scenario: A shaped item whose only lines are universal conditions that have a translation is readied
    Given an item i1
    And the status of the item i1 is `shaped`
    And a universal condition u1
    And the item i1 holds the universal condition u1
    And the item i1 holds no requirement
    And the item i1 meets this readiness bar
    When the person readies the item i1
    Then the backlog service sets the status of the item i1 to `ready`

  @g54 @r54
  Scenario: An item whose only lines are universal conditions is checked, naming a universal condition that has no translation
    Given an item i1
    And the status of the item i1 is `shaped`
    And the item i1 holds no requirement
    And a universal condition u1
    And the item i1 holds the universal condition u1
    And the universal condition u1 has no translation
    When the person readies the item i1
    Then the backlog service refuses this request
    And the backlog service names the universal condition u1

  @g55 @r55
  Scenario: An item whose requirement group shares a group title with another of its capability is not readied
    Given an item i1
    And the status of the item i1 is `shaped`
    And a requirement group r1
    And a capability c1
    And the capability c1 has the requirement group r1
    And a group title g1
    And the requirement group r1 has the group title g1
    And a requirement group r2
    And the capability c1 has the requirement group r2
    And the requirement group r2 has the group title g1
    And the item i1 holds the requirement group r2
    When the person readies the item i1
    Then the backlog service refuses this request
    And the backlog service names the group title g1

  @g56 @r56
  Scenario: An item delivered is delivered
    Given an item i1
    And the status of the item i1 is `in-batch`
    And a session s1
    When the session s1 delivers the item i1
    Then the backlog service sets the status of the item i1 to `delivered`

  @g57 @r57
  Scenario: An item restored is ready again
    Given an item i1
    And the status of the item i1 is `in-batch`
    And a session s1
    When the session s1 restores the item i1
    Then the backlog service sets the status of the item i1 to `ready`

  @g58 @r58
  Scenario: An item suspended needs input and keeps its question
    Given an item i1
    And the status of the item i1 is `in-batch`
    And a session s1
    And a question q1
    When the session s1 suspends the item i1 with the question q1
    Then the backlog service sets the status of the item i1 to `needs-input`
    And the question q1 is on the item i1
    And the backlog service keeps the question q1

  @g59 @r59
  Scenario: An item allocated to a batch is in-batch
    Given an item i1
    And the status of the item i1 is `ready`
    And a session s1
    When the session s1 allocates the item i1
    Then the backlog service sets the status of the item i1 to `in-batch`

  @g60 @r60
  Scenario: Only a ready item is allocated
    Given an item i1
    And the status of the item i1 is not `ready`
    And a session s1
    When the session s1 allocates the item i1
    Then the backlog service refuses this request
    And the backlog service names the item i1
    And the backlog service names `item not ready`

  @g61 @r61
  Scenario: Only an item in a batch is delivered
    Given an item i1
    And the status of the item i1 is not `in-batch`
    And a session s1
    When the session s1 delivers the item i1
    Then the backlog service refuses this request
    And the backlog service names the item i1
    And the backlog service names `item not in-batch`

  @g62 @r62
  Scenario: Only an item in a batch is restored
    Given an item i1
    And the status of the item i1 is not `in-batch`
    And a session s1
    When the session s1 restores the item i1
    Then the backlog service refuses this request
    And the backlog service names the item i1
    And the backlog service names `item not in-batch`

  @g63 @r63
  Scenario: Only an item in a batch is suspended
    Given an item i1
    And the status of the item i1 is not `in-batch`
    And a session s1
    And a question q1
    When the session s1 suspends the item i1 with the question q1
    Then the backlog service refuses this request
    And the backlog service names the item i1
    And the backlog service names `item not in-batch`

  @g65 @r65
  Scenario: A shaped item whose only lines are moved terms is readied
    Given an item i1
    And the status of the item i1 is `shaped`
    And a term t1
    And the item i1 moves the term t1
    And the item i1 holds no requirement
    And the item i1 meets this readiness bar
    When the person readies the item i1
    Then the backlog service sets the status of the item i1 to `ready`

  @g66 @r66
  Scenario: A shaped item whose ids a capability holds is readied
    Given an item i1
    And the status of the item i1 is `shaped`
    And the item i1 meets this readiness bar
    And a requirement id r1
    And the item i1 holds the requirement id r1
    And a capability c1
    And the capability c1 holds the requirement id r1
    When the person readies the item i1
    Then the backlog service sets the status of the item i1 to `ready`

  @g67 @r67
  Scenario: A ready item whose ids a capability holds is readied again
    Given an item i1
    And the status of the item i1 is `ready`
    And the item i1 meets this readiness bar
    And a requirement id r1
    And the item i1 holds the requirement id r1
    And a capability c1
    And the capability c1 holds the requirement id r1
    When the person readies the item i1
    Then the backlog service completes this request
    And the backlog service keeps the item i1

  @g68 @r68
  Scenario: A shaped item whose only lines are pack imports is readied
    Given an item i1
    And the status of the item i1 is `shaped`
    And a pack p1
    And the item i1 imports the pack p1
    And the item i1 holds no requirement
    And the item i1 meets this readiness bar
    When the person readies the item i1
    Then the backlog service sets the status of the item i1 to `ready`

  @g69 @r69
  Scenario: A shaped item whose only lines are retired terms is readied
    Given an item i1
    And the status of the item i1 is `shaped`
    And a term t1
    And the item i1 retires the term t1
    And the item i1 holds no requirement
    And the item i1 meets this readiness bar
    When the person readies the item i1
    Then the backlog service sets the status of the item i1 to `ready`

  @g70 @r70
  Scenario: An item that imports a pack and retires the term of the element a pack term spells is readied
    Given an item i1
    And the status of the item i1 is `shaped`
    And a pack p1
    And the item i1 imports the pack p1
    And a term t1
    And the pack p1 has the term t1
    And an element e1
    And the element e1 refers to the term t1
    And an element e2
    And the term t1 spells the element e2
    And a term t2
    And the term t2 means the element e2
    And the item i1 retires the term t2
    And the item i1 meets this readiness bar
    When the person readies the item i1
    Then the backlog service sets the status of the item i1 to `ready`

  @g71 @r71
  Scenario: An item whose port line supports one of its core lines is readied
    Given an item i1
    And the status of the item i1 is `shaped`
    And a port line p1
    And the item i1 holds the port line p1
    And a core line c1
    And the item i1 holds the core line c1
    And a requirement id r1
    And the core line c1 has the requirement id r1
    And the port line p1 supports the requirement id r1
    When the person readies the item i1
    Then the backlog service sets the status of the item i1 to `ready`

  @g72 @r72
  Scenario: An item whose port outcome no line handles is not readied
    Given an item i1
    And the status of the item i1 is `shaped`
    And a port line p1
    And an operation o1
    And the port line p1 governs the operation o1
    And the item i1 holds the port line p1
    And an operation outcome o2
    And the operation o1 has the operation outcome o2
    And no core line handles the operation outcome o2
    And no port line excludes the operation outcome o2
    When the person readies the item i1
    Then the backlog service refuses this request
    And the backlog service names the operation outcome o2
    And the backlog service names `v_pb2`

  @g74 @r74
  Scenario: A shaped item whose only lines dedicate requirement groups to jobs is readied
    Given an item i1
    And the status of the item i1 is `shaped`
    And a requirement group r1
    And a job j1
    And the requirement group r1 serves the job j1
    And the item i1 holds the requirement group r1
    And the item i1 holds no requirement
    And the item i1 meets this readiness bar
    When the person readies the item i1
    Then the backlog service sets the status of the item i1 to `ready`

  @g75 @r75
  Scenario: A shaped item whose only lines are model lines that move is readied
    Given an item i1
    And the status of the item i1 is `shaped`
    And a model line m1
    And a module m2
    And the model line m1 moves to the module m2
    And the item i1 holds the model line m1
    And the item i1 holds no requirement
    And the item i1 meets this readiness bar
    When the person readies the item i1
    Then the backlog service sets the status of the item i1 to `ready`

  @g76 @r76
  Scenario: An item whose line performs another module's lifecycle transition is not readied
    Given an item i1
    And the status of the item i1 is `shaped`
    And a lifecycle l1
    And a module m1
    And the module m1 holds the lifecycle l1
    And a transition t1
    And the lifecycle l1 has the transition t1
    And an operation o1
    And the operation o1 performs the transition t1
    And a module m2
    And the module m2 holds the operation o1
    And a core line c1
    And the core line c1 uses the operation o1
    And the item i1 holds the core line c1
    When the person readies the item i1
    Then the backlog service refuses this request
    And the backlog service names the core line c1
    And the backlog service names `v_m9`

  @g77 @r77
  Scenario: A layout file's shop directory holds the item an idea is noted as
    Given a shop directory s1
    And a layout file l1
    And the layout file l1 has the shop directory s1
    And a context folder c1
    And the context folder c1 holds the layout file l1
    And an idea i1
    When the person notes the idea i1
    Then the layout file l1 has the shop directory s2
    And the backlog service keeps the item i2
    And the shop directory s2 holds the item i2

  @g78 @r78
  Scenario: A shaped item whose requirement uses a term of a module the item imports is readied
    Given an item i1
    And the status of the item i1 is `shaped`
    And a module m1
    And the item i1 imports the module m1
    And a term t1
    And the module m1 holds the term t1
    And a requirement r1
    And the requirement r1 uses the term t1
    And the item i1 holds the requirement r1
    When the person readies the item i1
    Then the backlog service sets the status of the item i1 to `ready`

  @g80 @r80
  Scenario: A session that starts is not told of a delivered, refused or withdrawn item (case 1)
    Given an item i1
    And the status of the item i1 is `delivered`
    And a session s1
    When the session s1 starts
    Then the backlog service does not notify the session s1 of the item i1

  @g80 @r80
  Scenario: A session that starts is not told of a delivered, refused or withdrawn item (case 2)
    Given an item i1
    And the status of the item i1 is `refused`
    And a session s1
    When the session s1 starts
    Then the backlog service does not notify the session s1 of the item i1

  @g80 @r80
  Scenario: A session that starts is not told of a delivered, refused or withdrawn item (case 3)
    Given an item i1
    And the status of the item i1 is `withdrawn`
    And a session s1
    When the session s1 starts
    Then the backlog service does not notify the session s1 of the item i1

  @g82 @r82
  Scenario: A session that starts is told every batch not merged or abandoned
    Given a batch b1
    And the status of the batch b1 is not `merged`
    And the status of the batch b1 is not `abandoned`
    And a session s1
    When the session s1 starts
    Then the backlog service notifies the session s1 of the batch b1

  @g83 @r83
  Scenario: A session that starts is not told of a merged or abandoned batch (case 1)
    Given a batch b1
    And the status of the batch b1 is `merged`
    And a session s1
    When the session s1 starts
    Then the backlog service does not notify the session s1 of the batch b1

  @g83 @r83
  Scenario: A session that starts is not told of a merged or abandoned batch (case 2)
    Given a batch b1
    And the status of the batch b1 is `abandoned`
    And a session s1
    When the session s1 starts
    Then the backlog service does not notify the session s1 of the batch b1

  @g84 @r84
  Scenario: An item linked to a report names the report, and the report names the item
    Given an item i1
    And a report r1
    When the person links the item i1 to the report r1
    Then the item i1 refers to the report r1
    And the backlog service keeps the item i1
    And the report r1 refers to the item i1
    And the backlog service keeps the report r1

  @g85 @r85
  Scenario: A report is not linked to an item that does not exist
    Given an item i1
    And the item i1 does not exist
    And a report r1
    When the person links the item i1 to the report r1
    Then the backlog service refuses this request
    And the backlog service names the item i1

  @g86 @r86
  Scenario: An item shown gives its title and its reports
    Given an item i1
    And a title t1
    And the item i1 has the title t1
    And a report r1
    And the item i1 refers to the report r1
    And a report r2
    And the item i1 refers to the report r2
    And a report r3
    And the item i1 does not refer to the report r3
    When the person shows the item i1
    Then the backlog service returns the title t1
    And the backlog service returns the report r1
    And the backlog service returns the report r2
    And the backlog service does not return the report r3

  @g87 @r87
  Scenario: A report unlinked from an item no longer names the item
    Given a report r1
    And an item i1
    And the report r1 refers to the item i1
    When the person unlinks the item i1 from the report r1
    Then the backlog service keeps the report r2
    And the report r2 does not refer to the item i1

  @g88 @r88
  Scenario: An item unlinked from a report no longer names the report
    Given an item i1
    And a report r1
    And the item i1 refers to the report r1
    When the person unlinks the item i1 from the report r1
    Then the backlog service keeps the item i2
    And the item i2 does not refer to the report r1

  @g90 @r90
  Scenario: A report is told when an item it refers to is readied
    Given an item i1
    And a report r1
    And the item i1 refers to the report r1
    And the status of the item i1 is `shaped`
    And the item i1 meets this readiness bar
    When the person readies the item i1
    Then the backlog service keeps the entry e1
    And the entry e1 is on the report r1

  @g91 @r91
  Scenario: A report is told when an item it refers to goes into a batch
    Given an item i1
    And a report r1
    And the item i1 refers to the report r1
    And the status of the item i1 is `ready`
    And a session s1
    When the session s1 allocates the item i1
    Then the backlog service keeps the entry e1
    And the entry e1 is on the report r1

  @g92 @r92
  Scenario: A report is told when an item it refers to is delivered
    Given an item i1
    And a report r1
    And the item i1 refers to the report r1
    And the status of the item i1 is `in-batch`
    And a session s1
    When the session s1 delivers the item i1
    Then the backlog service keeps the entry e1
    And the entry e1 is on the report r1

  @g93 @r93
  Scenario: A report is told when an item it refers to is withdrawn, and why (case 1)
    Given an item i1
    And a report r1
    And the item i1 refers to the report r1
    And the status of the item i1 is `idea`
    And a reason r2
    When the person withdraws the item i1 with the reason r2
    Then the backlog service keeps the entry e1
    And the entry e1 is on the report r1
    And the entry e1 holds the reason r2

  @g93 @r93
  Scenario: A report is told when an item it refers to is withdrawn, and why (case 2)
    Given an item i1
    And a report r1
    And the item i1 refers to the report r1
    And the status of the item i1 is `shaped`
    And a reason r2
    When the person withdraws the item i1 with the reason r2
    Then the backlog service keeps the entry e1
    And the entry e1 is on the report r1
    And the entry e1 holds the reason r2

  @g93 @r93
  Scenario: A report is told when an item it refers to is withdrawn, and why (case 3)
    Given an item i1
    And a report r1
    And the item i1 refers to the report r1
    And the status of the item i1 is `ready`
    And a reason r2
    When the person withdraws the item i1 with the reason r2
    Then the backlog service keeps the entry e1
    And the entry e1 is on the report r1
    And the entry e1 holds the reason r2

  @g93 @r93
  Scenario: A report is told when an item it refers to is withdrawn, and why (case 4)
    Given an item i1
    And a report r1
    And the item i1 refers to the report r1
    And the status of the item i1 is `needs-input`
    And a reason r2
    When the person withdraws the item i1 with the reason r2
    Then the backlog service keeps the entry e1
    And the entry e1 is on the report r1
    And the entry e1 holds the reason r2

  @g94 @r94
  Scenario: A report is closed when the last item it waits on is delivered
    Given an item i1
    And the status of the item i1 is `in-batch`
    And a report r1
    And the item i1 refers to the report r1
    And an item i2
    And the report r1 refers to the item i2
    And the status of the item i2 is not `delivered`
    And the status of the item i2 is not `withdrawn`
    And a session s1
    When the session s1 delivers the item i1
    Then the backlog service sets the status of the report r1 to `closed`

  @g95 @r95
  Scenario: A report is closed when the last item it waits on is withdrawn (case 1)
    Given an item i1
    And the status of the item i1 is `idea`
    And a report r1
    And the item i1 refers to the report r1
    And an item i2
    And the report r1 refers to the item i2
    And the status of the item i2 is not `delivered`
    And the status of the item i2 is not `withdrawn`
    And a reason r2
    When the person withdraws the item i1 with the reason r2
    Then the backlog service sets the status of the report r1 to `closed`

  @g95 @r95
  Scenario: A report is closed when the last item it waits on is withdrawn (case 2)
    Given an item i1
    And the status of the item i1 is `shaped`
    And a report r1
    And the item i1 refers to the report r1
    And an item i2
    And the report r1 refers to the item i2
    And the status of the item i2 is not `delivered`
    And the status of the item i2 is not `withdrawn`
    And a reason r2
    When the person withdraws the item i1 with the reason r2
    Then the backlog service sets the status of the report r1 to `closed`

  @g95 @r95
  Scenario: A report is closed when the last item it waits on is withdrawn (case 3)
    Given an item i1
    And the status of the item i1 is `ready`
    And a report r1
    And the item i1 refers to the report r1
    And an item i2
    And the report r1 refers to the item i2
    And the status of the item i2 is not `delivered`
    And the status of the item i2 is not `withdrawn`
    And a reason r2
    When the person withdraws the item i1 with the reason r2
    Then the backlog service sets the status of the report r1 to `closed`

  @g95 @r95
  Scenario: A report is closed when the last item it waits on is withdrawn (case 4)
    Given an item i1
    And the status of the item i1 is `needs-input`
    And a report r1
    And the item i1 refers to the report r1
    And an item i2
    And the report r1 refers to the item i2
    And the status of the item i2 is not `delivered`
    And the status of the item i2 is not `withdrawn`
    And a reason r2
    When the person withdraws the item i1 with the reason r2
    Then the backlog service sets the status of the report r1 to `closed`

  @g96 @r96
  Scenario: A report stays open while another item it refers to is not delivered or withdrawn
    Given an item i1
    And the status of the item i1 is `in-batch`
    And a report r1
    And the item i1 refers to the report r1
    And an item i2
    And the report r1 refers to the item i2
    And the status of the item i2 is not `delivered`
    And the status of the item i2 is not `withdrawn`
    And an item i3
    And the report r1 refers to the item i3
    And the status of the item i3 is not `delivered`
    And the status of the item i3 is not `withdrawn`
    And a session s1
    When the session s1 delivers the item i1
    Then the backlog service does not set the status of the report r1 to `closed`

  @g97 @r97
  Scenario: The reports listed are every open report that no item refers to
    Given a report r1
    And the status of the report r1 is `open`
    And the report r1 refers to no item
    When the person lists the reports
    Then the backlog service returns the report r1

  @g98 @r98
  Scenario: A report answered holds the answer and stays open
    Given a report r1
    And the status of the report r1 is `open`
    And an answer a1
    When the person answers the report r1 with the answer a1
    Then the backlog service keeps the answer a2
    And the report r1 has the answer a2
    And the backlog service does not set the status of the report r1 to `closed`

  @g99 @r99
  Scenario: A report declined holds the reason and is closed
    Given a report r1
    And the status of the report r1 is `open`
    And a reason r2
    When the person declines the report r1 with the reason r2
    Then the backlog service sets the status of the report r1 to `closed`
    And the backlog service keeps the reason r3
    And the report r1 has the reason r3

  @g100 @r100
  Scenario: A report declined as a duplicate names its original
    Given a report r1
    And the status of the report r1 is `open`
    And a reason r2
    And an original o1
    When the person declines the report r1 with the reason r2 and the original o1
    Then the backlog service sets the status of the report r1 to `closed`
    And the report r1 duplicates the original o1
    And the backlog service keeps the report r1

  @g101 @r101
  Scenario: A report taken in as a new item and the item refer to each other
    Given a report r1
    When the person takes in the report r1
    Then the backlog service keeps the item i1
    And the item i1 refers to the report r1
    And the report r1 refers to the item i1
    And the backlog service keeps the report r1

  @g102 @r102
  Scenario: A report taken in to an item with a note and the item refer to each other
    Given a report r1
    And an item i1
    And a shaping note s1
    When the person takes in the report r1 to the item i1 with the shaping note s1
    Then the item i1 refers to the report r1
    And the backlog service keeps the item i1
    And the report r1 refers to the item i1
    And the backlog service keeps the report r1
    And the item i1 has the shaping note s1

  @g105 @r105
  Scenario: A message a session displays is unchanged for an item that does not exist
    Given an item i1
    And the item i1 does not exist
    And a message m1
    And the message m1 mentions the item i1
    And a session s1
    When the session s1 displays the message m1
    Then the backlog service returns the message m1
    And the backlog service does not change the message m1

  @g106 @r106
  Scenario: A message a session displays gives the short title of each item it mentions after its first mention only
    Given an item i1
    And the item i1 exists
    And a first mention f1
    And the item i1 has the first mention f1
    And a message m1
    And the message m1 holds the first mention f1
    And a session s1
    And a short title s2
    And the item i1 has the short title s2
    And the short title s2 follows the first mention f1
    And a short title s3
    And the item i1 has the short title s3
    And the short title s3 follows the first mention f1
    When the session s1 displays the message m1
    Then the backlog service returns the message m1
    And the backlog service returns one short title of the item i1 that follows the first mention f1

  @g107 @r107
  Scenario: A message a session displays gives the number of items and the item id of each item of a batch it mentions, not their titles
    Given an item i1
    And a batch b1
    And the batch b1 holds the item i1
    And a message m1
    And the message m1 mentions the batch b1
    And a session s1
    And an item id i2
    And the item i1 has the item id i2
    And a title t1
    And the item i1 has the title t1
    And an item i3
    And the batch b1 holds the item i3
    And an item i4
    And the batch b1 holds the item i4
    When the session s1 displays the message m1
    Then the backlog service returns the message m1
    And the backlog service returns the item id i2
    And the backlog service does not return the title t1
    And the backlog service returns the number of items in the batch b1

  @g108 @r108
  Scenario: An item's term that violates a rule is named though a term already in the specification violates the rule alike
    Given an item i1
    And the status of the item i1 is `shaped`
    And a term t1
    And the item i1 holds the term t1
    And a rule r1
    And the term t1 violates the rule r1
    And a term t2
    And the term t2 violates the rule r1
    And a module m1
    And the module m1 holds the term t2
    When the person readies the item i1
    Then the backlog service refuses this request
    And the backlog service names the term t2
    And the backlog service names the rule r1

  @g109 @r109
  Scenario: A shaped item whose requirement uses a term of the shared vocabulary that it holds is readied
    Given an item i1
    And the status of the item i1 is `shaped`
    And a term t1
    And this shared vocabulary has the term t1
    And the item i1 holds the term t1
    And a requirement r1
    And the requirement r1 uses the term t1
    And the item i1 holds the requirement r1
    And the item i1 meets this readiness bar
    When the person readies the item i1
    Then the backlog service sets the status of the item i1 to `ready`

  @g110 @r110
  Scenario: An item taken in from another context rated with no urgency takes high urgency (case 1)
    Given an item i1
    And the provenance of the item i1 is `peer`
    And the item i1 has no urgency
    When the person rates the item i1 with the value `high-value` and the size `small`
    Then the backlog service sets the urgency of the item i1 to `high-urgency`
    And the backlog service keeps the item i1

  @g110 @r110
  Scenario: An item taken in from another context rated with no urgency takes high urgency (case 2)
    Given an item i1
    And the provenance of the item i1 is `product`
    And the item i1 has no urgency
    When the person rates the item i1 with the value `high-value` and the size `small`
    Then the backlog service sets the urgency of the item i1 to `high-urgency`
    And the backlog service keeps the item i1

  @g111 @r111
  Scenario: An item taken in from another context and not fully rated ranks ahead of this context's own items (case 1)
    Given an item i2
    And the status of the item i2 is `shaped`
    And an item i1
    And the provenance of the item i1 is `peer`
    And the item i1 has no value
    And an item i3
    And the provenance of the item i3 is `own`
    And an item i4
    And the provenance of the item i4 is `own`
    And an item i5
    And the provenance of the item i5 is `peer`
    When the person lists this backlog
    Then the item i3 follows the item i1
    And the item i4 follows the item i1
    And the item i5 does not follow the item i1
    And the backlog service returns the item i1

  @g111 @r111
  Scenario: An item taken in from another context and not fully rated ranks ahead of this context's own items (case 2)
    Given an item i2
    And the status of the item i2 is `shaped`
    And an item i1
    And the provenance of the item i1 is `peer`
    And the item i1 has no urgency
    And an item i3
    And the provenance of the item i3 is `own`
    And an item i4
    And the provenance of the item i4 is `own`
    And an item i5
    And the provenance of the item i5 is `peer`
    When the person lists this backlog
    Then the item i3 follows the item i1
    And the item i4 follows the item i1
    And the item i5 does not follow the item i1
    And the backlog service returns the item i1

  @g111 @r111
  Scenario: An item taken in from another context and not fully rated ranks ahead of this context's own items (case 3)
    Given an item i2
    And the status of the item i2 is `shaped`
    And an item i1
    And the provenance of the item i1 is `peer`
    And the item i1 has no size
    And an item i3
    And the provenance of the item i3 is `own`
    And an item i4
    And the provenance of the item i4 is `own`
    And an item i5
    And the provenance of the item i5 is `peer`
    When the person lists this backlog
    Then the item i3 follows the item i1
    And the item i4 follows the item i1
    And the item i5 does not follow the item i1
    And the backlog service returns the item i1

  @g111 @r111
  Scenario: An item taken in from another context and not fully rated ranks ahead of this context's own items (case 4)
    Given an item i2
    And the status of the item i2 is `shaped`
    And an item i1
    And the provenance of the item i1 is `product`
    And the item i1 has no value
    And an item i3
    And the provenance of the item i3 is `own`
    And an item i4
    And the provenance of the item i4 is `own`
    And an item i5
    And the provenance of the item i5 is `peer`
    When the person lists this backlog
    Then the item i3 follows the item i1
    And the item i4 follows the item i1
    And the item i5 does not follow the item i1
    And the backlog service returns the item i1

  @g111 @r111
  Scenario: An item taken in from another context and not fully rated ranks ahead of this context's own items (case 5)
    Given an item i2
    And the status of the item i2 is `shaped`
    And an item i1
    And the provenance of the item i1 is `product`
    And the item i1 has no urgency
    And an item i3
    And the provenance of the item i3 is `own`
    And an item i4
    And the provenance of the item i4 is `own`
    And an item i5
    And the provenance of the item i5 is `peer`
    When the person lists this backlog
    Then the item i3 follows the item i1
    And the item i4 follows the item i1
    And the item i5 does not follow the item i1
    And the backlog service returns the item i1

  @g111 @r111
  Scenario: An item taken in from another context and not fully rated ranks ahead of this context's own items (case 6)
    Given an item i2
    And the status of the item i2 is `shaped`
    And an item i1
    And the provenance of the item i1 is `product`
    And the item i1 has no size
    And an item i3
    And the provenance of the item i3 is `own`
    And an item i4
    And the provenance of the item i4 is `own`
    And an item i5
    And the provenance of the item i5 is `peer`
    When the person lists this backlog
    Then the item i3 follows the item i1
    And the item i4 follows the item i1
    And the item i5 does not follow the item i1
    And the backlog service returns the item i1

  @g113 @r113
  Scenario: A message a session displays gives the group title of each requirement it mentions
    Given a requirement r2
    And a requirement group r1
    And the requirement group r1 has the requirement r2
    And a message m1
    And the message m1 mentions the requirement r2
    And a session s1
    And a group title g1
    And the requirement group r1 has the group title g1
    When the session s1 displays the message m1
    Then the backlog service returns the message m1
    And the backlog service returns the group title g1

  @g114 @r114
  Scenario: A session that starts is told every context request not delivered, refused or withdrawn with its title
    Given a context request c1
    And the status of the context request c1 is not `delivered`
    And the status of the context request c1 is not `refused`
    And the status of the context request c1 is not `withdrawn`
    And a session s1
    And a title t1
    And the context request c1 has the title t1
    And a title t2
    And the context request c1 has the title t2
    And a title t3
    And the context request c1 does not have the title t3
    When the session s1 starts
    Then the backlog service notifies the session s1 of the context request c1
    And the backlog service notifies the session s1 of the title t1
    And the backlog service notifies the session s1 of the title t2
    And the backlog service does not notify the session s1 of the title t3

  @g116 @r116
  Scenario: A message a session displays gives the short title of each context request it mentions after its first mention only
    Given a context request c1
    And the context request c1 exists
    And a first mention f1
    And the context request c1 has the first mention f1
    And a message m1
    And the message m1 holds the first mention f1
    And a session s1
    And a short title s2
    And the context request c1 has the short title s2
    And the short title s2 follows the first mention f1
    And a short title s3
    And the context request c1 has the short title s3
    And the short title s3 follows the first mention f1
    When the session s1 displays the message m1
    Then the backlog service returns the message m1
    And the backlog service returns one short title of the context request c1 that follows the first mention f1

  @g117 @r117
  Scenario: No idea is noted while this repository has no git identity
    Given this git identity does not exist
    And an idea i1
    When the person notes the idea i1
    Then the backlog service refuses this request
    And the backlog service names this git identity

  @g118 @r118
  Scenario: A message a session displays keeps each code block it holds as written, with no title added
    Given a code block c1
    And a message m1
    And the message m1 holds the code block c1
    And a session s1
    When the session s1 displays the message m1
    Then the backlog service returns the message m1
    And the backlog service does not change the code block c1

  @g119 @r119
  Scenario: A message a session displays keeps each code span it holds as written, with no title added
    Given a code span c1
    And a message m1
    And the message m1 holds the code span c1
    And a session s1
    When the session s1 displays the message m1
    Then the backlog service returns the message m1
    And the backlog service does not change the code span c1

  @g120 @r120
  Scenario: An idea is kept while the shared store rejects a change, naming the store's rejection
    Given the availability of this shared store is `rejecting`
    And an idea i1
    When the person notes the idea i1
    Then the backlog service keeps the item i2
    And the status of the item i2 is `idea`
    And the backlog service names this shared store
    And the backlog service names the rejection r1
    And this shared store has the rejection r1
    And the backlog service completes this request

  @g121 @r121
  Scenario: An idea kept while the shared store holds a change this repository lacks names pull first
    Given the availability of this shared store is `rejecting`
    And a kept change k1
    And this repository does not hold the kept change k1
    And this shared store holds the kept change k1
    And an idea i1
    When the person notes the idea i1
    Then the backlog service keeps the item i2
    And the status of the item i2 is `idea`
    And the backlog service names this shared store
    And the backlog service names the rejection r1
    And this shared store has the rejection r1
    And the backlog service names `pull first`
    And the backlog service completes this request

  @g122 @r122
  Scenario: An open item placed in a capability belongs to it (case 1)
    Given a capability c1
    And the capability c1 exists
    And an item i1
    And the status of the item i1 is `idea`
    When the person places the item i1 in the capability c1
    Then the item i1 belongs to the capability c1
    And the backlog service keeps the item i1

  @g122 @r122
  Scenario: An open item placed in a capability belongs to it (case 2)
    Given a capability c1
    And the capability c1 exists
    And an item i1
    And the status of the item i1 is `shaped`
    When the person places the item i1 in the capability c1
    Then the item i1 belongs to the capability c1
    And the backlog service keeps the item i1

  @g122 @r122
  Scenario: An open item placed in a capability belongs to it (case 3)
    Given a capability c1
    And the capability c1 exists
    And an item i1
    And the status of the item i1 is `ready`
    When the person places the item i1 in the capability c1
    Then the item i1 belongs to the capability c1
    And the backlog service keeps the item i1

  @g122 @r122
  Scenario: An open item placed in a capability belongs to it (case 4)
    Given a capability c1
    And the capability c1 exists
    And an item i1
    And the status of the item i1 is `in-batch`
    When the person places the item i1 in the capability c1
    Then the item i1 belongs to the capability c1
    And the backlog service keeps the item i1

  @g122 @r122
  Scenario: An open item placed in a capability belongs to it (case 5)
    Given a capability c1
    And the capability c1 exists
    And an item i1
    And the status of the item i1 is `needs-input`
    When the person places the item i1 in the capability c1
    Then the item i1 belongs to the capability c1
    And the backlog service keeps the item i1

  @g123 @r123
  Scenario: An item is not placed in a capability that does not exist
    Given a capability c1
    And the capability c1 does not exist
    And an item i1
    When the person places the item i1 in the capability c1
    Then the backlog service refuses this request
    And the backlog service names the capability c1

  @g124 @r124
  Scenario: A closed item is not placed in a capability (case 1)
    Given an item i1
    And the status of the item i1 is `delivered`
    And a capability c1
    When the person places the item i1 in the capability c1
    Then the backlog service refuses this request
    And the backlog service names the item i1

  @g124 @r124
  Scenario: A closed item is not placed in a capability (case 2)
    Given an item i1
    And the status of the item i1 is `refused`
    And a capability c1
    When the person places the item i1 in the capability c1
    Then the backlog service refuses this request
    And the backlog service names the item i1

  @g124 @r124
  Scenario: A closed item is not placed in a capability (case 3)
    Given an item i1
    And the status of the item i1 is `withdrawn`
    And a capability c1
    When the person places the item i1 in the capability c1
    Then the backlog service refuses this request
    And the backlog service names the item i1

  @g125 @r125
  Scenario: The backlog gives the capability each item belongs to
    Given an item i1
    And a capability c1
    And the item i1 belongs to the capability c1
    When the person lists this backlog
    Then the backlog service returns the item i1
    And the item i1 belongs to the capability c1
    And the backlog service returns the capability c1

  @g126 @r126
  Scenario: An item shown gives the capability it belongs to
    Given an item i1
    And a capability c1
    And the item i1 belongs to the capability c1
    When the person shows the item i1
    Then the item i1 belongs to the capability c1
    And the backlog service returns the capability c1

  @g128 @r128
  Scenario: A new item's id has a number above every item id of the backlog, of either form, so no number is taken twice
    Given an item id i2
    And an item i1
    And the item i1 has the item id i2
    And an idea i3
    And an item i4
    And an item id i5
    And an item id i6
    When the person notes the idea i3
    Then the item i1 has the item id i6
    And the item id i5 exceeds the item id i6
    And the backlog service keeps the item i4
    And the item i4 has the item id i5

  @g129 @r129
  Scenario: An item whose id takes the item id form is shown
    Given an item id i2
    And the item id i2 conforms to the item id form
    And an item i1
    And the item i1 has the item id i2
    When the person shows the item i1
    Then the backlog service returns the item i1

  @g130 @r130
  Scenario: After an item of the earlier id form, b<n>, a new item takes the item id form, i<n>, and the earlier item keeps its id
    Given an item id i2
    And the item id i2 conforms to the earlier item id form
    And an item i1
    And the item i1 has the item id i2
    And an idea i3
    And an item i4
    And an item id i5
    When the person notes the idea i3
    Then the backlog service keeps the item i4
    And the backlog service does not change the item id i5
    And the item i4 has the item id i5
    And the item id i5 conforms to the item id form

  @g131 @r131
  Scenario: A readied item's group that acts on a node of an operation's graph and joins no operation is refused, naming the group and the graph declaration
    Given an item i1
    And the status of the item i1 is `shaped`
    And a requirement group r1
    And the item i1 holds the requirement group r1
    And the requirement group r1 joins no operation
    And a requirement r2
    And the requirement group r1 has the requirement r2
    And an operation o1
    And the requirement r2 requests the operation o1
    And a replied operation r3
    And the requirement r2 has the replied operation r3
    And a requirement r4
    And the requirement r4 requests the replied operation r3
    And a graph declaration g1
    And the graph declaration g1 holds the requirement r4
    When the person readies the item i1
    Then the backlog service refuses this request
    And the backlog service names the requirement group r1
    And the backlog service names the graph declaration g1

  @g132 @r132
  Scenario: A readied item's group that reaches an outcome of an operation's graph and joins no operation is refused, naming the group and the graph declaration
    Given an item i1
    And the status of the item i1 is `shaped`
    And a requirement group r1
    And the item i1 holds the requirement group r1
    And the requirement group r1 joins no operation
    And a requirement r2
    And the requirement group r1 has the requirement r2
    And a graph declaration g1
    And an operation o2
    And the operation o2 has the graph declaration g1
    And an operation outcome o1
    And the operation o2 has the operation outcome o1
    And the requirement r2 reaches the operation outcome o1
    When the person readies the item i1
    Then the backlog service refuses this request
    And the backlog service names the requirement group r1
    And the backlog service names the graph declaration g1

  @g135 @r135
  Scenario: A readied item's line that an If line takes precedence over is named with every If line over it (case 1)
    Given an item i1
    And the status of the item i1 is `shaped`
    And the item i1 meets this readiness bar
    And a requirement r1
    And a requirement r2
    And the requirement r1 overrides the requirement r2
    And the item i1 holds the requirement r2
    And a requirement r3
    And the requirement r3 overrides the requirement r2
    And a requirement r4
    And the requirement r4 overrides the requirement r2
    And a requirement r5
    And the requirement r5 does not override the requirement r2
    When the person readies the item i1
    Then the backlog service names the requirement r2
    And the backlog service names the requirement r3
    And the backlog service names the requirement r4
    And the backlog service does not name the requirement r5
    And the backlog service completes this request

  @g135 @r135
  Scenario: A readied item's line that an If line takes precedence over is named with every If line over it (case 2)
    Given an item i1
    And the status of the item i1 is `ready`
    And the item i1 meets this readiness bar
    And a requirement r1
    And a requirement r2
    And the requirement r1 overrides the requirement r2
    And the item i1 holds the requirement r2
    And a requirement r3
    And the requirement r3 overrides the requirement r2
    And a requirement r4
    And the requirement r4 overrides the requirement r2
    And a requirement r5
    And the requirement r5 does not override the requirement r2
    When the person readies the item i1
    Then the backlog service names the requirement r2
    And the backlog service names the requirement r3
    And the backlog service names the requirement r4
    And the backlog service does not name the requirement r5
    And the backlog service completes this request

  @g136 @r136
  Scenario: A line that an If line of a readied item takes precedence over is named with every If line of the item over it (case 1)
    Given an item i1
    And the status of the item i1 is `shaped`
    And the item i1 meets this readiness bar
    And a requirement r1
    And the item i1 holds the requirement r1
    And a requirement r2
    And the requirement r1 overrides the requirement r2
    And a requirement r3
    And the item i1 holds the requirement r3
    And the requirement r3 overrides the requirement r2
    And a requirement r4
    And the item i1 holds the requirement r4
    And the requirement r4 overrides the requirement r2
    And a requirement r5
    And the item i1 holds the requirement r5
    And the requirement r5 does not override the requirement r2
    When the person readies the item i1
    Then the backlog service names the requirement r2
    And the backlog service names the requirement r3
    And the backlog service names the requirement r4
    And the backlog service does not name the requirement r5
    And the backlog service completes this request

  @g136 @r136
  Scenario: A line that an If line of a readied item takes precedence over is named with every If line of the item over it (case 2)
    Given an item i1
    And the status of the item i1 is `ready`
    And the item i1 meets this readiness bar
    And a requirement r1
    And the item i1 holds the requirement r1
    And a requirement r2
    And the requirement r1 overrides the requirement r2
    And a requirement r3
    And the item i1 holds the requirement r3
    And the requirement r3 overrides the requirement r2
    And a requirement r4
    And the item i1 holds the requirement r4
    And the requirement r4 overrides the requirement r2
    And a requirement r5
    And the item i1 holds the requirement r5
    And the requirement r5 does not override the requirement r2
    When the person readies the item i1
    Then the backlog service names the requirement r2
    And the backlog service names the requirement r3
    And the backlog service names the requirement r4
    And the backlog service does not name the requirement r5
    And the backlog service completes this request

  @g137 @r137
  Scenario: An item whose line could never apply, since an If line over it holds in its every state, is refused, naming both lines (case 1)
    Given an item i1
    And the status of the item i1 is `shaped`
    And a requirement r1
    And a requirement r2
    And the requirement r1 covers the requirement r2
    And the item i1 holds the requirement r2
    And a requirement r3
    And the requirement r3 covers the requirement r2
    And a requirement r4
    And the requirement r4 covers the requirement r2
    And a requirement r5
    And the requirement r5 does not cover the requirement r2
    When the person readies the item i1
    Then the backlog service refuses this request
    And the backlog service names the requirement r2
    And the backlog service names the requirement r3
    And the backlog service names the requirement r4
    And the backlog service does not name the requirement r5

  @g137 @r137
  Scenario: An item whose line could never apply, since an If line over it holds in its every state, is refused, naming both lines (case 2)
    Given an item i1
    And the status of the item i1 is `ready`
    And a requirement r1
    And a requirement r2
    And the requirement r1 covers the requirement r2
    And the item i1 holds the requirement r2
    And a requirement r3
    And the requirement r3 covers the requirement r2
    And a requirement r4
    And the requirement r4 covers the requirement r2
    And a requirement r5
    And the requirement r5 does not cover the requirement r2
    When the person readies the item i1
    Then the backlog service refuses this request
    And the backlog service names the requirement r2
    And the backlog service names the requirement r3
    And the backlog service names the requirement r4
    And the backlog service does not name the requirement r5

  @g138 @r138
  Scenario: An item whose If line holds in every state of a line it takes precedence over, so that line could never apply, is refused, naming both lines (case 1)
    Given an item i1
    And the status of the item i1 is `shaped`
    And a requirement r1
    And the item i1 holds the requirement r1
    And a requirement r2
    And the requirement r1 covers the requirement r2
    And a requirement r3
    And the item i1 holds the requirement r3
    And the requirement r3 covers the requirement r2
    And a requirement r4
    And the item i1 holds the requirement r4
    And the requirement r4 covers the requirement r2
    And a requirement r5
    And the item i1 holds the requirement r5
    And the requirement r5 does not cover the requirement r2
    When the person readies the item i1
    Then the backlog service refuses this request
    And the backlog service names the requirement r2
    And the backlog service names the requirement r3
    And the backlog service names the requirement r4
    And the backlog service does not name the requirement r5

  @g138 @r138
  Scenario: An item whose If line holds in every state of a line it takes precedence over, so that line could never apply, is refused, naming both lines (case 2)
    Given an item i1
    And the status of the item i1 is `ready`
    And a requirement r1
    And the item i1 holds the requirement r1
    And a requirement r2
    And the requirement r1 covers the requirement r2
    And a requirement r3
    And the item i1 holds the requirement r3
    And the requirement r3 covers the requirement r2
    And a requirement r4
    And the item i1 holds the requirement r4
    And the requirement r4 covers the requirement r2
    And a requirement r5
    And the item i1 holds the requirement r5
    And the requirement r5 does not cover the requirement r2
    When the person readies the item i1
    Then the backlog service refuses this request
    And the backlog service names the requirement r2
    And the backlog service names the requirement r3
    And the backlog service names the requirement r4
    And the backlog service does not name the requirement r5

  @g139 @r139
  Scenario: An item placed under a product feature moves it forward
    Given an item i1
    And a product feature p1
    When the person places the item i1 under the product feature p1
    Then the item i1 moves forward the product feature p1
    And the backlog service keeps the item i1
    And the backlog service completes this request

  @g140 @r140
  Scenario: An item placed under a product feature the product does not hold is refused
    Given a product feature p1
    And this product does not hold the product feature p1
    And an item i1
    When the person places the item i1 under the product feature p1
    Then the backlog service refuses this request
    And the backlog service names the product feature p1

  @g141 @r141
  Scenario: An item placed under a second product feature moves only that one forward
    Given an item i1
    And a product feature p1
    And the item i1 moves forward the product feature p1
    And a product feature p2
    When the person places the item i1 under the product feature p2
    Then the item i1 moves forward the product feature p2
    And the backlog service keeps the item i1
    And the backlog service completes this request

  @g142 @r142
  Scenario: The backlog gives each item not yet delivered under its epic and the product feature it moves forward
    Given an item i1
    And the status of the item i1 is not `delivered`
    And an epic e1
    And the epic e1 holds the item i1
    And a product feature p1
    And the item i1 moves forward the product feature p1
    When the person lists this backlog
    Then the backlog service returns the item i1
    And the epic e1 holds the item i1
    And the backlog service returns the epic e1
    And the item i1 moves forward the product feature p1
    And the backlog service returns the product feature p1

  @g143 @r143
  Scenario: The backlog gives an item not yet delivered that moves no product feature forward under its epic alone
    Given an item i1
    And the status of the item i1 is not `delivered`
    And an epic e1
    And the epic e1 holds the item i1
    And the item i1 moves forward no product feature
    When the person lists this backlog
    Then the backlog service returns the item i1
    And the epic e1 holds the item i1
    And the backlog service returns the epic e1

  @g144 @r144
  Scenario: A session that starts is told every shaped or ready item within the names limit (case 1)
    Given an item i1
    And the status of the item i1 is `shaped`
    And the item i1 does not overflow the names limit
    And a session s1
    And a title t1
    And the item i1 has the title t1
    And a title t2
    And the item i1 has the title t2
    And a title t3
    And the item i1 does not have the title t3
    When the session s1 starts
    Then the backlog service notifies the session s1 of the item i1
    And the backlog service notifies the session s1 of the title t1
    And the backlog service notifies the session s1 of the title t2
    And the backlog service does not notify the session s1 of the title t3

  @g144 @r144
  Scenario: A session that starts is told every shaped or ready item within the names limit (case 2)
    Given an item i1
    And the status of the item i1 is `ready`
    And the item i1 does not overflow the names limit
    And a session s1
    And a title t1
    And the item i1 has the title t1
    And a title t2
    And the item i1 has the title t2
    And a title t3
    And the item i1 does not have the title t3
    When the session s1 starts
    Then the backlog service notifies the session s1 of the item i1
    And the backlog service notifies the session s1 of the title t1
    And the backlog service notifies the session s1 of the title t2
    And the backlog service does not notify the session s1 of the title t3

  @g144 @r144
  Scenario: A session that starts is told every shaped or ready item within the names limit (case 3)
    Given an item i1
    And the status of the item i1 is `needs-input`
    And the item i1 does not overflow the names limit
    And a session s1
    And a title t1
    And the item i1 has the title t1
    And a title t2
    And the item i1 has the title t2
    And a title t3
    And the item i1 does not have the title t3
    When the session s1 starts
    Then the backlog service notifies the session s1 of the item i1
    And the backlog service notifies the session s1 of the title t1
    And the backlog service notifies the session s1 of the title t2
    And the backlog service does not notify the session s1 of the title t3

  @g145 @r145
  Scenario: A session that starts is told the names listing in place of a shaped or ready item past the names limit (case 1)
    Given an item i1
    And the status of the item i1 is `shaped`
    And the item i1 overflows the names limit
    And a session s1
    When the session s1 starts
    Then the backlog service does not notify the session s1 of the item i1
    And the backlog service notifies the session s1 of the names listing

  @g145 @r145
  Scenario: A session that starts is told the names listing in place of a shaped or ready item past the names limit (case 2)
    Given an item i1
    And the status of the item i1 is `ready`
    And the item i1 overflows the names limit
    And a session s1
    When the session s1 starts
    Then the backlog service does not notify the session s1 of the item i1
    And the backlog service notifies the session s1 of the names listing

  @g145 @r145
  Scenario: A session that starts is told the names listing in place of a shaped or ready item past the names limit (case 3)
    Given an item i1
    And the status of the item i1 is `needs-input`
    And the item i1 overflows the names limit
    And a session s1
    When the session s1 starts
    Then the backlog service does not notify the session s1 of the item i1
    And the backlog service notifies the session s1 of the names listing

  @g146 @r146
  Scenario: A session that starts is told the names listing in place of an idea, an item in a batch or an item that needs input (case 1)
    Given an item i1
    And the status of the item i1 is `idea`
    And a session s1
    When the session s1 starts
    Then the backlog service does not notify the session s1 of the item i1
    And the backlog service notifies the session s1 of the names listing

  @g146 @r146
  Scenario: A session that starts is told the names listing in place of an idea, an item in a batch or an item that needs input (case 2)
    Given an item i1
    And the status of the item i1 is `in-batch`
    And a session s1
    When the session s1 starts
    Then the backlog service does not notify the session s1 of the item i1
    And the backlog service notifies the session s1 of the names listing

  @g147 @r147
  Scenario: An item described with a plain title and a benefit keeps both
    Given an item i1
    And a plain title p1
    And a benefit b1
    When the person describes the item i1 with the plain title p1 and the benefit b1
    Then the backlog service keeps the plain title p2
    And the item i1 has the plain title p2
    And the backlog service keeps the benefit b2
    And the item i1 has the benefit b2

  @g148 @r148
  Scenario: An item described with a plain title over the plain title limit is refused
    Given a plain title p1
    And the plain title p1 exceeds the plain title limit
    And an item i1
    When the person describes the item i1 with the plain title p1
    Then the backlog service refuses this request
    And the backlog service names the plain title p1
    And the backlog service names the plain title limit

  @g149 @r149
  Scenario: An item shown gives its plain title and its benefit
    Given a plain title p1
    And an item i1
    And the item i1 has the plain title p1
    And a benefit b1
    And the item i1 has the benefit b1
    And a plain title p2
    And the item i1 has the plain title p2
    And a benefit b2
    And the item i1 has the benefit b2
    When the person shows the item i1
    Then the backlog service returns the plain title p2
    And the backlog service returns the benefit b2

  @g150 @r150
  Scenario: An item given the go-ahead has its go-ahead granted
    Given an item i1
    When the person gives the go-ahead to the item i1
    Then the backlog service sets the go-ahead of the item i1 to `granted`
    And the backlog service completes this request

  @g151 @r151
  Scenario: An item whose go-ahead is withdrawn has its go-ahead withheld
    Given an item i1
    And the go-ahead of the item i1 is `granted`
    When the person withdraws the go-ahead of the item i1
    Then the backlog service sets the go-ahead of the item i1 to `withheld`
    And the backlog service completes this request

  @g152 @r152
  Scenario: An item split from an item that moves forward a product feature moves it forward too (case 1)
    Given an item i1
    And the status of the item i1 is `idea`
    And a requirement r1
    And the item i1 holds the requirement r1
    And a product feature p1
    And the item i1 moves forward the product feature p1
    And an item i2
    When the person splits the item i1 with the requirement r1
    Then the backlog service keeps the item i2
    And the item i2 moves forward the product feature p1

  @g152 @r152
  Scenario: An item split from an item that moves forward a product feature moves it forward too (case 2)
    Given an item i1
    And the status of the item i1 is `shaped`
    And a requirement r1
    And the item i1 holds the requirement r1
    And a product feature p1
    And the item i1 moves forward the product feature p1
    And an item i2
    When the person splits the item i1 with the requirement r1
    Then the backlog service keeps the item i2
    And the item i2 moves forward the product feature p1

  @g153 @r153
  Scenario: Only an idea is refined
    Given an item i1
    And the status of the item i1 is not `idea`
    And a session s1
    When the session s1 refines the item i1
    Then the backlog service refuses this request
    And the backlog service names the item i1

  @g154 @r154
  Scenario: An idea is not refined without a note
    Given an item i1
    And the status of the item i1 is `idea`
    And a session s1
    When the session s1 refines the item i1 without a note
    Then the backlog service refuses this request
    And the backlog service names the note

  @g155 @r155
  Scenario: A refined or shaped item sent back with a question becomes an idea that keeps the question (case 1)
    Given an item i1
    And the status of the item i1 is `refined`
    And a session s1
    And a question q1
    When the session s1 sends back the item i1 with the question q1
    Then the backlog service sets the status of the item i1 to `idea`
    And the question q1 is on the item i1
    And the backlog service keeps the question q1

  @g155 @r155
  Scenario: A refined or shaped item sent back with a question becomes an idea that keeps the question (case 2)
    Given an item i1
    And the status of the item i1 is `shaped`
    And a session s1
    And a question q1
    When the session s1 sends back the item i1 with the question q1
    Then the backlog service sets the status of the item i1 to `idea`
    And the question q1 is on the item i1
    And the backlog service keeps the question q1

  @g156 @r156
  Scenario: Only a refined or shaped item is sent back
    Given an item i1
    And the status of the item i1 is not `refined`
    And the status of the item i1 is not `shaped`
    And a session s1
    When the session s1 sends back the item i1
    Then the backlog service refuses this request
    And the backlog service names the item i1

  @g157 @r157
  Scenario: An idea, a refined item or a shaped item declined becomes refused (case 1)
    Given an item i1
    And the status of the item i1 is `idea`
    When the person declines the item i1
    Then the backlog service sets the status of the item i1 to `refused`

  @g157 @r157
  Scenario: An idea, a refined item or a shaped item declined becomes refused (case 2)
    Given an item i1
    And the status of the item i1 is `refined`
    When the person declines the item i1
    Then the backlog service sets the status of the item i1 to `refused`

  @g157 @r157
  Scenario: An idea, a refined item or a shaped item declined becomes refused (case 3)
    Given an item i1
    And the status of the item i1 is `shaped`
    When the person declines the item i1
    Then the backlog service sets the status of the item i1 to `refused`

  @g158 @r158
  Scenario: A note on an open item, a refined one among them, is kept (case 1)
    Given an item i1
    And the status of the item i1 is `idea`
    When the person annotates the item i1 with a note
    Then the backlog service keeps the item i1

  @g158 @r158
  Scenario: A note on an open item, a refined one among them, is kept (case 2)
    Given an item i1
    And the status of the item i1 is `refined`
    When the person annotates the item i1 with a note
    Then the backlog service keeps the item i1

  @g158 @r158
  Scenario: A note on an open item, a refined one among them, is kept (case 3)
    Given an item i1
    And the status of the item i1 is `shaped`
    When the person annotates the item i1 with a note
    Then the backlog service keeps the item i1

  @g158 @r158
  Scenario: A note on an open item, a refined one among them, is kept (case 4)
    Given an item i1
    And the status of the item i1 is `ready`
    When the person annotates the item i1 with a note
    Then the backlog service keeps the item i1

  @g158 @r158
  Scenario: A note on an open item, a refined one among them, is kept (case 5)
    Given an item i1
    And the status of the item i1 is `needs-input`
    When the person annotates the item i1 with a note
    Then the backlog service keeps the item i1

  @g159 @r159
  Scenario: An open item withdrawn, a refined one among them, becomes withdrawn (case 1)
    Given an item i1
    And the status of the item i1 is `idea`
    And a reason r1
    When the person withdraws the item i1 with the reason r1
    Then the backlog service sets the status of the item i1 to `withdrawn`
    And the backlog service keeps the item i1

  @g159 @r159
  Scenario: An open item withdrawn, a refined one among them, becomes withdrawn (case 2)
    Given an item i1
    And the status of the item i1 is `refined`
    And a reason r1
    When the person withdraws the item i1 with the reason r1
    Then the backlog service sets the status of the item i1 to `withdrawn`
    And the backlog service keeps the item i1

  @g159 @r159
  Scenario: An open item withdrawn, a refined one among them, becomes withdrawn (case 3)
    Given an item i1
    And the status of the item i1 is `shaped`
    And a reason r1
    When the person withdraws the item i1 with the reason r1
    Then the backlog service sets the status of the item i1 to `withdrawn`
    And the backlog service keeps the item i1

  @g159 @r159
  Scenario: An open item withdrawn, a refined one among them, becomes withdrawn (case 4)
    Given an item i1
    And the status of the item i1 is `ready`
    And a reason r1
    When the person withdraws the item i1 with the reason r1
    Then the backlog service sets the status of the item i1 to `withdrawn`
    And the backlog service keeps the item i1

  @g159 @r159
  Scenario: An open item withdrawn, a refined one among them, becomes withdrawn (case 5)
    Given an item i1
    And the status of the item i1 is `needs-input`
    And a reason r1
    When the person withdraws the item i1 with the reason r1
    Then the backlog service sets the status of the item i1 to `withdrawn`
    And the backlog service keeps the item i1

  @g160 @r160
  Scenario: An open item merged into a successor, a refined one among them, becomes withdrawn (case 1)
    Given a successor s1
    And the successor s1 exists
    And an item i1
    And the status of the item i1 is `idea`
    And a reason r1
    When the person merges the item i1 with the successor s1 and the reason r1
    Then the backlog service sets the status of the item i1 to `withdrawn`
    And the backlog service keeps the item i1

  @g160 @r160
  Scenario: An open item merged into a successor, a refined one among them, becomes withdrawn (case 2)
    Given a successor s1
    And the successor s1 exists
    And an item i1
    And the status of the item i1 is `refined`
    And a reason r1
    When the person merges the item i1 with the successor s1 and the reason r1
    Then the backlog service sets the status of the item i1 to `withdrawn`
    And the backlog service keeps the item i1

  @g160 @r160
  Scenario: An open item merged into a successor, a refined one among them, becomes withdrawn (case 3)
    Given a successor s1
    And the successor s1 exists
    And an item i1
    And the status of the item i1 is `shaped`
    And a reason r1
    When the person merges the item i1 with the successor s1 and the reason r1
    Then the backlog service sets the status of the item i1 to `withdrawn`
    And the backlog service keeps the item i1

  @g160 @r160
  Scenario: An open item merged into a successor, a refined one among them, becomes withdrawn (case 4)
    Given a successor s1
    And the successor s1 exists
    And an item i1
    And the status of the item i1 is `ready`
    And a reason r1
    When the person merges the item i1 with the successor s1 and the reason r1
    Then the backlog service sets the status of the item i1 to `withdrawn`
    And the backlog service keeps the item i1

  @g160 @r160
  Scenario: An open item merged into a successor, a refined one among them, becomes withdrawn (case 5)
    Given a successor s1
    And the successor s1 exists
    And an item i1
    And the status of the item i1 is `needs-input`
    And a reason r1
    When the person merges the item i1 with the successor s1 and the reason r1
    Then the backlog service sets the status of the item i1 to `withdrawn`
    And the backlog service keeps the item i1

  @g161 @r161
  Scenario: An open item retitled, a refined one among them, keeps the new title (case 1)
    Given an item i1
    And the status of the item i1 is `idea`
    And a title t1
    When the person retitles the item i1 with the title t1
    Then the backlog service keeps the item i1
    And the backlog service keeps the title t2
    And the item i1 has the title t2

  @g161 @r161
  Scenario: An open item retitled, a refined one among them, keeps the new title (case 2)
    Given an item i1
    And the status of the item i1 is `refined`
    And a title t1
    When the person retitles the item i1 with the title t1
    Then the backlog service keeps the item i1
    And the backlog service keeps the title t2
    And the item i1 has the title t2

  @g161 @r161
  Scenario: An open item retitled, a refined one among them, keeps the new title (case 3)
    Given an item i1
    And the status of the item i1 is `shaped`
    And a title t1
    When the person retitles the item i1 with the title t1
    Then the backlog service keeps the item i1
    And the backlog service keeps the title t2
    And the item i1 has the title t2

  @g161 @r161
  Scenario: An open item retitled, a refined one among them, keeps the new title (case 4)
    Given an item i1
    And the status of the item i1 is `ready`
    And a title t1
    When the person retitles the item i1 with the title t1
    Then the backlog service keeps the item i1
    And the backlog service keeps the title t2
    And the item i1 has the title t2

  @g161 @r161
  Scenario: An open item retitled, a refined one among them, keeps the new title (case 5)
    Given an item i1
    And the status of the item i1 is `in-batch`
    And a title t1
    When the person retitles the item i1 with the title t1
    Then the backlog service keeps the item i1
    And the backlog service keeps the title t2
    And the item i1 has the title t2

  @g161 @r161
  Scenario: An open item retitled, a refined one among them, keeps the new title (case 6)
    Given an item i1
    And the status of the item i1 is `needs-input`
    And a title t1
    When the person retitles the item i1 with the title t1
    Then the backlog service keeps the item i1
    And the backlog service keeps the title t2
    And the item i1 has the title t2

  @g162 @r162
  Scenario: A refined item shaped that refers to a report keeps an entry on the report
    Given an item i1
    And a report r1
    And the item i1 refers to the report r1
    And the status of the item i1 is `refined`
    And a session s1
    When the session s1 shapes the item i1
    Then the backlog service keeps the entry e1
    And the entry e1 is on the report r1

  @g163 @r163
  Scenario: A refined item shaped becomes shaped
    Given an item i1
    And the status of the item i1 is `refined`
    And a session s1
    When the session s1 shapes the item i1
    Then the backlog service sets the status of the item i1 to `shaped`

  @g164 @r164
  Scenario: Only a refined item is shaped
    Given an item i1
    And the status of the item i1 is not `refined`
    And a session s1
    When the session s1 shapes the item i1
    Then the backlog service refuses this request
    And the backlog service names the item i1

  @g165 @r165
  Scenario: An idea refined with a note becomes refined
    Given an item i1
    And the status of the item i1 is `idea`
    And a session s1
    When the session s1 refines the item i1 with a note
    Then the backlog service sets the status of the item i1 to `refined`
    And the backlog service keeps the item i1

  @g166 @r166
  Scenario: A shaped item whose only line is an upstream entry is readied
    Given an item i1
    And the status of the item i1 is `shaped`
    And an upstream entry u1
    And the item i1 holds the upstream entry u1
    And the item i1 holds no requirement
    And the item i1 meets this readiness bar
    When the person readies the item i1
    Then the backlog service sets the status of the item i1 to `ready`

  @g167 @r167
  Scenario: An item whose model line adds an operation it neither exposes nor withholds is not readied, in a bounded context with a command line
    Given an item i1
    And the status of the item i1 is `shaped`
    And the cli of this bounded context is `present`
    And a model line m1
    And an operation o1
    And the model line m1 specifies the operation o1
    And the item i1 holds the model line m1
    And this domain model does not hold the operation o1
    And the item i1 holds no operation table of the operation o1
    And the item i1 does not hold the operation o1
    When the person readies the item i1
    Then the backlog service refuses this request
    And the backlog service names the operation o1

  @g168 @r168
  Scenario: In a bounded context with no command line, an item whose model line adds an operation is readied with no table and no withholding
    Given an item i1
    And the status of the item i1 is `shaped`
    And the item i1 meets this readiness bar
    And the cli of this bounded context is `absent`
    And a model line m1
    And an operation o1
    And the model line m1 specifies the operation o1
    And the item i1 holds the model line m1
    And this domain model does not hold the operation o1
    And the item i1 holds no operation table of the operation o1
    When the person readies the item i1
    Then the backlog service sets the status of the item i1 to `ready`

  @g169 @r169
  Scenario: A shaped item readied while another request changes it keeps that change
    Given an item i1
    And the status of the item i1 is `shaped`
    And the item i1 meets this readiness bar
    And an intervening change i2
    And the intervening change i2 touches the item i1
    When the person readies the item i1
    Then the backlog service sets the status of the item i1 to `ready`
    And the backlog service keeps the intervening change i2

  @g170 @r170
  Scenario: A ready item readied again while another request changes it keeps that change
    Given an item i1
    And the status of the item i1 is `ready`
    And the item i1 meets this readiness bar
    And an intervening change i2
    And the intervening change i2 touches the item i1
    When the person readies the item i1
    Then the backlog service completes this request
    And the backlog service keeps the intervening change i2

  @g171 @r171
  Scenario: An item that exposes an operation neither its model lines nor the domain model hold is not readied
    Given an item i1
    And the status of the item i1 is `shaped`
    And an operation table o1
    And an operation o2
    And the operation o2 has the operation table o1
    And the item i1 holds the operation table o1
    And this domain model does not hold the operation o2
    And no model line in the item i1 specifies the operation o2
    When the person readies the item i1
    Then the backlog service refuses this request
    And the backlog service names the operation o2

  @g172 @r172
  Scenario: An item that withholds an operation neither its model lines nor the domain model hold is not readied
    Given an item i1
    And the status of the item i1 is `shaped`
    And an operation o1
    And the item i1 holds the operation o1
    And this domain model does not hold the operation o1
    And no model line in the item i1 specifies the operation o1
    When the person readies the item i1
    Then the backlog service refuses this request
    And the backlog service names the operation o1

  @g173 @r173
  Scenario: An item a group of which has no scenario is not readied, naming the requirement and its construct
    Given an item i1
    And the status of the item i1 is `shaped`
    And a requirement group r1
    And the item i1 holds the requirement group r1
    And the requirement group r1 has no scenario
    And a requirement r2
    And the requirement group r1 has the requirement r2
    And a construct c1
    And the requirement r2 uses the construct c1
    When the person readies the item i1
    Then the backlog service refuses this request
    And the backlog service names the requirement r2
    And the backlog service names the construct c1
    And the backlog service names `v_s3`
