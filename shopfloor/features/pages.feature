# generated from spec/capabilities/pages.md by features generate; do not edit
Feature: Pages
  Narrator: the person

  @r2
  Scenario: The page of an artifact that has a status gives its status
    Given an artifact status a1
    And a text t1
    And the text t1 has the artifact status a1
    And an artifact name a2
    And the artifact name a2 identifies the text t1
    When the person opens the artifact name a2
    Then the pages service returns the page p1
    And the page p1 holds the artifact status a1

  @r3
  Scenario: The page of a requirement links the capability it is in
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And an artifact name a1
    And the artifact name a1 identifies the requirement r1
    When the person opens the artifact name a1
    Then the pages service returns the link l1
    And the link l1 is for the capability c1

  @r4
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

  @r5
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

  @r7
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

  @r8
  Scenario: The page of an item links each requirement it holds
    Given a requirement r1
    And an item i1
    And the item i1 holds the requirement r1
    And an artifact name a1
    And the artifact name a1 identifies the item i1
    When the person opens the artifact name a1
    Then the pages service returns the link l1
    And the link l1 is for the requirement r1

  @r9
  Scenario: The page of a requirement links back to the item that holds it
    Given a requirement r1
    And an item i1
    And the item i1 holds the requirement r1
    And an artifact name a1
    And the artifact name a1 identifies the requirement r1
    When the person opens the artifact name a1
    Then the pages service returns the link back l1
    And the link back l1 is for the item i1

  @r10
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

  @r11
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

  @r12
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

  @r13
  Scenario: The page of a capability links each requirement it has
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And an artifact name a1
    And the artifact name a1 identifies the capability c1
    When the person opens the artifact name a1
    Then the pages service returns the link l1
    And the link l1 is for the requirement r1

  @r14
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

  @r15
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

  @r16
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

  @r18
  Scenario: The front page links each started epic
    Given an epic e1
    And the status of the epic e1 is `started`
    When the person opens this front page
    Then the pages service returns the link l1
    And the link l1 is for the epic e1

  @r19
  Scenario: The front page links the batch that is open
    Given a batch b1
    And the status of the batch b1 is not `merged`
    And the status of the batch b1 is not `abandoned`
    When the person opens this front page
    Then the pages service returns the link l1
    And the link l1 is for the batch b1

  @r20
  Scenario: The front page links each ready item
    Given an item i1
    And the status of the item i1 is `ready`
    When the person opens this front page
    Then the pages service returns the link l1
    And the link l1 is for the item i1

  @r21
  Scenario: The front page says what the product is for and who it is for
    Given a product p1
    And this shop has the product p1
    And a purpose p2
    And the product p1 has the purpose p2
    And a product actor p4
    And the product p1 holds the product actor p4
    And a product actor p5
    And the product p1 holds the product actor p5
    And a product actor p6
    And the product p1 does not hold the product actor p6
    When the person opens this front page
    Then the pages service returns the page p3
    And the page p3 holds the product p1
    And the pages service returns the purpose p2
    And the pages service returns the product actor p4
    And the pages service returns the product actor p5
    And the pages service does not return the product actor p6

  @r22
  Scenario: The front page says each job of the product in its own statement
    Given a product p1
    And this shop has the product p1
    And a job j1
    And the product p1 holds the job j1
    And a job statement j2
    And a page p2
    When the person opens this front page
    Then the job j1 has the job statement j2
    And the pages service returns the page p2
    And the page p2 holds the job statement j2

  @r25
  Scenario: The front page of a shop with no product links its capabilities
    Given this shop has no product
    And a capability c1
    And the status of the capability c1 is `live`
    When the person opens this front page
    Then the pages service returns the link l1
    And the link l1 is for the capability c1

  @r26
  Scenario: The page of a requirement gives its scenario and links the test module that runs it
    Given a requirement id r2
    And a requirement r1
    And the requirement r1 has the requirement id r2
    And a scenario s1
    And the scenario s1 refers to the requirement id r2
    And a binding b1
    And a test module t1
    And the test module t1 has the binding b1
    And the binding b1 binds the scenario s1
    And an artifact name a1
    And the artifact name a1 identifies the requirement r1
    When the person opens the artifact name a1
    Then the pages service returns the page p1
    And the page p1 holds the scenario s1
    And the pages service returns the link l1
    And the link l1 is for the test module t1

  @r27
  Scenario: The page of a requirement links the item and the batch that brought it, apart from what only names it
    Given a requirement r1
    And an item i1
    And the item i1 holds the requirement r1
    And a batch b1
    And the batch b1 holds the item i1
    And the status of the batch b1 is `merged`
    And an artifact name a1
    And the artifact name a1 identifies the requirement r1
    When the person opens the artifact name a1
    Then the pages service returns the link l1
    And the link l1 is for the item i1
    And the pages service returns the link l2
    And the link l2 is for the batch b1

  @r28
  Scenario: The page of a requirement links each Python file the commits of its item changed
    Given a requirement r1
    And an item i1
    And the item i1 holds the requirement r1
    And a kept change k1
    And a Python file p1
    And the kept change k1 touches the Python file p1
    And the kept change k1 cites the item i1
    And an artifact name a1
    And the artifact name a1 identifies the requirement r1
    When the person opens the artifact name a1
    Then the pages service returns the page p2
    And the page p2 holds the requirement r1
    And the pages service returns the link l1
    And the link l1 is for the Python file p1

  @r29
  Scenario: The page of a requirement links the requirement it replaced
    Given a requirement r1
    And a requirement id r2
    And the requirement r1 retires the requirement id r2
    And an artifact name a1
    And the artifact name a1 identifies the requirement r1
    When the person opens the artifact name a1
    Then the pages service returns the link l1
    And the link l1 is for the requirement id r2

  @r30
  Scenario: The page of a replaced requirement links the requirement in its place
    Given a requirement r1
    And a requirement id r2
    And the requirement r1 retires the requirement id r2
    And an artifact name a1
    And the artifact name a1 stands for the requirement id r2
    When the person opens the artifact name a1
    Then the pages service returns the link l1
    And the link l1 is for the requirement r1

  @r31
  Scenario: The page of a retired requirement gives its own words and links the capability that retires it
    Given a requirement id r2
    And a requirement r1
    And the requirement r1 has the requirement id r2
    And a capability c1
    And the capability c1 withdraws the requirement id r2
    And an artifact name a1
    And the artifact name a1 identifies the requirement r1
    When the person opens the artifact name a1
    Then the pages service returns the link l1
    And the link l1 is for the capability c1
    And the pages service returns the page p1
    And the page p1 holds the requirement r1

  @r32
  Scenario: A search links each artifact the search phrase matches with its kind and its title
    Given a search phrase s1
    And a text t1
    And the search phrase s1 matches the text t1
    And an artifact kind a1
    And the text t1 has the artifact kind a1
    And an artifact title a2
    And the text t1 has the artifact title a2
    When the person searches the pages for the search phrase s1
    Then the pages service returns the search box s2
    And the search box s2 holds the search phrase s1
    And the pages service returns the search result s3
    And the search result s3 is for the text t1
    And the pages service returns the artifact kind a1
    And the pages service returns the artifact title a2

  @r33
  Scenario: A search that matches nothing says so
    Given a search phrase s1
    And the search phrase s1 matches no text
    When the person searches the pages for the search phrase s1
    Then the pages service returns the search box s2
    And the search box s2 holds the search phrase s1
    And the pages service returns `no matches`

  @r34
  Scenario: A name of nothing the shop holds is not opened and is offered as a search
    Given an artifact name a1
    And the artifact name a1 identifies no text
    When the person opens the artifact name a1
    Then the pages service refuses this request
    And the pages service names the artifact name a1
    And the pages service returns the search box s1
    And the search box s1 holds the artifact name a1
    And the pages service returns the link l1
    And the link l1 is for this front page

  @r36
  Scenario: The page of an epic links each of its items with its title and its status
    Given an item i1
    And an epic e1
    And the epic e1 holds the item i1
    And an artifact name a1
    And the artifact name a1 identifies the epic e1
    And a title t1
    And the item i1 has the title t1
    When the person opens the artifact name a1
    Then the pages service returns the link l1
    And the link l1 is for the item i1
    And the pages service returns the title t1
    And the pages service returns the status of the item i1

  @r37
  Scenario: The page of an epic gives the items still to deliver before the delivered ones
    Given an item i1
    And an epic e1
    And the epic e1 holds the item i1
    And the status of the item i1 is not `delivered`
    And the status of the item i1 is not `refused`
    And the status of the item i1 is not `withdrawn`
    And an item i2
    And the status of the item i2 is `delivered`
    And the epic e1 holds the item i2
    And an artifact name a1
    And the artifact name a1 identifies the epic e1
    When the person opens the artifact name a1
    Then the status of the item i2 is `delivered`
    And the item i1 precedes the item i2
    And the pages service returns the item i2

  @r38
  Scenario: The page of an epic gives the withdrawn and the refused items last (case 1)
    Given an item i1
    And an epic e1
    And the epic e1 holds the item i1
    And the status of the item i1 is `refused`
    And an artifact name a1
    And the artifact name a1 identifies the epic e1
    And an item i2
    And the epic e1 holds the item i2
    And the status of the item i2 is not `withdrawn`
    And the status of the item i2 is not `refused`
    And an item i3
    And the epic e1 holds the item i3
    And the status of the item i3 is not `withdrawn`
    And the status of the item i3 is not `refused`
    And an item i4
    And the status of the item i4 is not `withdrawn`
    And the status of the item i4 is not `refused`
    And the epic e1 does not hold the item i4
    When the person opens the artifact name a1
    Then the item i2 precedes the item i1
    And the item i3 precedes the item i1
    And the item i4 does not precede the item i1
    And the pages service returns the item i1

  @r38
  Scenario: The page of an epic gives the withdrawn and the refused items last (case 2)
    Given an item i1
    And an epic e1
    And the epic e1 holds the item i1
    And the status of the item i1 is `withdrawn`
    And an artifact name a1
    And the artifact name a1 identifies the epic e1
    And an item i2
    And the epic e1 holds the item i2
    And the status of the item i2 is not `withdrawn`
    And the status of the item i2 is not `refused`
    And an item i3
    And the epic e1 holds the item i3
    And the status of the item i3 is not `withdrawn`
    And the status of the item i3 is not `refused`
    And an item i4
    And the status of the item i4 is not `withdrawn`
    And the status of the item i4 is not `refused`
    And the epic e1 does not hold the item i4
    When the person opens the artifact name a1
    Then the item i2 precedes the item i1
    And the item i3 precedes the item i1
    And the item i4 does not precede the item i1
    And the pages service returns the item i1

  @r39
  Scenario: The page of an epic says how many items it has and how many are delivered
    Given an artifact name a1
    And an epic e1
    And the artifact name a1 identifies the epic e1
    And an item i1
    And the epic e1 holds the item i1
    And the status of the item i1 is not `withdrawn`
    And the status of the item i1 is not `refused`
    And an item i2
    And the epic e1 holds the item i2
    And the status of the item i2 is not `withdrawn`
    And the status of the item i2 is not `refused`
    And an item i3
    And the epic e1 holds the item i3
    And the status of the item i3 is `delivered`
    And an item i4
    And the epic e1 holds the item i4
    And the status of the item i4 is `delivered`
    When the person opens the artifact name a1
    Then the pages service returns the number of items in the epic e1 whose status is not `withdrawn` whose status is not `refused`
    And the pages service returns the number of items in the epic e1 whose status is `delivered`

  @r41
  Scenario: An old number in a note of an item's renumbering is no link on the page of the item
    Given a shaping note s1
    And an item i1
    And the item i1 has the shaping note s1
    And an old number o1
    And the shaping note s1 holds the old number o1
    And an artifact name a1
    And the artifact name a1 identifies the item i1
    And a link l1
    And the link l1 is for the old number o1
    When the person opens the artifact name a1
    Then the pages service does not return the link l1

  @r42
  Scenario: An old number in a note of an item's renumbering gives no link back on the page of the requirement that has the number now
    Given a shaping note s1
    And an item i1
    And the item i1 has the shaping note s1
    And an old number o1
    And an artifact name a1
    And the old number o1 stands for the artifact name a1
    And the shaping note s1 holds the old number o1
    And the artifact name a1 identifies no requirement in the item i1
    And no artifact mention in the item i1 stands for the artifact name a1
    And a link back l1
    And the link back l1 is for the item i1
    When the person opens the artifact name a1
    Then the pages service does not return the link back l1

  @r43
  Scenario: The front page links each capability beside its purpose, with how many requirements it has and how many are not built
    Given a capability c1
    And the status of the capability c1 is `live`
    And a purpose p1
    And a page p2
    And a requirement r1
    And the capability c1 has the requirement r1
    And a requirement r2
    And the capability c1 has the requirement r2
    And a requirement r3
    And the capability c1 has the requirement r3
    And the progress of the requirement r3 is `unbuilt`
    And a requirement r4
    And the capability c1 has the requirement r4
    And the progress of the requirement r4 is `unbuilt`
    When the person opens this front page
    Then the capability c1 has the purpose p1
    And the pages service returns the page p2
    And the page p2 holds the purpose p1
    And the pages service returns the link l1
    And the link l1 is for the capability c1
    And the link l1 marks the purpose p1
    And the pages service returns the number of requirements of the capability c1
    And the pages service returns the number of requirements of the capability c1 whose progress is `unbuilt`

  @r45
  Scenario: The front page does not link a batch merged before the last five
    Given a batch b1
    And the status of the batch b1 is `merged`
    And a batch b2
    And the batch b1 precedes the batch b2
    And a batch b3
    And the batch b1 precedes the batch b3
    And a batch b4
    And the batch b1 precedes the batch b4
    And a batch b5
    And the batch b1 precedes the batch b5
    And a batch b6
    And the batch b1 precedes the batch b6
    And a link l1
    And the link l1 is for the batch b1
    When the person opens this front page
    Then the pages service does not return the link l1

  @r46
  Scenario: The front page links each item the last five merged batches delivered, with its title
    Given a batch b1
    And the status of the batch b1 is `merged`
    And a batch b2
    And the batch b1 precedes the batch b2
    And a batch b3
    And the batch b1 precedes the batch b3
    And a batch b4
    And the batch b1 precedes the batch b4
    And a batch b5
    And the batch b1 precedes the batch b5
    And an item i1
    And the batch b1 holds the item i1
    And the status of the item i1 is `delivered`
    And a title t1
    And the item i1 has the title t1
    When the person opens this front page
    Then the pages service returns the link l1
    And the link l1 is for the item i1
    And the pages service returns the title t1

  @r47
  Scenario: The front page of a shop with no product says that no product is described
    Given this shop has no product
    When the person opens this front page
    Then the pages service returns the page p1
    And the page p1 holds `no product`

  @r49
  Scenario: The page of a requirement links each quote its item cites, with the first words of the quote
    Given a requirement r1
    And an item i1
    And the item i1 holds the requirement r1
    And a quote q1
    And the item i1 cites the quote q1
    And an artifact name a1
    And the artifact name a1 identifies the requirement r1
    And an artifact title a2
    And the quote q1 has the artifact title a2
    When the person opens the artifact name a1
    Then the pages service returns the link l1
    And the link l1 is for the quote q1
    And the pages service returns the artifact title a2

  @r50
  Scenario: The page of a requirement links each design-decision its item cites, with its title
    Given a requirement r1
    And an item i1
    And the item i1 holds the requirement r1
    And a design-decision d1
    And the item i1 cites the design-decision d1
    And an artifact name a1
    And the artifact name a1 identifies the requirement r1
    And an artifact title a2
    And the design-decision d1 has the artifact title a2
    When the person opens the artifact name a1
    Then the pages service returns the link l1
    And the link l1 is for the design-decision d1
    And the pages service returns the artifact title a2

  @r51
  Scenario: The page of a requirement links each review of the batch that built it
    Given a requirement r1
    And an item i1
    And the item i1 holds the requirement r1
    And a batch b1
    And the batch b1 holds the item i1
    And the status of the batch b1 is `merged`
    And a review r2
    And the batch b1 has the review r2
    And an artifact name a1
    And the artifact name a1 identifies the requirement r1
    When the person opens the artifact name a1
    Then the pages service returns the link l1
    And the link l1 is for the review r2

  @r52
  Scenario: The page of a batch gives the status of the batch
    Given an artifact name a1
    And a batch b1
    And the artifact name a1 identifies the batch b1
    When the person opens the artifact name a1
    Then the pages service returns the status of the batch b1

  @r53
  Scenario: The page of a batch links each of its items with its title and its status
    Given an item i1
    And a batch b1
    And the batch b1 holds the item i1
    And an artifact name a1
    And the artifact name a1 identifies the batch b1
    And a title t1
    And the item i1 has the title t1
    When the person opens the artifact name a1
    Then the pages service returns the link l1
    And the link l1 is for the item i1
    And the pages service returns the title t1
    And the pages service returns the status of the item i1

  @r55
  Scenario: The page of a batch gives each item that waits on the person with its question
    Given an item i1
    And a batch b1
    And the batch b1 holds the item i1
    And the status of the item i1 is `needs-input`
    And an artifact name a1
    And the artifact name a1 identifies the batch b1
    And a question q1
    And the question q1 is on the item i1
    And a question q2
    And the question q2 is on the item i1
    And a question q3
    And the question q3 is not on the item i1
    When the person opens the artifact name a1
    Then the pages service returns the item i1
    And the pages service returns the question q1
    And the pages service returns the question q2
    And the pages service does not return the question q3

  @r56
  Scenario: The page of a batch whose items wait on nobody says that nothing waits on the person
    Given a batch b1
    And no item in the batch b1 whose status is `needs-input` exists
    And an artifact name a1
    And the artifact name a1 identifies the batch b1
    When the person opens the artifact name a1
    Then the pages service returns `nothing waits on the person`

  @r57
  Scenario: The work page of a shop with no open batch says that no batch is being built (case 1)
    Given a batch b1
    And the status of the batch b1 is `merged`
    When the person opens this work page
    Then the pages service changes nothing
    And the pages service returns the page p1
    And the page p1 holds `no batch being built`

  @r57
  Scenario: The work page of a shop with no open batch says that no batch is being built (case 2)
    Given a batch b1
    And the status of the batch b1 is `abandoned`
    When the person opens this work page
    Then the pages service changes nothing
    And the pages service returns the page p1
    And the page p1 holds `no batch being built`

  @r58
  Scenario: The work page links the batch being built with its status
    Given a batch b1
    And the status of the batch b1 is not `merged`
    And the status of the batch b1 is not `abandoned`
    When the person opens this work page
    Then the pages service changes nothing
    And the pages service returns the link l1
    And the link l1 is for the batch b1
    And the pages service returns the status of the batch b1

  @r59
  Scenario: The work page links each item of the batch being built with its title and its status
    Given a batch b1
    And the status of the batch b1 is not `merged`
    And the status of the batch b1 is not `abandoned`
    And an item i1
    And the batch b1 holds the item i1
    And a title t1
    And the item i1 has the title t1
    When the person opens this work page
    Then the pages service returns the link l1
    And the link l1 is for the item i1
    And the pages service returns the title t1
    And the pages service returns the status of the item i1

  @r61
  Scenario: The work page links each of the last three merged batches
    Given a batch b1
    And the status of the batch b1 is `merged`
    And a batch b2
    And the batch b1 precedes the batch b2
    And a batch b3
    And the batch b1 precedes the batch b3
    When the person opens this work page
    Then the pages service returns the link l1
    And the link l1 is for the batch b1

  @r72
  Scenario: A page shows each item that has a plain title by its plain title
    Given a plain title p1
    And an item i1
    And the item i1 has the plain title p1
    And a link l1
    And the link l1 is for the item i1
    And a page p2
    And the page p2 has the link l1
    And an artifact name a1
    And a plain title p3
    And a page p4
    When the person opens the artifact name a1
    Then the item i1 has the plain title p3
    And the pages service returns the page p4
    And the page p4 holds the plain title p3

  @r73
  Scenario: A page shows each item that has no plain title by its title
    Given an item i1
    And the item i1 has no plain title
    And a link l1
    And the link l1 is for the item i1
    And a page p1
    And the page p1 has the link l1
    And an artifact name a1
    And a title t1
    And a page p2
    When the person opens the artifact name a1
    Then the item i1 has the title t1
    And the pages service returns the page p2
    And the page p2 holds the title t1

  @r74
  Scenario: The page of an item gives its benefit
    Given a benefit b1
    And an item i1
    And the item i1 has the benefit b1
    And an artifact name a1
    And the artifact name a1 identifies the item i1
    And a benefit b2
    And a page p1
    When the person opens the artifact name a1
    Then the item i1 has the benefit b2
    And the pages service returns the page p1
    And the page p1 holds the benefit b2

  @r75
  Scenario: The front page links each of the last five merged batches with the day the merge commit of its branch was made
    Given a batch b1
    And the status of the batch b1 is `merged`
    And a batch b3
    And the batch b1 precedes the batch b3
    And a batch b4
    And the batch b1 precedes the batch b4
    And a batch b5
    And the batch b1 precedes the batch b5
    And a batch b6
    And the batch b1 precedes the batch b6
    And a branch b2
    And the batch b1 has the branch b2
    And a kept change k1
    And the kept change k1 merges the branch b2
    And a merge date m1
    And the kept change k1 has the merge date m1
    When the person opens this front page
    Then the pages service returns the link l1
    And the link l1 is for the batch b1
    And the pages service returns the merge date m1

  @r76
  Scenario: Each artifact that a range or a list of names names links back to the artifact that names it
    Given a mention list m1
    And an item i1
    And the item i1 holds the mention list m1
    And an artifact mention a1
    And an artifact name a2
    And the artifact mention a1 stands for the artifact name a2
    And the mention list m1 holds the artifact mention a1
    And the artifact name a2 does not identify the item i1
    When the person opens the artifact name a2
    Then the pages service returns the link back l1
    And the link back l1 is for the item i1

  @r77
  Scenario: The page of a requirement links each quote that a range or a list of quotes in its item names, with the first words of the quote
    Given a requirement r1
    And an item i1
    And the item i1 holds the requirement r1
    And a mention list m1
    And the item i1 holds the mention list m1
    And an artifact mention a1
    And the mention list m1 holds the artifact mention a1
    And a quote q1
    And the artifact mention a1 identifies the quote q1
    And an artifact name a2
    And the artifact name a2 identifies the requirement r1
    And an artifact title a3
    And the quote q1 has the artifact title a3
    When the person opens the artifact name a2
    Then the pages service returns the link l1
    And the link l1 is for the quote q1
    And the pages service returns the artifact title a3

  @r78
  Scenario: The page of a requirement links each design-decision that a list of decisions in its item names, with its title
    Given a requirement r1
    And an item i1
    And the item i1 holds the requirement r1
    And a mention list m1
    And the item i1 holds the mention list m1
    And an artifact mention a1
    And the mention list m1 holds the artifact mention a1
    And a design-decision d1
    And the artifact mention a1 identifies the design-decision d1
    And an artifact name a2
    And the artifact name a2 identifies the requirement r1
    And an artifact title a3
    And the design-decision d1 has the artifact title a3
    When the person opens the artifact name a2
    Then the pages service returns the link l1
    And the link l1 is for the design-decision d1
    And the pages service returns the artifact title a3

  @r79
  Scenario: The page of an item links each quote that a range or a list of quotes in the item names
    Given a mention list m1
    And an item i1
    And the item i1 holds the mention list m1
    And an artifact mention a1
    And the mention list m1 holds the artifact mention a1
    And a quote q1
    And the artifact mention a1 identifies the quote q1
    And an artifact name a2
    And the artifact name a2 identifies the item i1
    When the person opens the artifact name a2
    Then the pages service returns the link l1
    And the link l1 is for the quote q1

  @r80
  Scenario: The work page gives each item of a started epic still to deliver under its epic
    Given an epic e1
    And the status of the epic e1 is `started`
    And an item i1
    And the epic e1 holds the item i1
    And the status of the item i1 is not `delivered`
    And the status of the item i1 is not `refused`
    And the status of the item i1 is not `withdrawn`
    When the person opens this work page
    Then the pages service returns the item i1
    And the epic e1 holds the item i1
    And the pages service returns the epic e1

  @r81
  Scenario: The work page links each ready and each shaped item with its title (case 1)
    Given an item i1
    And the status of the item i1 is `ready`
    And a title t1
    And the item i1 has the title t1
    When the person opens this work page
    Then the pages service returns the link l1
    And the link l1 is for the item i1
    And the pages service returns the title t1

  @r81
  Scenario: The work page links each ready and each shaped item with its title (case 2)
    Given an item i1
    And the status of the item i1 is `shaped`
    And a title t1
    And the item i1 has the title t1
    When the person opens this work page
    Then the pages service returns the link l1
    And the link l1 is for the item i1
    And the pages service returns the title t1

  @r82
  Scenario: The work page gives the ready and the shaped items in the backlog's rank order (case 1)
    Given an item i1
    And the status of the item i1 is `ready`
    And an item i2
    And the item i1 follows the item i2
    When the person opens this work page
    Then the item i2 precedes the item i1
    And the pages service returns the item i2

  @r82
  Scenario: The work page gives the ready and the shaped items in the backlog's rank order (case 2)
    Given an item i1
    And the status of the item i1 is `shaped`
    And an item i2
    And the item i1 follows the item i2
    When the person opens this work page
    Then the item i2 precedes the item i1
    And the pages service returns the item i2

  @r83
  Scenario: The work page gives the ready items before the shaped items
    Given an item i1
    And the status of the item i1 is `ready`
    And an item i2
    And the status of the item i2 is `shaped`
    When the person opens this work page
    Then the status of the item i2 is `shaped`
    And the status of the item i1 is `ready`
    And the item i1 precedes the item i2
    And the pages service returns the item i2

  @r86
  Scenario: The work page gives the delivered items newest first
    Given an item i1
    And the status of the item i1 is `delivered`
    And a batch b1
    And the batch b1 holds the item i1
    And a batch b2
    And the batch b2 precedes the batch b1
    And an item i2
    And the status of the item i2 is `delivered`
    And the batch b2 holds the item i2
    When the person opens this work page
    Then the batch b2 holds the item i2
    And the item i1 precedes the item i2
    And the pages service returns the item i2

  @r87
  Scenario: The front page links the work page
    When the person opens this front page
    Then the pages service returns the link l1
    And the link l1 is for this work page

  @r88
  Scenario: An artifact opened by its name gives its page with its kind, its title, its whole text and a link for the work page
    Given an artifact name a1
    And a text t1
    And the artifact name a1 identifies the text t1
    And an artifact kind a2
    And the text t1 has the artifact kind a2
    And an artifact title a3
    And the text t1 has the artifact title a3
    When the person opens the artifact name a1
    Then the pages service changes nothing
    And the pages service returns the link l1
    And the link l1 is for this work page
    And the pages service returns the page p1
    And the page p1 holds the text t1
    And the pages service returns the artifact name a1
    And the pages service returns the artifact kind a2
    And the pages service returns the artifact title a3

  @r89
  Scenario: The work page links each item the last five merged batches delivered with its title, its batch and the day its merge commit was made
    Given a batch b1
    And the status of the batch b1 is `merged`
    And a batch b3
    And the batch b1 precedes the batch b3
    And a batch b4
    And the batch b1 precedes the batch b4
    And a batch b5
    And the batch b1 precedes the batch b5
    And a batch b6
    And the batch b1 precedes the batch b6
    And an item i1
    And the batch b1 holds the item i1
    And the status of the item i1 is `delivered`
    And a branch b2
    And the batch b1 has the branch b2
    And a kept change k1
    And the kept change k1 merges the branch b2
    And a title t1
    And the item i1 has the title t1
    And a merge date m1
    And the kept change k1 has the merge date m1
    When the person opens this work page
    Then the pages service returns the link l1
    And the link l1 is for the item i1
    And the pages service returns the title t1
    And the pages service returns the link l2
    And the link l2 is for the batch b1
    And the pages service returns the merge date m1

  @r90
  Scenario: The page of an item shows each note under its Notes as an entry of its own, in the order the notes were written
    Given a shaping note s1
    And an item i1
    And the item i1 has the shaping note s1
    And an artifact name a1
    And the artifact name a1 identifies the item i1
    And a note entry n2
    And a shaping note s2
    And the item i1 has the shaping note s2
    And the shaping note s1 precedes the shaping note s2
    And the note entry n2 is for the shaping note s2
    And a note entry n3
    And a shaping note s3
    And the item i1 has the shaping note s3
    And the shaping note s1 precedes the shaping note s3
    And the note entry n3 is for the shaping note s3
    And a note entry n4
    And a shaping note s4
    And the item i1 has the shaping note s4
    And the shaping note s1 precedes the shaping note s4
    And the note entry n4 is not for the shaping note s4
    When the person opens the artifact name a1
    Then the note entry n1 is for the shaping note s1
    And the note entry n1 precedes the note entry n2
    And the note entry n1 precedes the note entry n3
    And the note entry n1 does not precede the note entry n4
    And the pages service returns the page p1
    And the page p1 has the note entry n1

  @r91
  Scenario: The page of a capability says the statement of each job a requirement of it serves
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And a job j1
    And the requirement r1 serves the job j1
    And a job statement j2
    And the job j1 has the job statement j2
    And an artifact name a1
    And the artifact name a1 identifies the capability c1
    When the person opens the artifact name a1
    Then the pages service returns the page p1
    And the page p1 holds the job statement j2

  @r92
  Scenario: The front page links, beside each job, each capability a requirement of which serves it
    Given a product p1
    And this shop has the product p1
    And a job j1
    And the product p1 holds the job j1
    And a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And the requirement r1 serves the job j1
    When the person opens this front page
    Then the job j1 has the job statement j2
    And the pages service returns the link l1
    And the link l1 is for the capability c1
    And the link l1 marks the job statement j2

  @r93
  Scenario: The page of a requirement says the statement of each job it serves
    Given a requirement r1
    And a job j1
    And the requirement r1 serves the job j1
    And a job statement j2
    And the job j1 has the job statement j2
    And an artifact name a1
    And the artifact name a1 identifies the requirement r1
    When the person opens the artifact name a1
    Then the pages service returns the page p1
    And the page p1 holds the job statement j2

  @r94
  Scenario: A number a later note of an item's renumbering has as an old number is no link on the page of the item
    Given a shaping note s1
    And an item i1
    And the item i1 has the shaping note s1
    And an old number o1
    And an artifact name a1
    And the old number o1 stands for the artifact name a1
    And the shaping note s1 holds the old number o1
    And a shaping note s2
    And the item i1 has the shaping note s2
    And an old number o2
    And the old number o2 stands for the artifact name a1
    And the shaping note s2 holds the old number o2
    And the shaping note s1 precedes the shaping note s2
    And an artifact name a2
    And the artifact name a2 identifies the item i1
    And a link l1
    And the link l1 is for the old number o2
    When the person opens the artifact name a2
    Then the pages service does not return the link l1

  @r95
  Scenario: The data of the work page conforms to its form and gives every list of the page, changing nothing
    Given a work list w1
    And this work page has the work list w1
    And a work list w2
    And this work page has the work list w2
    And a work list w3
    And this work page does not have the work list w3
    When the person reads the data of this work page
    Then the pages service changes nothing
    And the pages service returns the data object d1
    And the data object d1 conforms to the data object form
    And the pages service returns the work list w1
    And the pages service returns the work list w2
    And the pages service does not return the work list w3

  @r96
  Scenario: The data of the work page gives the items of each list in the order the page has them
    Given a work list w1
    And this work page has the work list w1
    And an item i1
    And the work list w1 holds the item i1
    And an item i2
    And the work list w1 holds the item i2
    And the item i1 precedes the item i2
    When the person reads the data of this work page
    Then the item i1 precedes the item i2
    And the pages service returns the item i2

  @r97
  Scenario: The data of the work page gives each ready and each shaped item with its title, its status and its epic (case 1)
    Given an item i1
    And the status of the item i1 is `ready`
    And a title t1
    And the item i1 has the title t1
    And an epic e1
    And the epic e1 holds the item i1
    And an epic e2
    And the epic e2 holds the item i1
    And an epic e3
    And the epic e3 does not hold the item i1
    When the person reads the data of this work page
    Then the pages service returns the item i1
    And the pages service returns the title t1
    And the pages service returns the status of the item i1
    And the pages service returns the epic e1
    And the pages service returns the epic e2
    And the pages service does not return the epic e3

  @r97
  Scenario: The data of the work page gives each ready and each shaped item with its title, its status and its epic (case 2)
    Given an item i1
    And the status of the item i1 is `shaped`
    And a title t1
    And the item i1 has the title t1
    And an epic e1
    And the epic e1 holds the item i1
    And an epic e2
    And the epic e2 holds the item i1
    And an epic e3
    And the epic e3 does not hold the item i1
    When the person reads the data of this work page
    Then the pages service returns the item i1
    And the pages service returns the title t1
    And the pages service returns the status of the item i1
    And the pages service returns the epic e1
    And the pages service returns the epic e2
    And the pages service does not return the epic e3

  @r98
  Scenario: The data of the work page gives each started epic with its title and its items still to deliver
    Given an epic e1
    And the status of the epic e1 is `started`
    And an item i1
    And the epic e1 holds the item i1
    And the status of the item i1 is not `delivered`
    And the status of the item i1 is not `refused`
    And the status of the item i1 is not `withdrawn`
    And a title t1
    And the epic e1 has the title t1
    And a title t2
    And the item i1 has the title t2
    When the person reads the data of this work page
    Then the pages service returns the epic e1
    And the pages service returns the title t1
    And the pages service returns the item i1
    And the pages service returns the title t2
    And the pages service returns the status of the item i1

  @r99
  Scenario: The data of the work page gives the batch being built with its title, its status, its pull request and its items
    Given a batch b1
    And the status of the batch b1 is not `merged`
    And the status of the batch b1 is not `abandoned`
    And an artifact title a1
    And the batch b1 has the artifact title a1
    And a proposed change p1
    And the batch b1 has the proposed change p1
    And a proposed change p2
    And the batch b1 has the proposed change p2
    And a proposed change p3
    And the batch b1 does not have the proposed change p3
    And an item i1
    And the batch b1 holds the item i1
    And an item i2
    And the batch b1 holds the item i2
    And an item i3
    And the batch b1 does not hold the item i3
    And an item i4
    And the batch b1 holds the item i4
    And an item i5
    And the batch b1 holds the item i5
    And an item i6
    And the batch b1 holds the item i6
    And an item i7
    And the batch b1 holds the item i7
    When the person reads the data of this work page
    Then the pages service returns the batch b1
    And the pages service returns the artifact title a1
    And the pages service returns the status of the batch b1
    And the pages service returns the proposed change p1
    And the pages service returns the proposed change p2
    And the pages service does not return the proposed change p3
    And the pages service returns the item i1
    And the pages service returns the item i2
    And the pages service does not return the item i3
    And the pages service returns the title t1
    And the item i4 has the title t1
    And the pages service returns the title t2
    And the item i5 has the title t2
    And the pages service returns the status of the item i6
    And the pages service returns the status of the item i7

  @r100
  Scenario: The data of the work page gives each item the last five merged batches delivered with its title, its batch and the merge date
    Given a batch b1
    And the status of the batch b1 is `merged`
    And a batch b2
    And the batch b1 precedes the batch b2
    And a batch b3
    And the batch b1 precedes the batch b3
    And a batch b4
    And the batch b1 precedes the batch b4
    And a batch b5
    And the batch b1 precedes the batch b5
    And an item i1
    And the batch b1 holds the item i1
    And the status of the item i1 is `delivered`
    And a title t1
    And the item i1 has the title t1
    And a merge date m1
    And the batch b1 has the merge date m1
    And a merge date m2
    And the batch b1 has the merge date m2
    And a merge date m3
    And the batch b1 does not have the merge date m3
    When the person reads the data of this work page
    Then the pages service returns the item i1
    And the pages service returns the title t1
    And the pages service returns the batch b1
    And the pages service returns the merge date m1
    And the pages service returns the merge date m2
    And the pages service does not return the merge date m3

  @r101
  Scenario: The data of the work page gives each of the last three merged batches with its title and its merge date
    Given a batch b1
    And the status of the batch b1 is `merged`
    And a batch b2
    And the batch b1 precedes the batch b2
    And a batch b3
    And the batch b1 precedes the batch b3
    And an artifact title a1
    And the batch b1 has the artifact title a1
    And a merge date m1
    And the batch b1 has the merge date m1
    And a merge date m2
    And the batch b1 has the merge date m2
    And a merge date m3
    And the batch b1 does not have the merge date m3
    When the person reads the data of this work page
    Then the pages service returns the batch b1
    And the pages service returns the artifact title a1
    And the pages service returns the merge date m1
    And the pages service returns the merge date m2
    And the pages service does not return the merge date m3

  @r102
  Scenario: The work page is answered with the front end the plugin holds
    Given a front end f1
    And this work page has the front end f1
    When the person opens this work page
    Then the pages service returns the front end f1

  @r103
  Scenario: The work page says so when its data cannot be read
    Given this work page has no data object
    When the person opens this work page
    Then the pages service returns the page p1
    And the page p1 holds `work not read`

  @r104
  Scenario: The data of an artifact gives its kind, its name, its title, all its fields and its text, in the one form, changing nothing
    Given an artifact name a1
    And a text t1
    And the artifact name a1 identifies the text t1
    And an artifact kind a2
    And the text t1 has the artifact kind a2
    And an artifact title a3
    And the text t1 has the artifact title a3
    And an artifact field a5
    And the text t1 has the artifact field a5
    And an artifact field a6
    And the text t1 has the artifact field a6
    And an artifact field a7
    And the text t1 does not have the artifact field a7
    When the person reads the data of the artifact name a1
    Then the pages service changes nothing
    And the pages service returns the artifact data object a4
    And the artifact data object a4 conforms to the artifact data form
    And the pages service returns the text t1
    And the pages service returns the artifact name a1
    And the pages service returns the artifact kind a2
    And the pages service returns the artifact title a3
    And the pages service returns the artifact field a5
    And the pages service returns the artifact field a6
    And the pages service does not return the artifact field a7

  @r105
  Scenario: The data of an artifact that has a status gives its status
    Given an artifact status a1
    And a text t1
    And the text t1 has the artifact status a1
    And an artifact name a2
    And the artifact name a2 identifies the text t1
    When the person reads the data of the artifact name a2
    Then the pages service returns the artifact status a1

  @r106
  Scenario: The data of a name of nothing the shop holds is refused
    Given an artifact name a1
    And the artifact name a1 identifies no text
    When the person reads the data of the artifact name a1
    Then the pages service refuses this request
    And the pages service names the artifact name a1

  @r107
  Scenario: The data of an item gives where it came from, the chain of origins back to the first
    Given an origin o1
    And an item i1
    And the item i1 has the origin o1
    And an artifact name a1
    And the artifact name a1 identifies the item i1
    And an origin o2
    And the item i1 has the origin o2
    And an origin o3
    And the origin o2 leads back to the origin o3
    And an origin o4
    And the origin o2 leads back to the origin o4
    And an origin o5
    And the origin o2 does not lead back to the origin o5
    When the person reads the data of the artifact name a1
    Then the pages service returns the origin o2
    And the pages service returns the origin o3
    And the pages service returns the origin o4
    And the pages service does not return the origin o5

  @r108
  Scenario: The data of an artifact gives each connection with its kind and the name, kind, title and status of the connected thing
    Given a connection c1
    And a text t1
    And the text t1 has the connection c1
    And an artifact name a1
    And the artifact name a1 identifies the text t1
    And a connection kind c2
    And the connection c1 has the connection kind c2
    And an artifact name a2
    And the connection c1 has the artifact name a2
    And an artifact kind a3
    And the connection c1 has the artifact kind a3
    And an artifact title a4
    And the connection c1 has the artifact title a4
    And an artifact status a5
    And the connection c1 has the artifact status a5
    And an artifact status a6
    And the connection c1 has the artifact status a6
    And an artifact status a7
    And the connection c1 does not have the artifact status a7
    When the person reads the data of the artifact name a1
    Then the pages service returns the connection c1
    And the pages service returns the connection kind c2
    And the pages service returns the artifact name a2
    And the pages service returns the artifact kind a3
    And the pages service returns the artifact title a4
    And the pages service returns the artifact status a5
    And the pages service returns the artifact status a6
    And the pages service does not return the artifact status a7

  @r124
  Scenario: A text too long for one answer is shown by its first part, with how to get the next
    Given a text t1
    And the text t1 does not fit in the answer limit
    And a first part f1
    And the text t1 has the first part f1
    When the person shows the words of the text t1 without a text part
    Then the pages service returns the first part f1
    And the first part f1 has the next part n1
    And the pages service returns the part notice p1
    And the part notice p1 is for the next part n1

  @r125
  Scenario: A part of a text that is not the last says how to get the next
    Given a text part t1
    And a text t2
    And the text t2 has the text part t1
    And a next part n1
    And the text part t1 has the next part n1
    When the person shows the words of the text t2 with the text part t1
    Then the pages service returns the part notice p1
    And the part notice p1 is for the next part n1

  @r126
  Scenario: A listing too long for one answer is given by its first part, with how to get the next
    Given an artifact listing a1
    And the artifact listing a1 does not fit in the answer limit
    And a first part f1
    And the artifact listing a1 has the first part f1
    When the person reads the artifact listing a1 without a text part
    Then the pages service returns the first part f1
    And the first part f1 has the next part n1
    And the pages service returns the part notice p1
    And the part notice p1 is for the next part n1

  @r127
  Scenario: A part of a listing that is not the last says how to get the next
    Given a text part t1
    And an artifact listing a1
    And the artifact listing a1 has the text part t1
    And a next part n1
    And the text part t1 has the next part n1
    When the person reads the artifact listing a1 with the text part t1
    Then the pages service returns the part notice p1
    And the part notice p1 is for the next part n1

  @r128
  Scenario: A listing read with words to look for gives each artifact that has them
    Given a search phrase s1
    And a listing entry l1
    And the search phrase s1 matches the listing entry l1
    And an artifact listing a1
    And the artifact listing a1 holds the listing entry l1
    When the person reads the artifact listing a1 with the search phrase s1
    Then the pages service returns the listing entry l1

  @r129
  Scenario: A listing read with words to look for leaves out each artifact that lacks them
    Given a search phrase s1
    And a listing entry l1
    And the search phrase s1 does not match the listing entry l1
    And an artifact listing a1
    And the artifact listing a1 holds the listing entry l1
    When the person reads the artifact listing a1 with the search phrase s1
    Then the pages service does not return the listing entry l1

  @r130
  Scenario: The page of an item, a batch, a review, an epic, a quote, a directive, a handoff, a decision or a record is answered with the front end the plugin holds (case 1)
    Given an artifact name a1
    And a batch b1
    And the artifact name a1 identifies the batch b1
    And a front end f1
    And this artifact page has the front end f1
    When the person opens the artifact name a1
    Then the pages service returns the front end f1

  @r130
  Scenario: The page of an item, a batch, a review, an epic, a quote, a directive, a handoff, a decision or a record is answered with the front end the plugin holds (case 2)
    Given an artifact name a1
    And a review r1
    And the artifact name a1 identifies the review r1
    And a front end f1
    And this artifact page has the front end f1
    When the person opens the artifact name a1
    Then the pages service returns the front end f1

  @r130
  Scenario: The page of an item, a batch, a review, an epic, a quote, a directive, a handoff, a decision or a record is answered with the front end the plugin holds (case 3)
    Given an artifact name a1
    And an epic e1
    And the artifact name a1 identifies the epic e1
    And a front end f1
    And this artifact page has the front end f1
    When the person opens the artifact name a1
    Then the pages service returns the front end f1

  @r130
  Scenario: The page of an item, a batch, a review, an epic, a quote, a directive, a handoff, a decision or a record is answered with the front end the plugin holds (case 4)
    Given an artifact name a1
    And a quote q1
    And the artifact name a1 identifies the quote q1
    And a front end f1
    And this artifact page has the front end f1
    When the person opens the artifact name a1
    Then the pages service returns the front end f1

  @r130
  Scenario: The page of an item, a batch, a review, an epic, a quote, a directive, a handoff, a decision or a record is answered with the front end the plugin holds (case 5)
    Given an artifact name a1
    And a directive d1
    And the artifact name a1 identifies the directive d1
    And a front end f1
    And this artifact page has the front end f1
    When the person opens the artifact name a1
    Then the pages service returns the front end f1

  @r130
  Scenario: The page of an item, a batch, a review, an epic, a quote, a directive, a handoff, a decision or a record is answered with the front end the plugin holds (case 6)
    Given an artifact name a1
    And a handoff h1
    And the artifact name a1 identifies the handoff h1
    And a front end f1
    And this artifact page has the front end f1
    When the person opens the artifact name a1
    Then the pages service returns the front end f1

  @r130
  Scenario: The page of an item, a batch, a review, an epic, a quote, a directive, a handoff, a decision or a record is answered with the front end the plugin holds (case 7)
    Given an artifact name a1
    And a design-decision d1
    And the artifact name a1 identifies the design-decision d1
    And a front end f1
    And this artifact page has the front end f1
    When the person opens the artifact name a1
    Then the pages service returns the front end f1

  @r130
  Scenario: The page of an item, a batch, a review, an epic, a quote, a directive, a handoff, a decision or a record is answered with the front end the plugin holds (case 8)
    Given an artifact name a1
    And a record r1
    And the artifact name a1 identifies the record r1
    And a front end f1
    And this artifact page has the front end f1
    When the person opens the artifact name a1
    Then the pages service returns the front end f1

  @r130
  Scenario: The page of an item, a batch, a review, an epic, a quote, a directive, a handoff, a decision or a record is answered with the front end the plugin holds (case 9)
    Given an artifact name a1
    And an item i1
    And the artifact name a1 identifies the item i1
    And a front end f1
    And this artifact page has the front end f1
    When the person opens the artifact name a1
    Then the pages service returns the front end f1

  @r131
  Scenario: A search of the whole shop gives each artifact found, with its kind, its title and the words around the hit
    Given a search phrase s1
    And a text t1
    And the search phrase s1 matches the text t1
    And an artifact kind a1
    And the text t1 has the artifact kind a1
    And an artifact title a2
    And the text t1 has the artifact title a2
    And a matched passage m1
    And the text t1 has the matched passage m1
    And a matched passage m2
    And the text t1 has the matched passage m2
    And a matched passage m3
    And the text t1 does not have the matched passage m3
    When the person reads the shop listing with the search phrase s1
    Then the pages service returns the artifact kind a1
    And the pages service returns the artifact title a2
    And the pages service returns the matched passage m1
    And the pages service returns the matched passage m2
    And the pages service does not return the matched passage m3
    And the pages service returns the listing entry l1
    And the listing entry l1 is for the text t1

  @r132
  Scenario: A search of the whole shop gives the best match first
    Given a search phrase s1
    And a listing entry l1
    And the search phrase s1 matches the listing entry l1
    And the closeness of the listing entry l1 is `whole title`
    And a listing entry l2
    And the search phrase s1 matches the listing entry l2
    And the closeness of the listing entry l2 is `name and title`
    And a listing entry l3
    And the search phrase s1 matches the listing entry l3
    And the closeness of the listing entry l3 is `whole name`
    When the person reads the shop listing with the search phrase s1
    Then the pages service returns the listing entry l1
    And the pages service returns the listing entry l2
    And the pages service returns the listing entry l3
    And the pages service returns every listing entry, ordered by closeness, in ascending order

  @r133
  Scenario: A search of the whole shop that matches nothing says so
    Given a search phrase s1
    And the search phrase s1 matches no text
    When the person reads the shop listing with the search phrase s1
    Then the pages service returns `no matches`
