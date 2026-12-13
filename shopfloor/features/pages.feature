# generated from spec/capabilities/pages.md by features generate; do not edit
Feature: Pages
  Narrator: the person

  @g1 @r1
  Scenario: An artifact opened by its name gives its page with its kind, its title and its whole text
    Given an artifact name a1
    And a text t1
    And the artifact name a1 identifies the text t1
    And an artifact kind a2
    And the text t1 has the artifact kind a2
    And an artifact title a3
    And the text t1 has the artifact title a3
    When the person opens the artifact name a1
    Then the pages service changes nothing
    And the pages service returns the page p1
    And the page p1 holds the text t1
    And the pages service returns the artifact name a1
    And the pages service returns the artifact kind a2
    And the pages service returns the artifact title a3

  @g2 @r2
  Scenario: The page of an artifact that has a status gives its status
    Given an artifact status a1
    And a text t1
    And the text t1 has the artifact status a1
    And an artifact name a2
    And the artifact name a2 identifies the text t1
    When the person opens the artifact name a2
    Then the pages service returns the page p1
    And the page p1 holds the artifact status a1

  @g3 @r3
  Scenario: The page of a requirement links the capability it is in
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And an artifact name a1
    And the artifact name a1 identifies the requirement r1
    When the person opens the artifact name a1
    Then the pages service returns the link l1
    And the link l1 is for the capability c1

  @g4 @r4
  Scenario: The page of an artifact links each artifact its text names
    Given an artifact mention a1
    And a text t1
    And the artifact mention a1 identifies the text t1
    And a text t2
    And the text t2 holds the artifact mention a1
    And an artifact name a2
    And the artifact name a2 identifies the text t2
    When the person opens the artifact name a2
    Then the pages service returns the link l1
    And the link l1 is for the artifact mention a1

  @g5 @r5
  Scenario: A name of nothing the shop holds is no link on a page
    Given an artifact mention a1
    And the artifact mention a1 identifies no text
    And a text t1
    And the text t1 holds the artifact mention a1
    And an artifact name a2
    And the artifact name a2 identifies the text t1
    And a link l1
    And the link l1 is for the artifact mention a1
    When the person opens the artifact name a2
    Then the pages service does not return the link l1

  @g6 @r6
  Scenario: A name of nothing the shop holds is not opened
    Given an artifact name a1
    And the artifact name a1 identifies no text
    When the person opens the artifact name a1
    Then the pages service refuses this request
    And the pages service names the artifact name a1

  @g7 @r7
  Scenario: The page of an artifact links back to each other artifact that names it
    Given an artifact mention a1
    And an artifact name a2
    And the artifact mention a1 stands for the artifact name a2
    And a text t1
    And the text t1 holds the artifact mention a1
    And the artifact name a2 does not identify the text t1
    When the person opens the artifact name a2
    Then the pages service returns the link back l1
    And the link back l1 is for the text t1

  @g8 @r8
  Scenario: The page of an item links each requirement it holds
    Given a requirement r1
    And an item i1
    And the item i1 holds the requirement r1
    And an artifact name a1
    And the artifact name a1 identifies the item i1
    When the person opens the artifact name a1
    Then the pages service returns the link l1
    And the link l1 is for the requirement r1

  @g9 @r9
  Scenario: The page of a requirement links back to the item that holds it
    Given a requirement r1
    And an item i1
    And the item i1 holds the requirement r1
    And an artifact name a1
    And the artifact name a1 identifies the requirement r1
    When the person opens the artifact name a1
    Then the pages service returns the link back l1
    And the link back l1 is for the item i1

  @g10 @r10
  Scenario: The page of a Python file links, beside each passage, the item whose commit last changed it
    Given a passage p2
    And a Python file p1
    And the Python file p1 holds the passage p2
    And a kept change k1
    And the kept change k1 writes the passage p2
    And an item i1
    And the kept change k1 cites the item i1
    And an artifact name a1
    And the artifact name a1 identifies the Python file p1
    When the person opens the artifact name a1
    Then the pages service returns the link l1
    And the link l1 is for the item i1
    And the link l1 marks the passage p2

  @g11 @r11
  Scenario: A passage whose last commit names no item has no link beside it
    Given a passage p2
    And a Python file p1
    And the Python file p1 holds the passage p2
    And no kept change writes the passage p2
    And an artifact name a1
    And the artifact name a1 identifies the Python file p1
    And a link l1
    And the link l1 marks the passage p2
    When the person opens the artifact name a1
    Then the pages service does not return the link l1

  @g12 @r12
  Scenario: The page of an item links each Python file its commits changed
    Given a kept change k1
    And a Python file p1
    And the kept change k1 touches the Python file p1
    And an item i1
    And the kept change k1 cites the item i1
    And an artifact name a1
    And the artifact name a1 identifies the item i1
    When the person opens the artifact name a1
    Then the pages service returns the link l1
    And the link l1 is for the Python file p1

  @g13 @r13
  Scenario: The page of a capability links each requirement it has
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And an artifact name a1
    And the artifact name a1 identifies the capability c1
    When the person opens the artifact name a1
    Then the pages service returns the link l1
    And the link l1 is for the requirement r1

  @g14 @r14
  Scenario: The page of a capability marks each requirement that is not built
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And the progress of the requirement r1 is `unbuilt`
    And an artifact name a1
    And the artifact name a1 identifies the capability c1
    When the person opens the artifact name a1
    Then the unbuilt mark u1 is for the requirement r1
    And the pages service returns the page p1
    And the page p1 has the unbuilt mark u1

  @g15 @r15
  Scenario: The page of a capability does not mark a requirement that is built
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And the progress of the requirement r1 is `built`
    And an artifact name a1
    And the artifact name a1 identifies the capability c1
    And an unbuilt mark u1
    And the unbuilt mark u1 is for the requirement r1
    When the person opens the artifact name a1
    Then the pages service does not return the unbuilt mark u1

  @g16 @r16
  Scenario: The page of a capability says how many requirements it has and how many are built
    Given an artifact name a1
    And a capability c1
    And the artifact name a1 identifies the capability c1
    And a requirement r1
    And the capability c1 has the requirement r1
    And a requirement r2
    And the capability c1 has the requirement r2
    And a requirement r3
    And the capability c1 has the requirement r3
    And the progress of the requirement r3 is `built`
    And a requirement r4
    And the capability c1 has the requirement r4
    And the progress of the requirement r4 is `built`
    When the person opens the artifact name a1
    Then the pages service returns the number of requirements of the capability c1
    And the pages service returns the number of requirements of the capability c1 whose progress is `built`

  @g17 @r17
  Scenario: The page of a capability says the statement of each job it serves
    Given a requirement group r1
    And a capability c1
    And the capability c1 has the requirement group r1
    And a job j1
    And the requirement group r1 serves the job j1
    And a job statement j2
    And the job j1 has the job statement j2
    And an artifact name a1
    And the artifact name a1 identifies the capability c1
    When the person opens the artifact name a1
    Then the pages service returns the page p1
    And the page p1 holds the job statement j2
