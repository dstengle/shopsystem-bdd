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
