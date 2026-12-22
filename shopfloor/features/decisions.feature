# generated from spec/capabilities/decisions.md by features generate; do not edit
Feature: Decisions
  Narrator: the person

  @r1
  Scenario: A decision in force with no tier is a warning
    Given a design-decision d1
    And the status of the design-decision d1 is not `superseded`
    And the status of the design-decision d1 is not `rejected`
    And the design-decision d1 has no tier
    When the person validates this specification
    Then the specification service returns `w_untiered`

  @r2
  Scenario: A `check` decision names its test
    Given a design-decision d1
    And the tier of the design-decision d1 is `check`
    And no test enforces the design-decision d1
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names `v_d6`

  @r3
  Scenario: A `requirement` decision names its requirement
    Given a design-decision d1
    And the tier of the design-decision d1 is `requirement`
    And no requirement enforces the design-decision d1
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names `v_d7`

  @r4
  Scenario: `model decisions --check` runs the tests of the `check` decisions
    Given a design-decision d1
    And the tier of the design-decision d1 is `check`
    And a test t1
    And the test t1 enforces the design-decision d1
    When the person rebuilds this decisions index with the audit
    Then the decisions service returns the verdict of the test t1

  @r5
  Scenario: `model decisions --check` names each failing decision
    Given a design-decision d1
    And the tier of the design-decision d1 is `check`
    And a test t1
    And the verdict of the test t1 is `failed`
    And the test t1 enforces the design-decision d1
    When the person rebuilds this decisions index with the audit
    Then the decisions service fails this check
    And the decisions service names the design-decision d1

  @r6
  Scenario: An accepted decision supersedes no accepted decision
    Given a design-decision d1
    And the status of the design-decision d1 is `accepted`
    And a design-decision d2
    And the status of the design-decision d2 is `accepted`
    And the design-decision d1 supersedes the design-decision d2
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names `v_d8`

  @r8
  Scenario: `work decision` refuses a decision with no tier
    Given a design-decision d1
    When the person enters the design-decision d1 without a tier
    Then the decisions service refuses this request
    And the decisions service names the tier

  @r9
  Scenario: `work decision` refuses a decision with no summary
    Given a design-decision d1
    When the person enters the design-decision d1 without a summary
    Then the decisions service refuses this request
    And the decisions service names the summary s1
    And the design-decision d1 has the summary s1

  @r10
  Scenario: `work decision` refuses a decision with no text
    Given a design-decision d1
    When the person enters the design-decision d1 without a wording
    Then the decisions service refuses this request
    And the decisions service names the wording

  @r11
  Scenario: `work decision` with `--verified-by` writes a route
    Given a design-decision d1
    And a route r1
    When the person enters the design-decision d1 with the route r1
    Then the decisions service keeps the design-decision d2
    And the design-decision d2 has the route r2

  @r12
  Scenario: the check names a universal condition no decision verifies
    Given a universal condition u1
    And no design-decision verifies the universal condition u1
    And a universal condition u2
    And no design-decision verifies the universal condition u2
    When the person validates this specification
    Then the specification service returns the universal condition u1
    And the specification service returns the universal condition u2

  @r13
  Scenario: the check refuses a route outside the four
    Given a route r1
    And a design-decision d1
    And the design-decision d1 has the route r1
    And the kind of the route r1 is not `scenario`
    And the kind of the route r1 is not `check`
    And the kind of the route r1 is not `judgement`
    And the kind of the route r1 is not `monitor`
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the design-decision d1

  @r14
  Scenario: `work decision --supersedes` marks the decision it replaces superseded
    Given a design-decision d2
    And the status of the design-decision d2 is `accepted`
    And a design-decision d1
    When the person enters the design-decision d1 over the design-decision d2
    Then the decisions service sets the status of the design-decision d2 to `superseded`
    And the decisions service keeps the design-decision d2

  @r15
  Scenario: `work decision --supersedes` refuses a decision not in force
    Given a design-decision d2
    And the status of the design-decision d2 is not `accepted`
    And a design-decision d1
    When the person enters the design-decision d1 over the design-decision d2
    Then the decisions service refuses this request
    And the decisions service names the design-decision d2

  @r16
  Scenario: `model decisions` writes the decisions index
    When the person rebuilds this decisions index
    Then the decisions service keeps this decisions index

  @r17
  Scenario: A decision with no id
    Given a design-decision d1
    And the design-decision d1 has no id
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the design-decision d1

  @r18
  Scenario: `model decisions --check` refuses an index that lacks an index entry
    Given an index entry i1
    And a decisions index d2
    And the decisions index d2 does not hold the index entry i1
    And a design-decision d1
    And the design-decision d1 has the index entry i1
    When the person rebuilds the decisions index d2 with the audit
    Then the decisions service fails this check
    And the decisions service names the decisions index d2
    And the decisions service does not change a file

  @r19
  Scenario: `model decisions --check` passes a current index
    Given no decisions index lacks an index entry
    When the person rebuilds this decisions index with the audit
    Then the decisions service completes this request

  @r20
  Scenario: A decision with no Decision section
    Given a design-decision d1
    And no section of the design-decision d1 whose heading is `Decision` exists
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the design-decision d1

  @r21
  Scenario: `work decision --amend` adds an enforcer to an accepted decision
    Given a design-decision d1
    And the status of the design-decision d1 is `accepted`
    And an enforcer e1
    When the person amends the design-decision d1 with the enforcer e1
    Then the decisions service keeps the design-decision d2
    And the design-decision d2 has the enforcer e2
    And the decisions service keeps this decisions index

  @r22
  Scenario: `work decision --amend` adds a foundation to an accepted decision
    Given a design-decision d1
    And the status of the design-decision d1 is `accepted`
    And a foundation f1
    When the person amends the design-decision d1 with the foundation f1
    Then the decisions service keeps the design-decision d2
    And the design-decision d2 has the foundation f2
    And the decisions service keeps this decisions index

  @r23
  Scenario: `work decision --amend` refuses a decision not in force
    Given a design-decision d1
    And the status of the design-decision d1 is not `accepted`
    When the person amends the design-decision d1
    Then the decisions service refuses this request
    And the decisions service names the design-decision d1

  @r24
  Scenario: `work decision --amend` with ids the decision names already changes nothing
    Given a design-decision d1
    And the status of the design-decision d1 is `accepted`
    And an enforcer e1
    And the design-decision d1 has the enforcer e1
    When the person amends the design-decision d1 with the enforcer e1
    Then the decisions service completes this request
    And the decisions service does not change a file

  @r25
  Scenario: `work decision --amend` with a foundation the decision names already changes nothing
    Given a design-decision d1
    And the status of the design-decision d1 is `accepted`
    And a foundation f1
    And the design-decision d1 has the foundation f1
    When the person amends the design-decision d1 with the foundation f1
    Then the decisions service completes this request
    And the decisions service does not change a file

  @r26
  Scenario: A superseded decision may name a requirement a later line retired
    Given a design-decision d1
    And the status of the design-decision d1 is `superseded`
    And a requirement r2
    And the requirement r2 enforces the design-decision d1
    And a requirement id r3
    And the requirement r2 has the requirement id r3
    And a requirement r1
    And the requirement r1 retires the requirement id r3
    When the person validates this specification
    Then the specification service completes this request

  @r27
  Scenario: `work decision` writes a decision in the kind form and the decisions index
    Given a design-decision d1
    When the person enters the design-decision d1
    Then the decisions service keeps the design-decision d2
    And the design-decision d2 conforms to the kind form
    And the decisions service keeps this decisions index

  @r28
  Scenario: A layout file's spec folder holds an entered design-decision
    Given a spec folder s1
    And a layout file l1
    And the layout file l1 has the spec folder s1
    And a context folder c1
    And the context folder c1 holds the layout file l1
    And a design-decision d1
    When the person enters the design-decision d1
    Then the layout file l1 has the spec folder s2
    And the decisions service keeps the design-decision d2
    And the spec folder s2 holds the design-decision d2

  @r29
  Scenario: `work decision` refuses a foundation that is no universal condition
    Given a foundation f1
    And the foundation f1 refers to no universal condition
    And a design-decision d1
    When the person enters the design-decision d1 with the foundation f1
    Then the decisions service refuses this request
    And the decisions service names the foundation f1

  @r30
  Scenario: `work decision --amend` refuses a foundation that is no universal condition
    Given a foundation f1
    And the foundation f1 refers to no universal condition
    And a design-decision d1
    When the person amends the design-decision d1 with the foundation f1
    Then the decisions service refuses this request
    And the decisions service names the foundation f1

  @r31
  Scenario: The check fails a decision that rests on what is no universal condition
    Given a foundation f1
    And the foundation f1 refers to no universal condition
    And a design-decision d1
    And the design-decision d1 has the foundation f1
    When the person validates this specification
    Then the specification service fails this check
    And the specification service names the design-decision d1
    And the specification service names the foundation f1

  @r32
  Scenario: `work decision` keeps a foundation that is a universal condition
    Given a foundation f1
    And a universal condition u1
    And the foundation f1 refers to the universal condition u1
    And a design-decision d1
    When the person enters the design-decision d1 with the foundation f1
    Then the decisions service keeps the design-decision d2
    And the design-decision d2 verifies the universal condition u1
    And the decisions service keeps this decisions index

  @r33
  Scenario: `work decision --item` commits the decision citing the item
    Given a design-decision d1
    And an item i1
    When the person enters the design-decision d1 with the item i1
    Then the decisions service keeps the kept change k1
    And the kept change k1 cites the item i1
    And the decisions service keeps the design-decision d1

  @r34
  Scenario: Reading a design-decision gives its whole text
    Given a session s1
    And a design-decision d1
    When the session s1 reads the design-decision d1
    Then the decisions service returns the design-decision d1

  @r37
  Scenario: Listing the judgement decisions gives them in the order of their numbers
    Given a session s1
    And a design-decision d1
    And the tier of the design-decision d1 is `judgement`
    And the status of the design-decision d1 is `accepted`
    And the decision number of the design-decision d1 is `2`
    And a design-decision d2
    And the tier of the design-decision d2 is `judgement`
    And the status of the design-decision d2 is `accepted`
    And the decision number of the design-decision d2 is `3`
    And a design-decision d3
    And the tier of the design-decision d3 is `judgement`
    And the status of the design-decision d3 is `accepted`
    And the decision number of the design-decision d3 is `1`
    When the session s1 lists the judgement decisions
    Then the decisions service returns the design-decision d1
    And the decisions service returns the design-decision d2
    And the decisions service returns the design-decision d3
    And the decisions service returns every design-decision, ordered by decision number, in ascending order

  @r38
  Scenario: Reading a design-decision that does not exist is refused, naming it
    Given a design-decision d1
    And the design-decision d1 does not exist
    And a session s1
    When the session s1 reads the design-decision d1
    Then the decisions service refuses this request
    And the decisions service names the design-decision d1

  @r39
  Scenario: The test of a check decision that passed at the same commit is not run again, its verdict given
    Given a design-decision d1
    And the tier of the design-decision d1 is `check`
    And a test t1
    And the test t1 enforces the design-decision d1
    And a head h1
    And this repository has the head h1
    And a check result c1
    And the check result c1 is for the head h1
    And the test t1 has the check result c1
    And this repository holds no uncommitted change
    And a decisions index d2
    And this repository has the decisions index d2
    And a test run t2
    And the test run t2 selects the test t1
    When the person rebuilds the decisions index d2 with the audit
    Then the decisions service returns the verdict of the test t1
    And the decisions service does not keep the test run t2

  @r40
  Scenario: The test of a check decision is run while a change is uncommitted
    Given a design-decision d1
    And the tier of the design-decision d1 is `check`
    And a test t1
    And the test t1 enforces the design-decision d1
    And an uncommitted change u1
    And this repository holds the uncommitted change u1
    And a decisions index d2
    And this repository has the decisions index d2
    When the person rebuilds the decisions index d2 with the audit
    Then the decisions service keeps the test run t2
    And the test run t2 selects the test t1
    And the decisions service returns the verdict of the test t1

  @r41
  Scenario: The test of a check decision that has not passed at the commit is run
    Given a design-decision d1
    And the tier of the design-decision d1 is `check`
    And a test t1
    And the test t1 enforces the design-decision d1
    And no check result of the test t1 is for a head of this repository
    And a decisions index d2
    And this repository has the decisions index d2
    When the person rebuilds the decisions index d2 with the audit
    Then the decisions service keeps the test run t2
    And the test run t2 selects the test t1
    And the decisions service returns the verdict of the test t1

  @r42
  Scenario: Reading a design-decision by its short name gives its whole text
    Given a short name s2
    And a design-decision d1
    And the short name s2 identifies the design-decision d1
    And a session s1
    When the session s1 reads the short name s2
    Then the decisions service returns the design-decision d1

  @r43
  Scenario: Listing the judgement decisions gives the short name and the summary of each accepted one
    Given a design-decision d1
    And the tier of the design-decision d1 is `judgement`
    And the status of the design-decision d1 is `accepted`
    And a session s1
    And a short name s2
    And the design-decision d1 has the short name s2
    And a summary s3
    And the design-decision d1 has the summary s3
    When the session s1 lists the judgement decisions
    Then the decisions service returns the short name s2
    And the decisions service returns the summary s3

  @r44
  Scenario: The list of the judgement decisions is short enough for an agent to see whole
    Given a session s1
    When the session s1 lists the judgement decisions
    Then the decisions service returns the judgement list j1
    And the judgement list j1 does not exceed the answer limit

  @r45
  Scenario: Reading a short name that fits no design-decision is refused, naming it
    Given a short name s2
    And the short name s2 identifies no design-decision
    And a session s1
    When the session s1 reads the short name s2
    Then the decisions service refuses this request
    And the decisions service names the short name s2

  @r46
  Scenario: A design-decision entered for any code says so
    Given a design-decision d1
    When the person enters the design-decision d1 with the audience `any code`
    Then the decisions service keeps the design-decision d2
    And the audience of the design-decision d2 is `any code`
    And the decisions service keeps this decisions index

  @r47
  Scenario: An accepted design-decision amended to be for any code says so
    Given a design-decision d1
    And the status of the design-decision d1 is `accepted`
    When the person amends the design-decision d1 with the audience `any code`
    Then the decisions service sets the audience of the design-decision d1 to `any code`
    And the decisions service keeps this decisions index
