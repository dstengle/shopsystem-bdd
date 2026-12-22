# generated from spec/capabilities/items.md by features generate; do not edit
Feature: Items
  Narrator: the person

  @r1
  Scenario: A shaped item that meets the readiness bar is readied
    Given an item i1
    And the status of the item i1 is `shaped`
    And the item i1 meets this readiness bar
    When the person readies the item i1
    Then the backlog service sets the status of the item i1 to `ready`

  @r2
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

  @r4
  Scenario: Readying an item asks the person nothing
    Given an item i1
    When the person readies the item i1
    Then the backlog service does not ask a question

  @r5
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

  @r6
  Scenario: An item a requirement of which has no translation is not readied
    Given an item i1
    And the status of the item i1 is `shaped`
    And a requirement r1
    And the item i1 holds the requirement r1
    And the requirement r1 has no translation
    When the person readies the item i1
    Then the backlog service refuses this request
    And the backlog service names the requirement r1

  @r7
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

  @r8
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

  @r9
  Scenario: A shaped item that holds a chore and no requirement is readied
    Given an item i1
    And the status of the item i1 is `shaped`
    And a chore c1
    And the item i1 holds the chore c1
    And the item i1 holds no requirement
    When the person readies the item i1
    Then the backlog service sets the status of the item i1 to `ready`

  @r11
  Scenario: A dependency linked to an item is kept
    Given an item i1
    When the person links the item i1
    Then the backlog service keeps the dependency d1
    And the dependency d1 is on the item i1

  @r13
  Scenario: An idea noted is kept as an item
    Given an idea i1
    When the person notes the idea i1
    Then the backlog service keeps the item i2
    And the status of the item i2 is `idea`

  @r16
  Scenario: An item rated keeps its value, urgency and size
    Given an item i1
    When the person rates the item i1 with the value `high-value` and the urgency `low-urgency` and the size `small`
    Then the backlog service sets the value of the item i1 to `high-value`
    And the backlog service sets the urgency of the item i1 to `low-urgency`
    And the backlog service sets the size of the item i1 to `small`
    And the backlog service keeps the item i1

  @r17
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

  @r20
  Scenario: An item that needs input answered becomes shaped
    Given an item i1
    And the status of the item i1 is `needs-input`
    When the person answers the item i1
    Then the backlog service sets the status of the item i1 to `shaped`
    And the backlog service keeps the item i1

  @r21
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

  @r23
  Scenario: An idea is kept while the shared store does not answer
    Given the availability of this shared store is `unreachable`
    And an idea i1
    When the person notes the idea i1
    Then the backlog service keeps the item i2
    And the status of the item i2 is `idea`
    And the backlog service names this shared store
    And the backlog service completes this request

  @r24
  Scenario: No idea is noted in the workspace of a task
    Given a workspace w1
    And a task t1
    And the task t1 has the workspace w1
    And the workspace w1 holds this repository
    And an idea i1
    When the person notes the idea i1
    Then the backlog service refuses this request
    And the backlog service names the task t1

  @r25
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

  @r26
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

  @r28
  Scenario: The backlog names the note an idea with no shaping note waits on
    Given an item i1
    And the status of the item i1 is `idea`
    And the item i1 has no shaping note
    When the person lists this backlog
    Then the backlog service returns the item i1
    And the backlog service names the note

  @r30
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

  @r31
  Scenario: A ready item reopened becomes shaped
    Given an item i1
    And the status of the item i1 is `ready`
    When the person reopens the item i1
    Then the backlog service sets the status of the item i1 to `shaped`
    And the backlog service keeps the item i1

  @r32
  Scenario: Only a ready item is reopened
    Given an item i1
    And the status of the item i1 is not `ready`
    When the person reopens the item i1
    Then the backlog service refuses this request
    And the backlog service names the item i1

  @r34
  Scenario: A closed item is not merged (case 1)
    Given an item i1
    And the status of the item i1 is `delivered`
    When the person merges the item i1
    Then the backlog service refuses this request
    And the backlog service names the item i1

  @r34
  Scenario: A closed item is not merged (case 2)
    Given an item i1
    And the status of the item i1 is `refused`
    When the person merges the item i1
    Then the backlog service refuses this request
    And the backlog service names the item i1

  @r34
  Scenario: A closed item is not merged (case 3)
    Given an item i1
    And the status of the item i1 is `withdrawn`
    When the person merges the item i1
    Then the backlog service refuses this request
    And the backlog service names the item i1

  @r35
  Scenario: A ready item that meets the readiness bar is checked again
    Given an item i1
    And the status of the item i1 is `ready`
    And the item i1 meets this readiness bar
    When the person readies the item i1
    Then the backlog service completes this request
    And the backlog service keeps the item i1

  @r36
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

  @r37
  Scenario: An item that is neither shaped nor ready is not readied
    Given an item i1
    And the status of the item i1 is not `shaped`
    And the status of the item i1 is not `ready`
    When the person readies the item i1
    Then the backlog service refuses this request
    And the backlog service names the item i1

  @r39
  Scenario: A closed item takes no note (case 1)
    Given an item i1
    And the status of the item i1 is `delivered`
    When the person annotates the item i1
    Then the backlog service refuses this request
    And the backlog service names the item i1

  @r39
  Scenario: A closed item takes no note (case 2)
    Given an item i1
    And the status of the item i1 is `refused`
    When the person annotates the item i1
    Then the backlog service refuses this request
    And the backlog service names the item i1

  @r39
  Scenario: A closed item takes no note (case 3)
    Given an item i1
    And the status of the item i1 is `withdrawn`
    When the person annotates the item i1
    Then the backlog service refuses this request
    And the backlog service names the item i1

  @r40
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

  @r41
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

  @r43
  Scenario: An item is not merged into itself
    Given a successor s1
    And a reason r1
    When the person merges the successor s1 with the successor s1 and the reason r1
    Then the backlog service refuses this request
    And the backlog service names the successor s1

  @r45
  Scenario: An item is not merged into a closed successor (case 1)
    Given a successor s1
    And the status of the successor s1 is `delivered`
    And an item i1
    And the status of the item i1 is `idea`
    And a reason r1
    When the person merges the item i1 with the successor s1 and the reason r1
    Then the backlog service refuses this request
    And the backlog service names the successor s1

  @r45
  Scenario: An item is not merged into a closed successor (case 2)
    Given a successor s1
    And the status of the successor s1 is `delivered`
    And an item i1
    And the status of the item i1 is `shaped`
    And a reason r1
    When the person merges the item i1 with the successor s1 and the reason r1
    Then the backlog service refuses this request
    And the backlog service names the successor s1

  @r45
  Scenario: An item is not merged into a closed successor (case 3)
    Given a successor s1
    And the status of the successor s1 is `delivered`
    And an item i1
    And the status of the item i1 is `ready`
    And a reason r1
    When the person merges the item i1 with the successor s1 and the reason r1
    Then the backlog service refuses this request
    And the backlog service names the successor s1

  @r45
  Scenario: An item is not merged into a closed successor (case 4)
    Given a successor s1
    And the status of the successor s1 is `delivered`
    And an item i1
    And the status of the item i1 is `needs-input`
    And a reason r1
    When the person merges the item i1 with the successor s1 and the reason r1
    Then the backlog service refuses this request
    And the backlog service names the successor s1

  @r45
  Scenario: An item is not merged into a closed successor (case 5)
    Given a successor s1
    And the status of the successor s1 is `refused`
    And an item i1
    And the status of the item i1 is `idea`
    And a reason r1
    When the person merges the item i1 with the successor s1 and the reason r1
    Then the backlog service refuses this request
    And the backlog service names the successor s1

  @r45
  Scenario: An item is not merged into a closed successor (case 6)
    Given a successor s1
    And the status of the successor s1 is `refused`
    And an item i1
    And the status of the item i1 is `shaped`
    And a reason r1
    When the person merges the item i1 with the successor s1 and the reason r1
    Then the backlog service refuses this request
    And the backlog service names the successor s1

  @r45
  Scenario: An item is not merged into a closed successor (case 7)
    Given a successor s1
    And the status of the successor s1 is `refused`
    And an item i1
    And the status of the item i1 is `ready`
    And a reason r1
    When the person merges the item i1 with the successor s1 and the reason r1
    Then the backlog service refuses this request
    And the backlog service names the successor s1

  @r45
  Scenario: An item is not merged into a closed successor (case 8)
    Given a successor s1
    And the status of the successor s1 is `refused`
    And an item i1
    And the status of the item i1 is `needs-input`
    And a reason r1
    When the person merges the item i1 with the successor s1 and the reason r1
    Then the backlog service refuses this request
    And the backlog service names the successor s1

  @r45
  Scenario: An item is not merged into a closed successor (case 9)
    Given a successor s1
    And the status of the successor s1 is `withdrawn`
    And an item i1
    And the status of the item i1 is `idea`
    And a reason r1
    When the person merges the item i1 with the successor s1 and the reason r1
    Then the backlog service refuses this request
    And the backlog service names the successor s1

  @r45
  Scenario: An item is not merged into a closed successor (case 10)
    Given a successor s1
    And the status of the successor s1 is `withdrawn`
    And an item i1
    And the status of the item i1 is `shaped`
    And a reason r1
    When the person merges the item i1 with the successor s1 and the reason r1
    Then the backlog service refuses this request
    And the backlog service names the successor s1

  @r45
  Scenario: An item is not merged into a closed successor (case 11)
    Given a successor s1
    And the status of the successor s1 is `withdrawn`
    And an item i1
    And the status of the item i1 is `ready`
    And a reason r1
    When the person merges the item i1 with the successor s1 and the reason r1
    Then the backlog service refuses this request
    And the backlog service names the successor s1

  @r45
  Scenario: An item is not merged into a closed successor (case 12)
    Given a successor s1
    And the status of the successor s1 is `withdrawn`
    And an item i1
    And the status of the item i1 is `needs-input`
    And a reason r1
    When the person merges the item i1 with the successor s1 and the reason r1
    Then the backlog service refuses this request
    And the backlog service names the successor s1

  @r46
  Scenario: An in-batch item is not merged
    Given an item i1
    And the status of the item i1 is `in-batch`
    When the person merges the item i1
    Then the backlog service refuses this request
    And the backlog service names the item i1

  @r47
  Scenario: An in-batch item takes no note
    Given an item i1
    And the status of the item i1 is `in-batch`
    When the person annotates the item i1
    Then the backlog service refuses this request
    And the backlog service names the item i1

  @r49
  Scenario: A closed item is not retitled (case 1)
    Given an item i1
    And the status of the item i1 is `delivered`
    When the person retitles the item i1
    Then the backlog service refuses this request
    And the backlog service names the item i1

  @r49
  Scenario: A closed item is not retitled (case 2)
    Given an item i1
    And the status of the item i1 is `refused`
    When the person retitles the item i1
    Then the backlog service refuses this request
    And the backlog service names the item i1

  @r49
  Scenario: A closed item is not retitled (case 3)
    Given an item i1
    And the status of the item i1 is `withdrawn`
    When the person retitles the item i1
    Then the backlog service refuses this request
    And the backlog service names the item i1

  @r50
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

  @r50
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

  @r51
  Scenario: An item is not split with a requirement of another item (case 1)
    Given a requirement r1
    And an item i1
    And the item i1 holds the requirement r1
    And an item i2
    And the status of the item i2 is `idea`
    When the person splits the item i2 with the requirement r1
    Then the backlog service refuses this request
    And the backlog service names the requirement r1

  @r51
  Scenario: An item is not split with a requirement of another item (case 2)
    Given a requirement r1
    And an item i1
    And the item i1 holds the requirement r1
    And an item i2
    And the status of the item i2 is `shaped`
    When the person splits the item i2 with the requirement r1
    Then the backlog service refuses this request
    And the backlog service names the requirement r1

  @r52
  Scenario: An item that is neither an idea nor shaped is not split
    Given an item i1
    And the status of the item i1 is not `idea`
    And the status of the item i1 is not `shaped`
    When the person splits the item i1
    Then the backlog service refuses this request
    And the backlog service names the item i1

  @r53
  Scenario: A shaped item whose only lines are universal conditions that have a translation is readied
    Given an item i1
    And the status of the item i1 is `shaped`
    And a universal condition u1
    And the item i1 holds the universal condition u1
    And the item i1 holds no requirement
    And the item i1 meets this readiness bar
    When the person readies the item i1
    Then the backlog service sets the status of the item i1 to `ready`

  @r54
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

  @r56
  Scenario: An item delivered is delivered
    Given an item i1
    And the status of the item i1 is `in-batch`
    And a session s1
    When the session s1 delivers the item i1
    Then the backlog service sets the status of the item i1 to `delivered`

  @r57
  Scenario: An item restored is ready again
    Given an item i1
    And the status of the item i1 is `in-batch`
    And a session s1
    When the session s1 restores the item i1
    Then the backlog service sets the status of the item i1 to `ready`

  @r58
  Scenario: An item suspended needs input and keeps its question
    Given an item i1
    And the status of the item i1 is `in-batch`
    And a session s1
    And a question q1
    When the session s1 suspends the item i1 with the question q1
    Then the backlog service sets the status of the item i1 to `needs-input`
    And the question q1 is on the item i1
    And the backlog service keeps the question q1

  @r59
  Scenario: An item allocated to a batch is in-batch
    Given an item i1
    And the status of the item i1 is `ready`
    And a session s1
    When the session s1 allocates the item i1
    Then the backlog service sets the status of the item i1 to `in-batch`

  @r60
  Scenario: Only a ready item is allocated
    Given an item i1
    And the status of the item i1 is not `ready`
    And a session s1
    When the session s1 allocates the item i1
    Then the backlog service refuses this request
    And the backlog service names the item i1
    And the backlog service names `item not ready`

  @r61
  Scenario: Only an item in a batch is delivered
    Given an item i1
    And the status of the item i1 is not `in-batch`
    And a session s1
    When the session s1 delivers the item i1
    Then the backlog service refuses this request
    And the backlog service names the item i1
    And the backlog service names `item not in-batch`

  @r62
  Scenario: Only an item in a batch is restored
    Given an item i1
    And the status of the item i1 is not `in-batch`
    And a session s1
    When the session s1 restores the item i1
    Then the backlog service refuses this request
    And the backlog service names the item i1
    And the backlog service names `item not in-batch`

  @r63
  Scenario: Only an item in a batch is suspended
    Given an item i1
    And the status of the item i1 is not `in-batch`
    And a session s1
    And a question q1
    When the session s1 suspends the item i1 with the question q1
    Then the backlog service refuses this request
    And the backlog service names the item i1
    And the backlog service names `item not in-batch`

  @r65
  Scenario: A shaped item whose only lines are moved terms is readied
    Given an item i1
    And the status of the item i1 is `shaped`
    And a term t1
    And the item i1 moves the term t1
    And the item i1 holds no requirement
    And the item i1 meets this readiness bar
    When the person readies the item i1
    Then the backlog service sets the status of the item i1 to `ready`

  @r66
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

  @r67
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

  @r68
  Scenario: A shaped item whose only lines are pack imports is readied
    Given an item i1
    And the status of the item i1 is `shaped`
    And a pack p1
    And the item i1 imports the pack p1
    And the item i1 holds no requirement
    And the item i1 meets this readiness bar
    When the person readies the item i1
    Then the backlog service sets the status of the item i1 to `ready`

  @r69
  Scenario: A shaped item whose only lines are retired terms is readied
    Given an item i1
    And the status of the item i1 is `shaped`
    And a term t1
    And the item i1 retires the term t1
    And the item i1 holds no requirement
    And the item i1 meets this readiness bar
    When the person readies the item i1
    Then the backlog service sets the status of the item i1 to `ready`

  @r70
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

  @r71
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

  @r72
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

  @r75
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

  @r76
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

  @r77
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

  @r78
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

  @r80
  Scenario: A session that starts is not told of a delivered, refused or withdrawn item (case 1)
    Given an item i1
    And the status of the item i1 is `delivered`
    And a session s1
    When the session s1 starts
    Then the backlog service does not notify the session s1 of the item i1

  @r80
  Scenario: A session that starts is not told of a delivered, refused or withdrawn item (case 2)
    Given an item i1
    And the status of the item i1 is `refused`
    And a session s1
    When the session s1 starts
    Then the backlog service does not notify the session s1 of the item i1

  @r80
  Scenario: A session that starts is not told of a delivered, refused or withdrawn item (case 3)
    Given an item i1
    And the status of the item i1 is `withdrawn`
    And a session s1
    When the session s1 starts
    Then the backlog service does not notify the session s1 of the item i1

  @r82
  Scenario: A session that starts is told every batch not merged or abandoned
    Given a batch b1
    And the status of the batch b1 is not `merged`
    And the status of the batch b1 is not `abandoned`
    And a session s1
    When the session s1 starts
    Then the backlog service notifies the session s1 of the batch b1

  @r83
  Scenario: A session that starts is not told of a merged or abandoned batch (case 1)
    Given a batch b1
    And the status of the batch b1 is `merged`
    And a session s1
    When the session s1 starts
    Then the backlog service does not notify the session s1 of the batch b1

  @r83
  Scenario: A session that starts is not told of a merged or abandoned batch (case 2)
    Given a batch b1
    And the status of the batch b1 is `abandoned`
    And a session s1
    When the session s1 starts
    Then the backlog service does not notify the session s1 of the batch b1

  @r84
  Scenario: An item linked to a report names the report, and the report names the item
    Given an item i1
    And a report r1
    When the person links the item i1 to the report r1
    Then the item i1 refers to the report r1
    And the backlog service keeps the item i1
    And the report r1 refers to the item i1
    And the backlog service keeps the report r1

  @r85
  Scenario: A report is not linked to an item that does not exist
    Given an item i1
    And the item i1 does not exist
    And a report r1
    When the person links the item i1 to the report r1
    Then the backlog service refuses this request
    And the backlog service names the item i1

  @r87
  Scenario: A report unlinked from an item no longer names the item
    Given a report r1
    And an item i1
    And the report r1 refers to the item i1
    When the person unlinks the item i1 from the report r1
    Then the backlog service keeps the report r2
    And the report r2 does not refer to the item i1

  @r88
  Scenario: An item unlinked from a report no longer names the report
    Given an item i1
    And a report r1
    And the item i1 refers to the report r1
    When the person unlinks the item i1 from the report r1
    Then the backlog service keeps the item i2
    And the item i2 does not refer to the report r1

  @r90
  Scenario: A report is told when an item it refers to is readied
    Given an item i1
    And a report r1
    And the item i1 refers to the report r1
    And the status of the item i1 is `shaped`
    And the item i1 meets this readiness bar
    When the person readies the item i1
    Then the backlog service keeps the entry e1
    And the entry e1 is on the report r1

  @r91
  Scenario: A report is told when an item it refers to goes into a batch
    Given an item i1
    And a report r1
    And the item i1 refers to the report r1
    And the status of the item i1 is `ready`
    And a session s1
    When the session s1 allocates the item i1
    Then the backlog service keeps the entry e1
    And the entry e1 is on the report r1

  @r92
  Scenario: A report is told when an item it refers to is delivered
    Given an item i1
    And a report r1
    And the item i1 refers to the report r1
    And the status of the item i1 is `in-batch`
    And a session s1
    When the session s1 delivers the item i1
    Then the backlog service keeps the entry e1
    And the entry e1 is on the report r1

  @r93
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

  @r93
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

  @r93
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

  @r93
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

  @r94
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

  @r95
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

  @r95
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

  @r95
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

  @r95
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

  @r96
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

  @r97
  Scenario: The reports listed are every open report that no item refers to
    Given a report r1
    And the status of the report r1 is `open`
    And the report r1 refers to no item
    When the person lists the reports
    Then the backlog service returns the report r1

  @r98
  Scenario: A report answered holds the answer and stays open
    Given a report r1
    And the status of the report r1 is `open`
    And an answer a1
    When the person answers the report r1 with the answer a1
    Then the backlog service keeps the answer a2
    And the report r1 has the answer a2
    And the backlog service does not set the status of the report r1 to `closed`

  @r99
  Scenario: A report declined holds the reason and is closed
    Given a report r1
    And the status of the report r1 is `open`
    And a reason r2
    When the person declines the report r1 with the reason r2
    Then the backlog service sets the status of the report r1 to `closed`
    And the backlog service keeps the reason r3
    And the report r1 has the reason r3

  @r100
  Scenario: A report declined as a duplicate names its original
    Given a report r1
    And the status of the report r1 is `open`
    And a reason r2
    And an original o1
    When the person declines the report r1 with the reason r2 and the original o1
    Then the backlog service sets the status of the report r1 to `closed`
    And the report r1 duplicates the original o1
    And the backlog service keeps the report r1

  @r101
  Scenario: A report taken in as a new item and the item refer to each other
    Given a report r1
    When the person takes in the report r1
    Then the backlog service keeps the item i1
    And the item i1 refers to the report r1
    And the report r1 refers to the item i1
    And the backlog service keeps the report r1

  @r102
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

  @r105
  Scenario: A message a session displays is unchanged for an item that does not exist
    Given an item i1
    And the item i1 does not exist
    And a message m1
    And the message m1 mentions the item i1
    And a session s1
    When the session s1 displays the message m1
    Then the backlog service returns the message m1
    And the backlog service does not change the message m1

  @r106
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

  @r108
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

  @r109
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

  @r114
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

  @r116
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

  @r117
  Scenario: No idea is noted while this repository has no git identity
    Given this git identity does not exist
    And an idea i1
    When the person notes the idea i1
    Then the backlog service refuses this request
    And the backlog service names this git identity

  @r118
  Scenario: A message a session displays keeps each code block it holds as written, with no title added
    Given a code block c1
    And a message m1
    And the message m1 holds the code block c1
    And a session s1
    When the session s1 displays the message m1
    Then the backlog service returns the message m1
    And the backlog service does not change the code block c1

  @r119
  Scenario: A message a session displays keeps each code span it holds as written, with no title added
    Given a code span c1
    And a message m1
    And the message m1 holds the code span c1
    And a session s1
    When the session s1 displays the message m1
    Then the backlog service returns the message m1
    And the backlog service does not change the code span c1

  @r120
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

  @r121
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

  @r122
  Scenario: An open item placed in a capability belongs to it (case 1)
    Given a capability c1
    And the capability c1 exists
    And an item i1
    And the status of the item i1 is `idea`
    When the person places the item i1 in the capability c1
    Then the item i1 belongs to the capability c1
    And the backlog service keeps the item i1

  @r122
  Scenario: An open item placed in a capability belongs to it (case 2)
    Given a capability c1
    And the capability c1 exists
    And an item i1
    And the status of the item i1 is `shaped`
    When the person places the item i1 in the capability c1
    Then the item i1 belongs to the capability c1
    And the backlog service keeps the item i1

  @r122
  Scenario: An open item placed in a capability belongs to it (case 3)
    Given a capability c1
    And the capability c1 exists
    And an item i1
    And the status of the item i1 is `ready`
    When the person places the item i1 in the capability c1
    Then the item i1 belongs to the capability c1
    And the backlog service keeps the item i1

  @r122
  Scenario: An open item placed in a capability belongs to it (case 4)
    Given a capability c1
    And the capability c1 exists
    And an item i1
    And the status of the item i1 is `in-batch`
    When the person places the item i1 in the capability c1
    Then the item i1 belongs to the capability c1
    And the backlog service keeps the item i1

  @r122
  Scenario: An open item placed in a capability belongs to it (case 5)
    Given a capability c1
    And the capability c1 exists
    And an item i1
    And the status of the item i1 is `needs-input`
    When the person places the item i1 in the capability c1
    Then the item i1 belongs to the capability c1
    And the backlog service keeps the item i1

  @r123
  Scenario: An item is not placed in a capability that does not exist
    Given a capability c1
    And the capability c1 does not exist
    And an item i1
    When the person places the item i1 in the capability c1
    Then the backlog service refuses this request
    And the backlog service names the capability c1

  @r124
  Scenario: A closed item is not placed in a capability (case 1)
    Given an item i1
    And the status of the item i1 is `delivered`
    And a capability c1
    When the person places the item i1 in the capability c1
    Then the backlog service refuses this request
    And the backlog service names the item i1

  @r124
  Scenario: A closed item is not placed in a capability (case 2)
    Given an item i1
    And the status of the item i1 is `refused`
    And a capability c1
    When the person places the item i1 in the capability c1
    Then the backlog service refuses this request
    And the backlog service names the item i1

  @r124
  Scenario: A closed item is not placed in a capability (case 3)
    Given an item i1
    And the status of the item i1 is `withdrawn`
    And a capability c1
    When the person places the item i1 in the capability c1
    Then the backlog service refuses this request
    And the backlog service names the item i1

  @r125
  Scenario: The backlog gives the capability each item belongs to
    Given an item i1
    And a capability c1
    And the item i1 belongs to the capability c1
    When the person lists this backlog
    Then the backlog service returns the item i1
    And the item i1 belongs to the capability c1
    And the backlog service returns the capability c1

  @r126
  Scenario: An item shown gives the capability it belongs to
    Given an item i1
    And a capability c1
    And the item i1 belongs to the capability c1
    When the person shows the item i1
    Then the item i1 belongs to the capability c1
    And the backlog service returns the capability c1

  @r128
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

  @r129
  Scenario: An item whose id takes the item id form is shown
    Given an item id i2
    And the item id i2 conforms to the item id form
    And an item i1
    And the item i1 has the item id i2
    When the person shows the item i1
    Then the backlog service returns the item i1

  @r130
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

  @r135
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

  @r135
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

  @r136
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

  @r136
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

  @r137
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

  @r137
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

  @r138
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

  @r138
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

  @r144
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

  @r144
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

  @r144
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

  @r145
  Scenario: A session that starts is told the names listing in place of a shaped or ready item past the names limit (case 1)
    Given an item i1
    And the status of the item i1 is `shaped`
    And the item i1 overflows the names limit
    And a session s1
    When the session s1 starts
    Then the backlog service does not notify the session s1 of the item i1
    And the backlog service notifies the session s1 of the names listing

  @r145
  Scenario: A session that starts is told the names listing in place of a shaped or ready item past the names limit (case 2)
    Given an item i1
    And the status of the item i1 is `ready`
    And the item i1 overflows the names limit
    And a session s1
    When the session s1 starts
    Then the backlog service does not notify the session s1 of the item i1
    And the backlog service notifies the session s1 of the names listing

  @r145
  Scenario: A session that starts is told the names listing in place of a shaped or ready item past the names limit (case 3)
    Given an item i1
    And the status of the item i1 is `needs-input`
    And the item i1 overflows the names limit
    And a session s1
    When the session s1 starts
    Then the backlog service does not notify the session s1 of the item i1
    And the backlog service notifies the session s1 of the names listing

  @r146
  Scenario: A session that starts is told the names listing in place of an idea, an item in a batch or an item that needs input (case 1)
    Given an item i1
    And the status of the item i1 is `idea`
    And a session s1
    When the session s1 starts
    Then the backlog service does not notify the session s1 of the item i1
    And the backlog service notifies the session s1 of the names listing

  @r146
  Scenario: A session that starts is told the names listing in place of an idea, an item in a batch or an item that needs input (case 2)
    Given an item i1
    And the status of the item i1 is `in-batch`
    And a session s1
    When the session s1 starts
    Then the backlog service does not notify the session s1 of the item i1
    And the backlog service notifies the session s1 of the names listing

  @r147
  Scenario: An item described with a plain title and a benefit keeps both
    Given an item i1
    And a plain title p1
    And a benefit b1
    When the person describes the item i1 with the plain title p1 and the benefit b1
    Then the backlog service keeps the plain title p2
    And the item i1 has the plain title p2
    And the backlog service keeps the benefit b2
    And the item i1 has the benefit b2

  @r148
  Scenario: An item described with a plain title over the plain title limit is refused
    Given a plain title p1
    And the plain title p1 exceeds the plain title limit
    And an item i1
    When the person describes the item i1 with the plain title p1
    Then the backlog service refuses this request
    And the backlog service names the plain title p1
    And the backlog service names the plain title limit

  @r149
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

  @r150
  Scenario: An item given the go-ahead has its go-ahead granted
    Given an item i1
    When the person gives the go-ahead to the item i1
    Then the backlog service sets the go-ahead of the item i1 to `granted`
    And the backlog service completes this request

  @r151
  Scenario: An item whose go-ahead is withdrawn has its go-ahead withheld
    Given an item i1
    And the go-ahead of the item i1 is `granted`
    When the person withdraws the go-ahead of the item i1
    Then the backlog service sets the go-ahead of the item i1 to `withheld`
    And the backlog service completes this request

  @r153
  Scenario: Only an idea is refined
    Given an item i1
    And the status of the item i1 is not `idea`
    And a session s1
    When the session s1 refines the item i1
    Then the backlog service refuses this request
    And the backlog service names the item i1

  @r154
  Scenario: An idea is not refined without a note
    Given an item i1
    And the status of the item i1 is `idea`
    And a session s1
    When the session s1 refines the item i1 without a note
    Then the backlog service refuses this request
    And the backlog service names the note

  @r155
  Scenario: A refined or shaped item sent back with a question becomes an idea that keeps the question (case 1)
    Given an item i1
    And the status of the item i1 is `refined`
    And a session s1
    And a question q1
    When the session s1 sends back the item i1 with the question q1
    Then the backlog service sets the status of the item i1 to `idea`
    And the question q1 is on the item i1
    And the backlog service keeps the question q1

  @r155
  Scenario: A refined or shaped item sent back with a question becomes an idea that keeps the question (case 2)
    Given an item i1
    And the status of the item i1 is `shaped`
    And a session s1
    And a question q1
    When the session s1 sends back the item i1 with the question q1
    Then the backlog service sets the status of the item i1 to `idea`
    And the question q1 is on the item i1
    And the backlog service keeps the question q1

  @r156
  Scenario: Only a refined or shaped item is sent back
    Given an item i1
    And the status of the item i1 is not `refined`
    And the status of the item i1 is not `shaped`
    And a session s1
    When the session s1 sends back the item i1
    Then the backlog service refuses this request
    And the backlog service names the item i1

  @r157
  Scenario: An idea, a refined item or a shaped item declined becomes refused (case 1)
    Given an item i1
    And the status of the item i1 is `idea`
    When the person declines the item i1
    Then the backlog service sets the status of the item i1 to `refused`

  @r157
  Scenario: An idea, a refined item or a shaped item declined becomes refused (case 2)
    Given an item i1
    And the status of the item i1 is `refined`
    When the person declines the item i1
    Then the backlog service sets the status of the item i1 to `refused`

  @r157
  Scenario: An idea, a refined item or a shaped item declined becomes refused (case 3)
    Given an item i1
    And the status of the item i1 is `shaped`
    When the person declines the item i1
    Then the backlog service sets the status of the item i1 to `refused`

  @r158
  Scenario: A note on an open item, a refined one among them, is kept (case 1)
    Given an item i1
    And the status of the item i1 is `idea`
    When the person annotates the item i1 with a note
    Then the backlog service keeps the item i1

  @r158
  Scenario: A note on an open item, a refined one among them, is kept (case 2)
    Given an item i1
    And the status of the item i1 is `refined`
    When the person annotates the item i1 with a note
    Then the backlog service keeps the item i1

  @r158
  Scenario: A note on an open item, a refined one among them, is kept (case 3)
    Given an item i1
    And the status of the item i1 is `shaped`
    When the person annotates the item i1 with a note
    Then the backlog service keeps the item i1

  @r158
  Scenario: A note on an open item, a refined one among them, is kept (case 4)
    Given an item i1
    And the status of the item i1 is `ready`
    When the person annotates the item i1 with a note
    Then the backlog service keeps the item i1

  @r158
  Scenario: A note on an open item, a refined one among them, is kept (case 5)
    Given an item i1
    And the status of the item i1 is `needs-input`
    When the person annotates the item i1 with a note
    Then the backlog service keeps the item i1

  @r159
  Scenario: An open item withdrawn, a refined one among them, becomes withdrawn (case 1)
    Given an item i1
    And the status of the item i1 is `idea`
    And a reason r1
    When the person withdraws the item i1 with the reason r1
    Then the backlog service sets the status of the item i1 to `withdrawn`
    And the backlog service keeps the item i1

  @r159
  Scenario: An open item withdrawn, a refined one among them, becomes withdrawn (case 2)
    Given an item i1
    And the status of the item i1 is `refined`
    And a reason r1
    When the person withdraws the item i1 with the reason r1
    Then the backlog service sets the status of the item i1 to `withdrawn`
    And the backlog service keeps the item i1

  @r159
  Scenario: An open item withdrawn, a refined one among them, becomes withdrawn (case 3)
    Given an item i1
    And the status of the item i1 is `shaped`
    And a reason r1
    When the person withdraws the item i1 with the reason r1
    Then the backlog service sets the status of the item i1 to `withdrawn`
    And the backlog service keeps the item i1

  @r159
  Scenario: An open item withdrawn, a refined one among them, becomes withdrawn (case 4)
    Given an item i1
    And the status of the item i1 is `ready`
    And a reason r1
    When the person withdraws the item i1 with the reason r1
    Then the backlog service sets the status of the item i1 to `withdrawn`
    And the backlog service keeps the item i1

  @r159
  Scenario: An open item withdrawn, a refined one among them, becomes withdrawn (case 5)
    Given an item i1
    And the status of the item i1 is `needs-input`
    And a reason r1
    When the person withdraws the item i1 with the reason r1
    Then the backlog service sets the status of the item i1 to `withdrawn`
    And the backlog service keeps the item i1

  @r160
  Scenario: An open item merged into a successor, a refined one among them, becomes withdrawn (case 1)
    Given a successor s1
    And the successor s1 exists
    And an item i1
    And the status of the item i1 is `idea`
    And a reason r1
    When the person merges the item i1 with the successor s1 and the reason r1
    Then the backlog service sets the status of the item i1 to `withdrawn`
    And the backlog service keeps the item i1

  @r160
  Scenario: An open item merged into a successor, a refined one among them, becomes withdrawn (case 2)
    Given a successor s1
    And the successor s1 exists
    And an item i1
    And the status of the item i1 is `refined`
    And a reason r1
    When the person merges the item i1 with the successor s1 and the reason r1
    Then the backlog service sets the status of the item i1 to `withdrawn`
    And the backlog service keeps the item i1

  @r160
  Scenario: An open item merged into a successor, a refined one among them, becomes withdrawn (case 3)
    Given a successor s1
    And the successor s1 exists
    And an item i1
    And the status of the item i1 is `shaped`
    And a reason r1
    When the person merges the item i1 with the successor s1 and the reason r1
    Then the backlog service sets the status of the item i1 to `withdrawn`
    And the backlog service keeps the item i1

  @r160
  Scenario: An open item merged into a successor, a refined one among them, becomes withdrawn (case 4)
    Given a successor s1
    And the successor s1 exists
    And an item i1
    And the status of the item i1 is `ready`
    And a reason r1
    When the person merges the item i1 with the successor s1 and the reason r1
    Then the backlog service sets the status of the item i1 to `withdrawn`
    And the backlog service keeps the item i1

  @r160
  Scenario: An open item merged into a successor, a refined one among them, becomes withdrawn (case 5)
    Given a successor s1
    And the successor s1 exists
    And an item i1
    And the status of the item i1 is `needs-input`
    And a reason r1
    When the person merges the item i1 with the successor s1 and the reason r1
    Then the backlog service sets the status of the item i1 to `withdrawn`
    And the backlog service keeps the item i1

  @r161
  Scenario: An open item retitled, a refined one among them, keeps the new title (case 1)
    Given an item i1
    And the status of the item i1 is `idea`
    And a title t1
    When the person retitles the item i1 with the title t1
    Then the backlog service keeps the item i1
    And the backlog service keeps the title t2
    And the item i1 has the title t2

  @r161
  Scenario: An open item retitled, a refined one among them, keeps the new title (case 2)
    Given an item i1
    And the status of the item i1 is `refined`
    And a title t1
    When the person retitles the item i1 with the title t1
    Then the backlog service keeps the item i1
    And the backlog service keeps the title t2
    And the item i1 has the title t2

  @r161
  Scenario: An open item retitled, a refined one among them, keeps the new title (case 3)
    Given an item i1
    And the status of the item i1 is `shaped`
    And a title t1
    When the person retitles the item i1 with the title t1
    Then the backlog service keeps the item i1
    And the backlog service keeps the title t2
    And the item i1 has the title t2

  @r161
  Scenario: An open item retitled, a refined one among them, keeps the new title (case 4)
    Given an item i1
    And the status of the item i1 is `ready`
    And a title t1
    When the person retitles the item i1 with the title t1
    Then the backlog service keeps the item i1
    And the backlog service keeps the title t2
    And the item i1 has the title t2

  @r161
  Scenario: An open item retitled, a refined one among them, keeps the new title (case 5)
    Given an item i1
    And the status of the item i1 is `in-batch`
    And a title t1
    When the person retitles the item i1 with the title t1
    Then the backlog service keeps the item i1
    And the backlog service keeps the title t2
    And the item i1 has the title t2

  @r161
  Scenario: An open item retitled, a refined one among them, keeps the new title (case 6)
    Given an item i1
    And the status of the item i1 is `needs-input`
    And a title t1
    When the person retitles the item i1 with the title t1
    Then the backlog service keeps the item i1
    And the backlog service keeps the title t2
    And the item i1 has the title t2

  @r162
  Scenario: A refined item shaped that refers to a report keeps an entry on the report
    Given an item i1
    And a report r1
    And the item i1 refers to the report r1
    And the status of the item i1 is `refined`
    And a session s1
    When the session s1 shapes the item i1
    Then the backlog service keeps the entry e1
    And the entry e1 is on the report r1

  @r163
  Scenario: A refined item shaped becomes shaped
    Given an item i1
    And the status of the item i1 is `refined`
    And a session s1
    When the session s1 shapes the item i1
    Then the backlog service sets the status of the item i1 to `shaped`

  @r164
  Scenario: Only a refined item is shaped
    Given an item i1
    And the status of the item i1 is not `refined`
    And a session s1
    When the session s1 shapes the item i1
    Then the backlog service refuses this request
    And the backlog service names the item i1

  @r165
  Scenario: An idea refined with a note becomes refined
    Given an item i1
    And the status of the item i1 is `idea`
    And a session s1
    When the session s1 refines the item i1 with a note
    Then the backlog service sets the status of the item i1 to `refined`
    And the backlog service keeps the item i1

  @r166
  Scenario: A shaped item whose only line is an upstream entry is readied
    Given an item i1
    And the status of the item i1 is `shaped`
    And an upstream entry u1
    And the item i1 holds the upstream entry u1
    And the item i1 holds no requirement
    And the item i1 meets this readiness bar
    When the person readies the item i1
    Then the backlog service sets the status of the item i1 to `ready`

  @r167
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

  @r168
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

  @r169
  Scenario: A shaped item readied while another request changes it keeps that change
    Given an item i1
    And the status of the item i1 is `shaped`
    And the item i1 meets this readiness bar
    And an intervening change i2
    And the intervening change i2 touches the item i1
    When the person readies the item i1
    Then the backlog service sets the status of the item i1 to `ready`
    And the backlog service keeps the intervening change i2

  @r170
  Scenario: A ready item readied again while another request changes it keeps that change
    Given an item i1
    And the status of the item i1 is `ready`
    And the item i1 meets this readiness bar
    And an intervening change i2
    And the intervening change i2 touches the item i1
    When the person readies the item i1
    Then the backlog service completes this request
    And the backlog service keeps the intervening change i2

  @r171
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

  @r172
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

  @r174
  Scenario: The backlog gives each item not yet delivered under its epic
    Given an item i1
    And the status of the item i1 is not `delivered`
    And an epic e1
    And the epic e1 holds the item i1
    When the person lists this backlog
    Then the backlog service returns the item i1
    And the epic e1 holds the item i1
    And the backlog service returns the epic e1

  @r177
  Scenario: An item is not readied while a capability is still in requirement groups, naming the capability
    Given an item i1
    And the status of the item i1 is `shaped`
    And a requirement r2
    And a capability c1
    And the capability c1 has the requirement r2
    And a requirement group r1
    And the requirement group r1 has the requirement r2
    When the person readies the item i1
    Then the backlog service refuses this request
    And the backlog service names the capability c1

  @r178
  Scenario: An item a requirement of which violates a rule is not readied, naming the requirement and the rule
    Given an item i1
    And the status of the item i1 is `shaped`
    And a requirement r1
    And the item i1 holds the requirement r1
    And a rule r2
    And the requirement r1 violates the rule r2
    When the person readies the item i1
    Then the backlog service refuses this request
    And the backlog service names the requirement r1
    And the backlog service names the rule r2

  @r179
  Scenario: An item whose requirement shares a requirement title with another of its capability is not readied
    Given an item i1
    And the status of the item i1 is `shaped`
    And a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And a requirement title r2
    And the requirement r1 has the requirement title r2
    And a requirement r3
    And the capability c1 has the requirement r3
    And the requirement r3 has the requirement title r2
    And the item i1 holds the requirement r3
    When the person readies the item i1
    Then the backlog service refuses this request
    And the backlog service names the requirement title r2

  @r180
  Scenario: A shaped item whose only lines dedicate requirements to jobs is readied
    Given an item i1
    And the status of the item i1 is `shaped`
    And a requirement r1
    And a job j1
    And the requirement r1 serves the job j1
    And a requirement id r2
    And the requirement r1 has the requirement id r2
    And the item i1 holds the requirement id r2
    And the item i1 holds no requirement
    And the item i1 meets this readiness bar
    When the person readies the item i1
    Then the backlog service sets the status of the item i1 to `ready`

  @r181
  Scenario: A message a session displays gives the requirement title of each requirement it mentions
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And a message m1
    And the message m1 mentions the requirement r1
    And a session s1
    And a requirement title r2
    And the requirement r1 has the requirement title r2
    When the session s1 displays the message m1
    Then the backlog service returns the message m1
    And the backlog service returns the requirement title r2

  @r182
  Scenario: A readied item's requirement that acts on a node of an operation's graph and joins no operation is refused, naming the requirement and the graph declaration
    Given an item i1
    And the status of the item i1 is `shaped`
    And a requirement r1
    And the item i1 holds the requirement r1
    And the requirement r1 joins no operation
    And an operation o1
    And the requirement r1 requests the operation o1
    And a replied operation r2
    And the requirement r1 has the replied operation r2
    And a requirement r3
    And the requirement r3 requests the replied operation r2
    And a graph declaration g1
    And the graph declaration g1 holds the requirement r3
    When the person readies the item i1
    Then the backlog service refuses this request
    And the backlog service names the requirement r3
    And the backlog service names the graph declaration g1

  @r183
  Scenario: A readied item's requirement that reaches an outcome of an operation's graph and joins no operation is refused, naming the requirement and the graph declaration
    Given an item i1
    And the status of the item i1 is `shaped`
    And a requirement r1
    And the item i1 holds the requirement r1
    And the requirement r1 joins no operation
    And a graph declaration g1
    And an operation o2
    And the operation o2 has the graph declaration g1
    And an operation outcome o1
    And the operation o2 has the operation outcome o1
    And the requirement r1 reaches the operation outcome o1
    When the person readies the item i1
    Then the backlog service refuses this request
    And the backlog service names the requirement r1
    And the backlog service names the graph declaration g1

  @r184
  Scenario: An item a requirement of which has no scenario is not readied, naming the requirement and its construct
    Given an item i1
    And the status of the item i1 is `shaped`
    And a requirement r1
    And the item i1 holds the requirement r1
    And the requirement r1 has no scenario
    And a construct c1
    And the requirement r1 uses the construct c1
    When the person readies the item i1
    Then the backlog service refuses this request
    And the backlog service names the requirement r1
    And the backlog service names the construct c1
    And the backlog service names `v_s3`

  @r185
  Scenario: The items a shaped item depends on are laid in the order of their dependencies when it is readied
    Given an item i1
    And the status of the item i1 is not `delivered`
    And a term t1
    And the item i1 holds the term t1
    And a dependency d1
    And the dependency d1 is on the item i1
    And the dependency d1 exists
    And a prerequisite p1
    And the prerequisite p1 has the dependency d1
    And the status of the prerequisite p1 is not `delivered`
    And a requirement r1
    And the requirement r1 uses the term t1
    And the prerequisite p1 holds the requirement r1
    And a dependency d2
    And the dependency d2 is on the prerequisite p1
    And an item i2
    And the item i2 has the dependency d2
    And the status of the item i2 is `shaped`
    And the item i2 meets this readiness bar
    When the person readies the item i2
    Then the backlog service sets the status of the item i2 to `ready`

  @r186
  Scenario: A shaped item whose port line supports a core line of an undelivered item it depends on is readied
    Given a prerequisite p1
    And the status of the prerequisite p1 is not `delivered`
    And a core line c1
    And the prerequisite p1 holds the core line c1
    And a dependency d1
    And the dependency d1 is on the prerequisite p1
    And an item i1
    And the item i1 has the dependency d1
    And the status of the item i1 is `shaped`
    And a port line p2
    And the item i1 holds the port line p2
    And a requirement id r1
    And the core line c1 has the requirement id r1
    And the port line p2 supports the requirement id r1
    And the item i1 meets this readiness bar
    When the person readies the item i1
    Then the backlog service sets the status of the item i1 to `ready`

  @r187
  Scenario: An item that depends on an undelivered item that does not meet the readiness bar is refused naming that item (case 1)
    Given a prerequisite p1
    And the status of the prerequisite p1 is not `delivered`
    And the prerequisite p1 does not meet this readiness bar
    And a dependency d1
    And the dependency d1 is on the prerequisite p1
    And an item i1
    And the item i1 has the dependency d1
    And the status of the item i1 is `shaped`
    When the person readies the item i1
    Then the backlog service refuses this request
    And the backlog service names the prerequisite p1

  @r187
  Scenario: An item that depends on an undelivered item that does not meet the readiness bar is refused naming that item (case 2)
    Given a prerequisite p1
    And the status of the prerequisite p1 is not `delivered`
    And the prerequisite p1 does not meet this readiness bar
    And a dependency d1
    And the dependency d1 is on the prerequisite p1
    And an item i1
    And the item i1 has the dependency d1
    And the status of the item i1 is `ready`
    When the person readies the item i1
    Then the backlog service refuses this request
    And the backlog service names the prerequisite p1

  @r188
  Scenario: A line of an undelivered item that a readied item depends on is not named with an If line over it (case 1)
    Given a prerequisite p1
    And the status of the prerequisite p1 is not `delivered`
    And a dependency d1
    And the dependency d1 is on the prerequisite p1
    And an item i1
    And the item i1 has the dependency d1
    And the status of the item i1 is `shaped`
    And the item i1 meets this readiness bar
    And no requirement in the item i1 overrides a requirement in the prerequisite p1
    And no requirement in the prerequisite p1 overrides a requirement in the item i1
    And a requirement r2
    And the prerequisite p1 holds the requirement r2
    And a requirement r1
    And the requirement r1 overrides the requirement r2
    And the item i1 does not hold the requirement r2
    When the person readies the item i1
    Then the backlog service does not name the requirement r2

  @r188
  Scenario: A line of an undelivered item that a readied item depends on is not named with an If line over it (case 2)
    Given a prerequisite p1
    And the status of the prerequisite p1 is not `delivered`
    And a dependency d1
    And the dependency d1 is on the prerequisite p1
    And an item i1
    And the item i1 has the dependency d1
    And the status of the item i1 is `ready`
    And the item i1 meets this readiness bar
    And no requirement in the item i1 overrides a requirement in the prerequisite p1
    And no requirement in the prerequisite p1 overrides a requirement in the item i1
    And a requirement r2
    And the prerequisite p1 holds the requirement r2
    And a requirement r1
    And the requirement r1 overrides the requirement r2
    And the item i1 does not hold the requirement r2
    When the person readies the item i1
    Then the backlog service does not name the requirement r2

  @r189
  Scenario: A shaped item whose requirement uses a term of an undelivered item it depends on is readied
    Given a prerequisite p1
    And the status of the prerequisite p1 is not `delivered`
    And a term t1
    And the prerequisite p1 holds the term t1
    And a dependency d1
    And the dependency d1 is on the prerequisite p1
    And an item i1
    And the item i1 has the dependency d1
    And the status of the item i1 is `shaped`
    And a requirement r1
    And the requirement r1 uses the term t1
    And the item i1 holds the requirement r1
    And the item i1 meets this readiness bar
    When the person readies the item i1
    Then the backlog service sets the status of the item i1 to `ready`

  @r190
  Scenario: A readied item's line that relates a thing to itself is named with the words (case 1)
    Given an item i1
    And the status of the item i1 is `shaped`
    And the item i1 meets this readiness bar
    And a requirement r1
    And the item i1 holds the requirement r1
    And a self-relation s1
    And the requirement r1 has the self-relation s1
    And a self-relation s2
    And the requirement r1 has the self-relation s2
    And a self-relation s3
    And the requirement r1 has the self-relation s3
    And a self-relation s4
    And the requirement r1 does not have the self-relation s4
    When the person readies the item i1
    Then the backlog service names the requirement r1
    And the backlog service names the self-relation s2
    And the backlog service names the self-relation s3
    And the backlog service does not name the self-relation s4
    And the backlog service completes this request

  @r190
  Scenario: A readied item's line that relates a thing to itself is named with the words (case 2)
    Given an item i1
    And the status of the item i1 is `ready`
    And the item i1 meets this readiness bar
    And a requirement r1
    And the item i1 holds the requirement r1
    And a self-relation s1
    And the requirement r1 has the self-relation s1
    And a self-relation s2
    And the requirement r1 has the self-relation s2
    And a self-relation s3
    And the requirement r1 has the self-relation s3
    And a self-relation s4
    And the requirement r1 does not have the self-relation s4
    When the person readies the item i1
    Then the backlog service names the requirement r1
    And the backlog service names the self-relation s2
    And the backlog service names the self-relation s3
    And the backlog service does not name the self-relation s4
    And the backlog service completes this request

  @r191
  Scenario: A readied item's line that compares a value with itself is named with the words (case 1)
    Given an item i1
    And the status of the item i1 is `shaped`
    And the item i1 meets this readiness bar
    And a requirement r1
    And the item i1 holds the requirement r1
    And a self-comparison s1
    And the requirement r1 has the self-comparison s1
    And a self-comparison s2
    And the requirement r1 has the self-comparison s2
    And a self-comparison s3
    And the requirement r1 has the self-comparison s3
    And a self-comparison s4
    And the requirement r1 does not have the self-comparison s4
    When the person readies the item i1
    Then the backlog service names the requirement r1
    And the backlog service names the self-comparison s2
    And the backlog service names the self-comparison s3
    And the backlog service does not name the self-comparison s4
    And the backlog service completes this request

  @r191
  Scenario: A readied item's line that compares a value with itself is named with the words (case 2)
    Given an item i1
    And the status of the item i1 is `ready`
    And the item i1 meets this readiness bar
    And a requirement r1
    And the item i1 holds the requirement r1
    And a self-comparison s1
    And the requirement r1 has the self-comparison s1
    And a self-comparison s2
    And the requirement r1 has the self-comparison s2
    And a self-comparison s3
    And the requirement r1 has the self-comparison s3
    And a self-comparison s4
    And the requirement r1 does not have the self-comparison s4
    When the person readies the item i1
    Then the backlog service names the requirement r1
    And the backlog service names the self-comparison s2
    And the backlog service names the self-comparison s3
    And the backlog service does not name the self-comparison s4
    And the backlog service completes this request

  @r192
  Scenario: An item split takes each list entry of the chosen requirement into the new item (case 1)
    Given an item i1
    And the status of the item i1 is `idea`
    And a requirement r1
    And the item i1 holds the requirement r1
    And a list entry l1
    And the list entry l1 is for the requirement r1
    And the item i1 holds the list entry l1
    And an item i2
    When the person splits the item i1 with the requirement r1
    Then the item i1 does not hold the list entry l1
    And the backlog service does not keep the list entry l1
    And the backlog service keeps the item i2
    And the item i2 holds the list entry l1

  @r192
  Scenario: An item split takes each list entry of the chosen requirement into the new item (case 2)
    Given an item i1
    And the status of the item i1 is `shaped`
    And a requirement r1
    And the item i1 holds the requirement r1
    And a list entry l1
    And the list entry l1 is for the requirement r1
    And the item i1 holds the list entry l1
    And an item i2
    When the person splits the item i1 with the requirement r1
    Then the item i1 does not hold the list entry l1
    And the backlog service does not keep the list entry l1
    And the backlog service keeps the item i2
    And the item i2 holds the list entry l1

  @r193
  Scenario: An item split keeps each list entry of a requirement that stays, in the item alone (case 1)
    Given an item i1
    And the status of the item i1 is `idea`
    And a requirement r1
    And the item i1 holds the requirement r1
    And a list entry l1
    And the list entry l1 is for the requirement r1
    And the item i1 holds the list entry l1
    And a requirement r2
    And the item i1 holds the requirement r2
    And an item i2
    When the person splits the item i1 with the requirement r2
    Then the item i1 holds the list entry l1
    And the backlog service keeps the list entry l1
    And the backlog service keeps the item i2
    And the item i2 does not hold the list entry l1

  @r193
  Scenario: An item split keeps each list entry of a requirement that stays, in the item alone (case 2)
    Given an item i1
    And the status of the item i1 is `shaped`
    And a requirement r1
    And the item i1 holds the requirement r1
    And a list entry l1
    And the list entry l1 is for the requirement r1
    And the item i1 holds the list entry l1
    And a requirement r2
    And the item i1 holds the requirement r2
    And an item i2
    When the person splits the item i1 with the requirement r2
    Then the item i1 holds the list entry l1
    And the backlog service keeps the list entry l1
    And the backlog service keeps the item i2
    And the item i2 does not hold the list entry l1

  @r194
  Scenario: An item linked to a quote names the quote
    Given an item i1
    And a quote q1
    When the person links the item i1 to the quote q1
    Then the item i1 refers to the quote q1
    And the backlog service keeps the item i1

  @r195
  Scenario: An item linked to a decision names the decision
    Given an item i1
    And a design-decision d1
    When the person links the item i1 to the design-decision d1
    Then the item i1 refers to the design-decision d1
    And the backlog service keeps the item i1

  @r196
  Scenario: A dependency is kept in the item that has it, never in the prerequisite too
    Given an item i1
    And a prerequisite p1
    When the person links the item i1 with the prerequisite p1
    Then the backlog service does not change the prerequisite p1

  @r197
  Scenario: An item is not linked to a quote that does not exist
    Given a quote q1
    And the quote q1 does not exist
    And an item i1
    When the person links the item i1 to the quote q1
    Then the backlog service refuses this request
    And the backlog service names the quote q1

  @r198
  Scenario: An item is not linked to a decision that does not exist
    Given a design-decision d1
    And the design-decision d1 does not exist
    And an item i1
    When the person links the item i1 to the design-decision d1
    Then the backlog service refuses this request
    And the backlog service names the design-decision d1

  @r199
  Scenario: An item is not linked to a report that does not exist
    Given a report r1
    And the report r1 does not exist
    And an item i1
    When the person links the item i1 to the report r1
    Then the backlog service refuses this request
    And the backlog service names the report r1

  @r200
  Scenario: A quote is not linked to an item that does not exist
    Given an item i1
    And the item i1 does not exist
    And a quote q1
    When the person links the item i1 to the quote q1
    Then the backlog service refuses this request
    And the backlog service names the item i1

  @r201
  Scenario: A decision is not linked to an item that does not exist
    Given an item i1
    And the item i1 does not exist
    And a design-decision d1
    When the person links the item i1 to the design-decision d1
    Then the backlog service refuses this request
    And the backlog service names the item i1

  @r202
  Scenario: An item is not made to depend on an item that does not exist
    Given a prerequisite p1
    And the prerequisite p1 does not exist
    And an item i1
    When the person links the item i1 with the prerequisite p1
    Then the backlog service refuses this request
    And the backlog service names the prerequisite p1

  @r203
  Scenario: An item unlinked from a quote no longer names the quote
    Given an item i1
    And a quote q1
    And the item i1 refers to the quote q1
    When the person unlinks the item i1 from the quote q1
    Then the backlog service keeps the item i2
    And the item i2 does not refer to the quote q1

  @r204
  Scenario: An item unlinked from a decision no longer names the decision
    Given an item i1
    And a design-decision d1
    And the item i1 refers to the design-decision d1
    When the person unlinks the item i1 from the design-decision d1
    Then the backlog service keeps the item i2
    And the item i2 does not refer to the design-decision d1

  @r206
  Scenario: An item shown gives every item that depends on it
    Given a dependency d1
    And a prerequisite p1
    And the dependency d1 is on the prerequisite p1
    And an item i1
    And the item i1 has the dependency d1
    And an item i2
    And a dependency d2
    And the dependency d2 is on the prerequisite p1
    And the item i2 has the dependency d2
    And an item i3
    And a dependency d3
    And the dependency d3 is on the prerequisite p1
    And the item i3 has the dependency d3
    And an item i4
    And a dependency d4
    And the dependency d4 is on the prerequisite p1
    And the item i4 does not have the dependency d4
    When the person shows the prerequisite p1
    Then the backlog service returns the item i2
    And the backlog service returns the item i3
    And the backlog service does not return the item i4

  @r207
  Scenario: A merged item shown gives the item it was merged into
    Given a successor s1
    And an item i1
    And the successor s1 replaces the item i1
    When the person shows the item i1
    Then the backlog service returns the successor s1

  @r208
  Scenario: An item shown gives the epic that holds it
    Given an item i1
    And an epic e1
    And the epic e1 holds the item i1
    When the person shows the item i1
    Then the epic e1 holds the item i1
    And the backlog service returns the epic e1

  @r209
  Scenario: An item shown gives every batch that holds it
    Given an item i1
    And a batch b1
    And the batch b1 holds the item i1
    And a batch b2
    And the batch b2 holds the item i1
    And a batch b3
    And the batch b3 holds the item i1
    And a batch b4
    And the batch b4 does not hold the item i1
    When the person shows the item i1
    Then the backlog service returns the batch b2
    And the backlog service returns the batch b3
    And the backlog service does not return the batch b4

  @r210
  Scenario: An idea noted as coming from a quote keeps it as the item's origin
    Given an origin o1
    And a quote q1
    And the origin o1 names the quote q1
    And an idea i1
    When the person notes the idea i1 with the origin o1
    Then the backlog service keeps the item i2
    And the item i2 has the origin o1

  @r211
  Scenario: An idea noted as coming from a report keeps it as the item's origin
    Given an origin o1
    And a report r1
    And the origin o1 names the report r1
    And an idea i1
    When the person notes the idea i1 with the origin o1
    Then the backlog service keeps the item i2
    And the item i2 has the origin o1

  @r212
  Scenario: An idea noted as coming from a review finding keeps it as the item's origin
    Given an origin o1
    And a review finding r1
    And the origin o1 names the review finding r1
    And an idea i1
    When the person notes the idea i1 with the origin o1
    Then the backlog service keeps the item i2
    And the item i2 has the origin o1

  @r213
  Scenario: An idea noted as coming from a batch keeps it as the item's origin
    Given an origin o1
    And a batch b1
    And the origin o1 names the batch b1
    And an idea i1
    When the person notes the idea i1 with the origin o1
    Then the backlog service keeps the item i2
    And the item i2 has the origin o1

  @r214
  Scenario: An idea noted as coming from an observation keeps it as the item's origin
    Given an origin o1
    And an observation o2
    And the origin o1 names the observation o2
    And an idea i1
    When the person notes the idea i1 with the origin o1
    Then the backlog service keeps the item i2
    And the item i2 has the origin o1

  @r216
  Scenario: An idea noted as coming from a context request keeps it as the item's origin
    Given an origin o1
    And a context request c1
    And the origin o1 names the context request c1
    And an idea i1
    When the person notes the idea i1 with the origin o1
    Then the backlog service keeps the item i2
    And the item i2 has the origin o1

  @r217
  Scenario: An idea noted as coming from a job of the product keeps it as the item's origin
    Given an origin o1
    And a job j1
    And the origin o1 names the job j1
    And an idea i1
    When the person notes the idea i1 with the origin o1
    Then the backlog service keeps the item i2
    And the item i2 has the origin o1

  @r218
  Scenario: An idea noted as coming from a slice of the product's work keeps it as the item's origin
    Given an origin o1
    And a slice s1
    And the origin o1 names the slice s1
    And an idea i1
    When the person notes the idea i1 with the origin o1
    Then the backlog service keeps the item i2
    And the item i2 has the origin o1

  @r219
  Scenario: An idea noted as coming from another item keeps it as the item's origin
    Given an origin o1
    And an item i1
    And the origin o1 names the item i1
    And an idea i2
    When the person notes the idea i2 with the origin o1
    Then the backlog service keeps the item i3
    And the item i3 has the origin o1

  @r220
  Scenario: An idea is not noted with an origin that does not exist
    Given an origin o1
    And the origin o1 does not exist
    And an idea i1
    When the person notes the idea i1 with the origin o1
    Then the backlog service refuses this request
    And the backlog service names the origin o1

  @r221
  Scenario: An open item is given its origin after it was noted (case 1)
    Given an item i1
    And the status of the item i1 is `idea`
    And an origin o1
    When the person links the item i1 to the origin o1
    Then the item i1 has the origin o1
    And the backlog service keeps the item i1

  @r221
  Scenario: An open item is given its origin after it was noted (case 2)
    Given an item i1
    And the status of the item i1 is `refined`
    And an origin o1
    When the person links the item i1 to the origin o1
    Then the item i1 has the origin o1
    And the backlog service keeps the item i1

  @r221
  Scenario: An open item is given its origin after it was noted (case 3)
    Given an item i1
    And the status of the item i1 is `shaped`
    And an origin o1
    When the person links the item i1 to the origin o1
    Then the item i1 has the origin o1
    And the backlog service keeps the item i1

  @r221
  Scenario: An open item is given its origin after it was noted (case 4)
    Given an item i1
    And the status of the item i1 is `ready`
    And an origin o1
    When the person links the item i1 to the origin o1
    Then the item i1 has the origin o1
    And the backlog service keeps the item i1

  @r221
  Scenario: An open item is given its origin after it was noted (case 5)
    Given an item i1
    And the status of the item i1 is `needs-input`
    And an origin o1
    When the person links the item i1 to the origin o1
    Then the item i1 has the origin o1
    And the backlog service keeps the item i1

  @r222
  Scenario: An item given another origin has that one alone (case 1)
    Given an item i1
    And the status of the item i1 is `idea`
    And an origin o1
    And the item i1 has the origin o1
    And an origin o2
    And an origin o3
    And an origin o4
    When the person links the item i1 to the origin o2
    Then the backlog service keeps the item i2
    And the item i2 has one origin

  @r222
  Scenario: An item given another origin has that one alone (case 2)
    Given an item i1
    And the status of the item i1 is `refined`
    And an origin o1
    And the item i1 has the origin o1
    And an origin o2
    And an origin o3
    And an origin o4
    When the person links the item i1 to the origin o2
    Then the backlog service keeps the item i2
    And the item i2 has one origin

  @r222
  Scenario: An item given another origin has that one alone (case 3)
    Given an item i1
    And the status of the item i1 is `shaped`
    And an origin o1
    And the item i1 has the origin o1
    And an origin o2
    And an origin o3
    And an origin o4
    When the person links the item i1 to the origin o2
    Then the backlog service keeps the item i2
    And the item i2 has one origin

  @r222
  Scenario: An item given another origin has that one alone (case 4)
    Given an item i1
    And the status of the item i1 is `ready`
    And an origin o1
    And the item i1 has the origin o1
    And an origin o2
    And an origin o3
    And an origin o4
    When the person links the item i1 to the origin o2
    Then the backlog service keeps the item i2
    And the item i2 has one origin

  @r222
  Scenario: An item given another origin has that one alone (case 5)
    Given an item i1
    And the status of the item i1 is `needs-input`
    And an origin o1
    And the item i1 has the origin o1
    And an origin o2
    And an origin o3
    And an origin o4
    When the person links the item i1 to the origin o2
    Then the backlog service keeps the item i2
    And the item i2 has one origin

  @r223
  Scenario: An item that is not open is not given an origin (case 1)
    Given an item i1
    And the status of the item i1 is `in-batch`
    And an origin o1
    When the person links the item i1 to the origin o1
    Then the backlog service refuses this request
    And the backlog service names the item i1

  @r223
  Scenario: An item that is not open is not given an origin (case 2)
    Given an item i1
    And the status of the item i1 is `delivered`
    And an origin o1
    When the person links the item i1 to the origin o1
    Then the backlog service refuses this request
    And the backlog service names the item i1

  @r223
  Scenario: An item that is not open is not given an origin (case 3)
    Given an item i1
    And the status of the item i1 is `refused`
    And an origin o1
    When the person links the item i1 to the origin o1
    Then the backlog service refuses this request
    And the backlog service names the item i1

  @r223
  Scenario: An item that is not open is not given an origin (case 4)
    Given an item i1
    And the status of the item i1 is `withdrawn`
    And an origin o1
    When the person links the item i1 to the origin o1
    Then the backlog service refuses this request
    And the backlog service names the item i1

  @r224
  Scenario: An item is not given an origin that does not exist
    Given an origin o1
    And the origin o1 does not exist
    And an item i1
    When the person links the item i1 to the origin o1
    Then the backlog service refuses this request
    And the backlog service names the origin o1

  @r225
  Scenario: An origin is not given to an item that does not exist
    Given an item i1
    And the item i1 does not exist
    And an origin o1
    When the person links the item i1 to the origin o1
    Then the backlog service refuses this request
    And the backlog service names the item i1

  @r226
  Scenario: An item split from another has that item as its origin (case 1)
    Given an item i1
    And the status of the item i1 is `idea`
    And a requirement r1
    And the item i1 holds the requirement r1
    And an item i2
    And an origin o1
    When the person splits the item i1 with the requirement r1
    Then the origin o1 names the item i1
    And the backlog service keeps the item i2
    And the item i2 has the origin o1

  @r226
  Scenario: An item split from another has that item as its origin (case 2)
    Given an item i1
    And the status of the item i1 is `shaped`
    And a requirement r1
    And the item i1 holds the requirement r1
    And an item i2
    And an origin o1
    When the person splits the item i1 with the requirement r1
    Then the origin o1 names the item i1
    And the backlog service keeps the item i2
    And the item i2 has the origin o1

  @r227
  Scenario: An item written from a report taken in has the report as its origin
    Given a report r1
    When the person takes in the report r1
    Then the origin o1 names the report r1
    And the backlog service keeps the item i1
    And the item i1 has the origin o1

  @r228
  Scenario: An item another is merged into keeps its own origin (case 1)
    Given an origin o1
    And a successor s1
    And the successor s1 has the origin o1
    And an item i1
    And the status of the item i1 is `idea`
    And a reason r1
    When the person merges the item i1 with the successor s1 and the reason r1
    Then the backlog service does not change the origin o2
    And the successor s1 has the origin o2

  @r228
  Scenario: An item another is merged into keeps its own origin (case 2)
    Given an origin o1
    And a successor s1
    And the successor s1 has the origin o1
    And an item i1
    And the status of the item i1 is `refined`
    And a reason r1
    When the person merges the item i1 with the successor s1 and the reason r1
    Then the backlog service does not change the origin o2
    And the successor s1 has the origin o2

  @r228
  Scenario: An item another is merged into keeps its own origin (case 3)
    Given an origin o1
    And a successor s1
    And the successor s1 has the origin o1
    And an item i1
    And the status of the item i1 is `shaped`
    And a reason r1
    When the person merges the item i1 with the successor s1 and the reason r1
    Then the backlog service does not change the origin o2
    And the successor s1 has the origin o2

  @r228
  Scenario: An item another is merged into keeps its own origin (case 4)
    Given an origin o1
    And a successor s1
    And the successor s1 has the origin o1
    And an item i1
    And the status of the item i1 is `ready`
    And a reason r1
    When the person merges the item i1 with the successor s1 and the reason r1
    Then the backlog service does not change the origin o2
    And the successor s1 has the origin o2

  @r228
  Scenario: An item another is merged into keeps its own origin (case 5)
    Given an origin o1
    And a successor s1
    And the successor s1 has the origin o1
    And an item i1
    And the status of the item i1 is `needs-input`
    And a reason r1
    When the person merges the item i1 with the successor s1 and the reason r1
    Then the backlog service does not change the origin o2
    And the successor s1 has the origin o2

  @r229
  Scenario: An item shown gives its origin
    Given an origin o1
    And an item i1
    And the item i1 has the origin o1
    And an origin o2
    And the item i1 has the origin o2
    When the person shows the item i1
    Then the backlog service returns the origin o2

  @r230
  Scenario: An item shown that came from another item gives the chain of origins back from that item
    Given an origin o1
    And an item i2
    And the origin o1 names the item i2
    And an item i1
    And the item i1 has the origin o1
    And an origin o2
    And the item i2 has the origin o2
    And an origin o3
    And the origin o2 leads back to the origin o3
    And an origin o4
    And the origin o2 leads back to the origin o4
    And an origin o5
    And the origin o2 does not lead back to the origin o5
    When the person shows the item i2
    Then the backlog service returns the origin o2
    And the backlog service returns the origin o3
    And the backlog service returns the origin o4
    And the backlog service does not return the origin o5

  @r231
  Scenario: An item shown that came from a review finding gives the finding's item and the chain of origins back from it
    Given an origin o1
    And a review finding r1
    And the origin o1 names the review finding r1
    And an item i1
    And the item i1 has the origin o1
    And an item i2
    And the review finding r1 cites the item i2
    And an origin o2
    And the item i2 has the origin o2
    And an origin o3
    And the origin o2 leads back to the origin o3
    And an origin o4
    And the origin o2 leads back to the origin o4
    And an origin o5
    And the origin o2 does not lead back to the origin o5
    When the person shows the item i2
    Then the backlog service returns the origin o2
    And the review finding r1 cites the item i2
    And the backlog service returns the item i2
    And the backlog service returns the origin o3
    And the backlog service returns the origin o4
    And the backlog service does not return the origin o5

  @r232
  Scenario: An item that came from a quote or a report is human (case 1)
    Given an origin o1
    And an item i1
    And the item i1 has the origin o1
    And a quote q1
    And the origin o1 names the quote q1
    When the person shows the item i1
    Then the provenance of the item i1 is `human`
    And the backlog service returns the item i1

  @r232
  Scenario: An item that came from a quote or a report is human (case 2)
    Given an origin o1
    And an item i1
    And the item i1 has the origin o1
    And a report r1
    And the origin o1 names the report r1
    When the person shows the item i1
    Then the provenance of the item i1 is `human`
    And the backlog service returns the item i1

  @r233
  Scenario: An item that came from a review finding, a batch or an observation is self (case 1)
    Given an origin o1
    And an item i1
    And the item i1 has the origin o1
    And a review finding r1
    And the origin o1 names the review finding r1
    When the person shows the item i1
    Then the provenance of the item i1 is `self`
    And the backlog service returns the item i1

  @r233
  Scenario: An item that came from a review finding, a batch or an observation is self (case 2)
    Given an origin o1
    And an item i1
    And the item i1 has the origin o1
    And a batch b1
    And the origin o1 names the batch b1
    When the person shows the item i1
    Then the provenance of the item i1 is `self`
    And the backlog service returns the item i1

  @r233
  Scenario: An item that came from a review finding, a batch or an observation is self (case 3)
    Given an origin o1
    And an item i1
    And the item i1 has the origin o1
    And an observation o2
    And the origin o1 names the observation o2
    When the person shows the item i1
    Then the provenance of the item i1 is `self`
    And the backlog service returns the item i1

  @r234
  Scenario: An item that came from a context request is of the other bounded context
    Given an origin o1
    And an item i1
    And the item i1 has the origin o1
    And a context request c1
    And the origin o1 names the context request c1
    When the person shows the item i1
    Then the provenance of the item i1 is `other-bounded-context`
    And the backlog service returns the item i1

  @r235
  Scenario: An item that came from a job or a slice is of the product (case 1)
    Given an origin o1
    And an item i1
    And the item i1 has the origin o1
    And a job j1
    And the origin o1 names the job j1
    When the person shows the item i1
    Then the provenance of the item i1 is `product`
    And the backlog service returns the item i1

  @r235
  Scenario: An item that came from a job or a slice is of the product (case 2)
    Given an origin o1
    And an item i1
    And the item i1 has the origin o1
    And a slice s1
    And the origin o1 names the slice s1
    When the person shows the item i1
    Then the provenance of the item i1 is `product`
    And the backlog service returns the item i1

  @r236
  Scenario: An item that came from a human item is human
    Given a source item s1
    And the provenance of the source item s1 is `human`
    And an origin o1
    And the origin o1 names the source item s1
    And an item i1
    And the item i1 has the origin o1
    When the person shows the item i1
    Then the provenance of the item i1 is `human`
    And the backlog service returns the item i1

  @r237
  Scenario: An item that came from a self item is self
    Given a source item s1
    And the provenance of the source item s1 is `self`
    And an origin o1
    And the origin o1 names the source item s1
    And an item i1
    And the item i1 has the origin o1
    When the person shows the item i1
    Then the provenance of the item i1 is `self`
    And the backlog service returns the item i1

  @r238
  Scenario: An item that came from an item of another bounded context is of the other bounded context
    Given a source item s1
    And the provenance of the source item s1 is `other-bounded-context`
    And an origin o1
    And the origin o1 names the source item s1
    And an item i1
    And the item i1 has the origin o1
    When the person shows the item i1
    Then the provenance of the item i1 is `other-bounded-context`
    And the backlog service returns the item i1

  @r239
  Scenario: An item that came from an item of the product is of the product
    Given a source item s1
    And the provenance of the source item s1 is `product`
    And an origin o1
    And the origin o1 names the source item s1
    And an item i1
    And the item i1 has the origin o1
    When the person shows the item i1
    Then the provenance of the item i1 is `product`
    And the backlog service returns the item i1

  @r240
  Scenario: An idea a session notes as self is kept as self
    Given a session s1
    And an idea i1
    When the session s1 notes the idea i1 with the provenance `self`
    Then the backlog service keeps the item i2
    And the provenance of the item i2 is `self`

  @r241
  Scenario: An idea noted with no origin that no one says is self has a provenance not known
    Given an idea i1
    When the person notes the idea i1 without an origin and a provenance
    Then the backlog service keeps the item i2
    And the provenance of the item i2 is `not-known`

  @r242
  Scenario: An idea is not noted with the product chosen as its provenance
    Given an idea i1
    When the person notes the idea i1 with the provenance `product`
    Then the backlog service refuses this request
    And the backlog service names the provenance

  @r243
  Scenario: An item from another bounded context or the product, not fully rated, ranks ahead of every other item (case 1)
    Given an item i2
    And the status of the item i2 is `shaped`
    And an item i1
    And the provenance of the item i1 is `other-bounded-context`
    And the item i1 has no value
    And an item i3
    And the provenance of the item i3 is not `other-bounded-context`
    And the provenance of the item i3 is not `product`
    And an item i4
    And the provenance of the item i4 is not `other-bounded-context`
    And the provenance of the item i4 is not `product`
    When the person lists this backlog
    Then the item i3 follows the item i1
    And the item i4 follows the item i1
    And the backlog service returns the item i1

  @r243
  Scenario: An item from another bounded context or the product, not fully rated, ranks ahead of every other item (case 2)
    Given an item i2
    And the status of the item i2 is `shaped`
    And an item i1
    And the provenance of the item i1 is `other-bounded-context`
    And the item i1 has no urgency
    And an item i3
    And the provenance of the item i3 is not `other-bounded-context`
    And the provenance of the item i3 is not `product`
    And an item i4
    And the provenance of the item i4 is not `other-bounded-context`
    And the provenance of the item i4 is not `product`
    When the person lists this backlog
    Then the item i3 follows the item i1
    And the item i4 follows the item i1
    And the backlog service returns the item i1

  @r243
  Scenario: An item from another bounded context or the product, not fully rated, ranks ahead of every other item (case 3)
    Given an item i2
    And the status of the item i2 is `shaped`
    And an item i1
    And the provenance of the item i1 is `other-bounded-context`
    And the item i1 has no size
    And an item i3
    And the provenance of the item i3 is not `other-bounded-context`
    And the provenance of the item i3 is not `product`
    And an item i4
    And the provenance of the item i4 is not `other-bounded-context`
    And the provenance of the item i4 is not `product`
    When the person lists this backlog
    Then the item i3 follows the item i1
    And the item i4 follows the item i1
    And the backlog service returns the item i1

  @r243
  Scenario: An item from another bounded context or the product, not fully rated, ranks ahead of every other item (case 4)
    Given an item i2
    And the status of the item i2 is `shaped`
    And an item i1
    And the provenance of the item i1 is `product`
    And the item i1 has no value
    And an item i3
    And the provenance of the item i3 is not `other-bounded-context`
    And the provenance of the item i3 is not `product`
    And an item i4
    And the provenance of the item i4 is not `other-bounded-context`
    And the provenance of the item i4 is not `product`
    When the person lists this backlog
    Then the item i3 follows the item i1
    And the item i4 follows the item i1
    And the backlog service returns the item i1

  @r243
  Scenario: An item from another bounded context or the product, not fully rated, ranks ahead of every other item (case 5)
    Given an item i2
    And the status of the item i2 is `shaped`
    And an item i1
    And the provenance of the item i1 is `product`
    And the item i1 has no urgency
    And an item i3
    And the provenance of the item i3 is not `other-bounded-context`
    And the provenance of the item i3 is not `product`
    And an item i4
    And the provenance of the item i4 is not `other-bounded-context`
    And the provenance of the item i4 is not `product`
    When the person lists this backlog
    Then the item i3 follows the item i1
    And the item i4 follows the item i1
    And the backlog service returns the item i1

  @r243
  Scenario: An item from another bounded context or the product, not fully rated, ranks ahead of every other item (case 6)
    Given an item i2
    And the status of the item i2 is `shaped`
    And an item i1
    And the provenance of the item i1 is `product`
    And the item i1 has no size
    And an item i3
    And the provenance of the item i3 is not `other-bounded-context`
    And the provenance of the item i3 is not `product`
    And an item i4
    And the provenance of the item i4 is not `other-bounded-context`
    And the provenance of the item i4 is not `product`
    When the person lists this backlog
    Then the item i3 follows the item i1
    And the item i4 follows the item i1
    And the backlog service returns the item i1

  @r244
  Scenario: An item from another bounded context or the product rated with no urgency takes high urgency (case 1)
    Given an item i1
    And the provenance of the item i1 is `other-bounded-context`
    And the item i1 has no urgency
    When the person rates the item i1 with the value `high-value` and the size `small`
    Then the backlog service sets the urgency of the item i1 to `high-urgency`
    And the backlog service keeps the item i1

  @r244
  Scenario: An item from another bounded context or the product rated with no urgency takes high urgency (case 2)
    Given an item i1
    And the provenance of the item i1 is `product`
    And the item i1 has no urgency
    When the person rates the item i1 with the value `high-value` and the size `small`
    Then the backlog service sets the urgency of the item i1 to `high-urgency`
    And the backlog service keeps the item i1

  @r245
  Scenario: An item shown gives its title, its provenance and every link it holds, by type
    Given an item i1
    And a title t1
    And the item i1 has the title t1
    And a quote q1
    And the item i1 refers to the quote q1
    And a quote q2
    And the item i1 refers to the quote q2
    And a quote q3
    And the item i1 does not refer to the quote q3
    And a design-decision d1
    And the item i1 refers to the design-decision d1
    And a design-decision d2
    And the item i1 refers to the design-decision d2
    And a design-decision d3
    And the item i1 does not refer to the design-decision d3
    And a report r1
    And the item i1 refers to the report r1
    And a report r2
    And the item i1 refers to the report r2
    And a report r3
    And the item i1 does not refer to the report r3
    And a context request c1
    And the item i1 refers to the context request c1
    And a context request c2
    And the item i1 refers to the context request c2
    And a context request c3
    And the item i1 does not refer to the context request c3
    And a dependency d4
    And the item i1 has the dependency d4
    And a dependency d5
    And the item i1 has the dependency d5
    And a dependency d6
    And the item i1 does not have the dependency d6
    When the person shows the item i1
    Then the backlog service returns the title t1
    And the backlog service returns the provenance of the item i1
    And the backlog service returns the quote q1
    And the backlog service returns the quote q2
    And the backlog service does not return the quote q3
    And the backlog service returns the design-decision d1
    And the backlog service returns the design-decision d2
    And the backlog service does not return the design-decision d3
    And the backlog service returns the report r1
    And the backlog service returns the report r2
    And the backlog service does not return the report r3
    And the backlog service returns the context request c1
    And the backlog service returns the context request c2
    And the backlog service does not return the context request c3
    And the backlog service returns the dependency d4
    And the backlog service returns the dependency d5
    And the backlog service does not return the dependency d6

  @r246
  Scenario: An item a new line of which has a scenario that passes before the item is built is not readied, the line named (case 1)
    Given an item i1
    And the status of the item i1 is `shaped`
    And the item i1 meets this readiness bar
    And a requirement r1
    And the item i1 holds the requirement r1
    And the requirement r1 retires no requirement id
    And no graph declaration holds the requirement r1
    And a scenario s1
    And the item i1 has the scenario s1
    And a requirement id r2
    And the requirement r1 has the requirement id r2
    And the scenario s1 refers to the requirement id r2
    And a scratch copy s2
    And the item i1 has the scratch copy s2
    And the scenario s1 succeeds in the scratch copy s2
    When the person readies the item i1
    Then the backlog service refuses this request
    And the backlog service names the requirement r1
    And the backlog service names the scenario s1

  @r246
  Scenario: An item a new line of which has a scenario that passes before the item is built is not readied, the line named (case 2)
    Given an item i1
    And the status of the item i1 is `ready`
    And the item i1 meets this readiness bar
    And a requirement r1
    And the item i1 holds the requirement r1
    And the requirement r1 retires no requirement id
    And no graph declaration holds the requirement r1
    And a scenario s1
    And the item i1 has the scenario s1
    And a requirement id r2
    And the requirement r1 has the requirement id r2
    And the scenario s1 refers to the requirement id r2
    And a scratch copy s2
    And the item i1 has the scratch copy s2
    And the scenario s1 succeeds in the scratch copy s2
    When the person readies the item i1
    Then the backlog service refuses this request
    And the backlog service names the requirement r1
    And the backlog service names the scenario s1

  @r247
  Scenario: Two ideas noted at once are both kept, each under an item id of its own
    Given a concurrent change c1
    And an item i1
    And the concurrent change c1 touches the item i1
    And an item id i2
    And the item i1 has the item id i2
    And an idea i3
    And an item i4
    And an item id i5
    When the person notes the idea i3
    Then the backlog service keeps the concurrent change c1
    And the backlog service keeps the item i4
    And the item i4 has the item id i5

  @r248
  Scenario: A message a session displays gives a batch it mentions with a context name the items of that bounded context's batch
    Given a context name c2
    And a context folder c1
    And the context folder c1 has the context name c2
    And a batch b1
    And the context folder c1 holds the batch b1
    And an item i1
    And the batch b1 holds the item i1
    And a batch mention b2
    And the batch mention b2 mentions the batch b1
    And the batch mention b2 has the context name c2
    And a message m1
    And the message m1 holds the batch mention b2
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

  @r249
  Scenario: A message a session displays gives a batch it mentions with no context name the items of the batch of the context the session works in
    Given a session s1
    And a context folder c1
    And the session s1 works in the context folder c1
    And a batch b1
    And the context folder c1 holds the batch b1
    And an item i1
    And the batch b1 holds the item i1
    And a batch mention b2
    And the batch mention b2 mentions the batch b1
    And the batch mention b2 has no context name
    And a message m1
    And the message m1 holds the batch mention b2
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

  @r251
  Scenario: A message a session displays in a shop folder is unchanged for a batch it mentions with no context name
    Given a session s1
    And a shop folder s2
    And the session s1 works in the shop folder s2
    And a record context r1
    And the record context r1 records the shop folder s2
    And a context folder c1
    And a shop file s3
    And the shop file s3 holds the context folder c1
    And the shop folder s2 holds the shop file s3
    And a batch b1
    And the context folder c1 holds the batch b1
    And an item i1
    And the batch b1 holds the item i1
    And a batch mention b2
    And the batch mention b2 mentions the batch b1
    And the batch mention b2 has no context name
    And a message m1
    And the message m1 holds the batch mention b2
    When the session s1 displays the message m1
    Then the backlog service returns the message m1
    And the backlog service does not change the message m1

  @r252
  Scenario: A message a session displays is unchanged for a batch it mentions with the context name of a bounded context that holds no such batch
    Given a session s1
    And a context folder c1
    And the session s1 works in the context folder c1
    And a batch b1
    And the context folder c1 holds the batch b1
    And an item i1
    And the batch b1 holds the item i1
    And a batch mention b2
    And the batch mention b2 mentions the batch b1
    And a context folder c2
    And the context folder c2 holds no batch
    And a context name c3
    And the context folder c2 has the context name c3
    And the batch mention b2 has the context name c3
    And a message m1
    And the message m1 holds the batch mention b2
    When the session s1 displays the message m1
    Then the backlog service returns the message m1
    And the backlog service does not change the message m1

  @r253
  Scenario: An item whose specification with its lines laid in holds a violation is not readied, naming the rule and the violation detail; a graph node binding missing, or left of an operation the item retires, is the batch's
    Given an item i1
    And the status of the item i1 is `shaped`
    And a specification s1
    And the item i1 has the specification s1
    And a violation v1
    And a rule r1
    And the rule r1 has the violation v1
    And the specification s1 holds the violation v1
    And the cause of the violation v1 is not `unbound graph node`
    And the cause of the violation v1 is not `node binding of a retired operation`
    When the person readies the item i1
    Then the backlog service refuses this request
    And the backlog service names the rule r1
    And the backlog service names the violation detail v2
    And the violation v1 has the violation detail v2
