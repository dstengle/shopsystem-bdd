# generated from spec/capabilities/code-analysis.md by features generate; do not edit
Feature: Code analysis
  Narrator: the person

  @r1
  Scenario: A coverage map is kept while a test breaks
    Given a test t1
    And the test t1 breaks
    When the person maps this repository
    Then the code analysis service keeps the coverage map c1
    And the code analysis service completes this request

  @r2
  Scenario: Mapping replaces the coverage map
    Given a coverage map c1
    And the coverage map c1 exists
    And a coverage map c2
    When the person maps this repository
    Then the code analysis service keeps the coverage map c2

  @r3
  Scenario: A function traced gives the tests that execute it
    Given a coverage map c1
    And the coverage map c1 exists
    And a function f1
    And a test t1
    And the test t1 executes the function f1
    And a test t2
    And the test t2 executes the function f1
    And a test t3
    And the test t3 does not execute the function f1
    And a test t4
    And the test t4 executes the function f1
    And a test t5
    And the test t5 executes the function f1
    When the person traces the function f1
    Then the code analysis service returns the test t1
    And the code analysis service returns the test t2
    And the code analysis service does not return the test t3
    And the code analysis service returns the number of tests that execute the function f1
    And the code analysis service returns the revision of the coverage map c1

  @r4
  Scenario: A function traced by file gives the Python files of its tests
    Given a coverage map c1
    And the coverage map c1 exists
    And a function f1
    And a Python file p1
    And a test t1
    And the test t1 executes the function f1
    And the Python file p1 holds the test t1
    And a Python file p2
    And a test t2
    And the test t2 executes the function f1
    And the Python file p2 holds the test t2
    And a Python file p3
    And a test t3
    And the test t3 executes the function f1
    And the Python file p3 does not hold the test t3
    When the person traces the function f1 with the file view
    Then the code analysis service returns the Python file p1
    And the code analysis service returns the Python file p2
    And the code analysis service does not return the Python file p3

  @r5
  Scenario: A function no test executes traced gives the coverage map's commit
    Given a coverage map c1
    And the coverage map c1 exists
    And a function f1
    And no test executes the function f1
    When the person traces the function f1
    Then the code analysis service returns the revision of the coverage map c1
    And the code analysis service completes this request

  @r6
  Scenario: An identifier no Python file defines is not traced
    Given a coverage map c1
    And the coverage map c1 exists
    And an identifier i1
    And no Python file defines the identifier i1
    When the person traces the identifier i1
    Then the code analysis service refuses this request
    And the code analysis service names the identifier i1

  @r7
  Scenario: A function is not traced with no coverage map
    Given no coverage map exists
    And a function f1
    When the person traces the function f1
    Then the code analysis service refuses this request
    And the code analysis service names this coverage map

  @r8
  Scenario: A Python file screened gives its functions no test executes
    Given a coverage map c1
    And the coverage map c1 exists
    And a Python file p1
    And a function f1
    And the Python file p1 has the function f1
    And no test executes the function f1
    And a function f2
    And the Python file p1 has the function f2
    And no test executes the function f2
    And a function f3
    And no test executes the function f3
    And the Python file p1 does not have the function f3
    When the person screens the Python file p1
    Then the code analysis service returns the function f1
    And the code analysis service returns the function f2
    And the code analysis service does not return the function f3
    And the code analysis service returns the revision of the coverage map c1
    And the code analysis service completes this request

  @r9
  Scenario: An identifier located gives its references
    Given a Python file p1
    And an identifier i1
    And the Python file p1 defines the identifier i1
    And a reference r1
    And the reference r1 is to the identifier i1
    And a reference r2
    And the reference r2 is to the identifier i1
    And a reference r3
    And the reference r3 is not to the identifier i1
    And a reference r4
    And the reference r4 is to the identifier i1
    And a reference r5
    And the reference r5 is to the identifier i1
    When the person locates the identifier i1
    Then the code analysis service returns the reference r1
    And the code analysis service returns the reference r2
    And the code analysis service does not return the reference r3
    And the code analysis service returns the number of references to the identifier i1
    And the code analysis service completes this request

  @r10
  Scenario: An identifier no Python file defines is not located
    Given an identifier i1
    And no Python file defines the identifier i1
    When the person locates the identifier i1
    Then the code analysis service refuses this request
    And the code analysis service names the identifier i1

  @r11
  Scenario: A file linted gives each finding under its analysis tool and fails
    Given a finding f2
    And an analysis tool a1
    And the analysis tool a1 has the finding f2
    And a file f1
    And the file f1 holds the finding f2
    And a heading h1
    And the analysis tool a1 has the heading h1
    When the person lints the file f1
    Then the code analysis service returns the heading h1
    And the code analysis service returns the finding f2
    And the code analysis service fails this check
    And the code analysis service names the finding f2

  @r13
  Scenario: A Python file over the size limit fails the sizing
    Given a Python file p1
    And a size limit s1
    And the Python file p1 exceeds the size limit s1
    When the person sizes this repository with the size limit s1
    Then the code analysis service returns the Python file p1
    And the code analysis service fails this check
    And the code analysis service names the Python file p1

  @r14
  Scenario: Sizing passes when no Python file exceeds the default limit
    Given no Python file exceeds `300`
    When the person sizes this repository without a size limit
    Then the code analysis service completes this request

  @r15
  Scenario: Linting this repository checks the Python files its branch changed
    Given a Python file p1
    And the Python file p1 differs from this base branch
    And a finding f1
    And an analysis tool a1
    And the analysis tool a1 has the finding f1
    And the Python file p1 holds the finding f1
    When the person lints this repository
    Then the code analysis service returns the finding f1
    And the code analysis service fails this check

  @r16
  Scenario: Linting this repository leaves the Python files its branch did not change
    Given a finding f1
    And an analysis tool a1
    And the analysis tool a1 has the finding f1
    And a Python file p1
    And the Python file p1 holds the finding f1
    And the Python file p1 does not differ from this base branch
    When the person lints this repository
    Then the code analysis service completes this request

  @r17
  Scenario: Linting a file in a worktree uses the main checkout's analysis tools
    Given the `<main-checkout>/.venv/bin/python` Python interpreter exists
    And the `.venv/bin/python` Python interpreter does not exist
    And the `venv/bin/python` Python interpreter does not exist
    And the `$VIRTUAL_ENV/bin/python` Python interpreter does not exist
    And no analysis tool whose presence is `missing` exists
    And a Python file p1
    And the Python file p1 holds no finding
    When the person lints the Python file p1
    Then the code analysis service completes this request

  @r18
  Scenario: A check that could not run refuses, naming what is missing, apart from a check that found something
    Given the presence of `vulture` is `missing`
    And a file f1
    When the person lints the file f1
    Then the code analysis service refuses this request
    And the code analysis service names `vulture`

  @r19
  Scenario: A layout path a change adds fails the lint
    Given a Python file p1
    And a layout path l1
    And the Python file p1 adds the layout path l1
    When the person lints this repository
    Then the code analysis service returns the layout path l1
    And the code analysis service fails this check
    And the code analysis service names the Python file p1

  @r20
  Scenario: A layout path a path module adds passes the lint
    Given a path module p1
    And a layout path l1
    And the path module p1 adds the layout path l1
    When the person lints this repository
    Then the code analysis service completes this request

  @r21
  Scenario: A layout path no change adds passes the lint
    Given a layout path l1
    And a Python file p1
    And the Python file p1 holds the layout path l1
    And the Python file p1 adds no layout path
    When the person lints this repository
    Then the code analysis service completes this request

  @r22
  Scenario: A Python file of a project folder that differs from the base branch is linted
    Given a project folder p1
    And this session works in the project folder p1
    And a Python file p2
    And the Python file p2 differs from this base branch
    And a finding f1
    And an analysis tool a1
    And the analysis tool a1 has the finding f1
    And the Python file p2 holds the finding f1
    When the person lints this repository
    Then the code analysis service returns the finding f1
    And the code analysis service fails this check

  @r23
  Scenario: Linting this repository when no Python file differs from the base branch refuses, naming the base branch
    Given no Python file differs from this base branch
    When the person lints this repository
    Then the code analysis service refuses this request
    And the code analysis service names this base branch

  @r24
  Scenario: A function is not traced with a coverage map that has no revision file
    Given a coverage map c1
    And the coverage map c1 has no revision file
    And a function f1
    When the person traces the function f1
    Then the code analysis service refuses this request
    And the code analysis service names the revision file r1
    And the coverage map c1 has the revision file r1

  @r25
  Scenario: A Python file is not screened with a coverage map that has no revision file
    Given a coverage map c1
    And the coverage map c1 has no revision file
    And a Python file p1
    When the person screens the Python file p1
    Then the code analysis service refuses this request
    And the code analysis service names the revision file r1
    And the coverage map c1 has the revision file r1

  @r26
  Scenario: A file is not linted with a base revision
    Given a file f1
    And a base revision b1
    When the person lints the file f1 with the base revision b1
    Then the code analysis service refuses this request
    And the code analysis service names the base revision b1

  @r27
  Scenario: Linting this repository with a base revision checks a Python file no commit holds yet
    Given an uncommitted change u1
    And a Python file p1
    And the Python file p1 has the uncommitted change u1
    And a finding f1
    And an analysis tool a1
    And the analysis tool a1 has the finding f1
    And the Python file p1 holds the finding f1
    And a base revision b1
    When the person lints this repository with the base revision b1
    Then the code analysis service returns the finding f1
    And the code analysis service fails this check

  @r28
  Scenario: A Python file a change leaves over the size limit fails the lint where the settings hold the size rule
    Given a Python file p1
    And the Python file p1 differs from this base branch
    And the Python file p1 exceeds `300`
    And a size rule s2
    And a settings file s1
    And the settings file s1 holds the size rule s2
    And a line count l1
    And the Python file p1 has the line count l1
    When the person lints this repository
    Then the code analysis service returns the Python file p1
    And the code analysis service returns the line count l1
    And the code analysis service fails this check
    And the code analysis service names the Python file p1

  @r29
  Scenario: A search of the code map with several lookup texts gives a row that contains any of them
    Given a lookup text l2
    And a lookup l1
    And the lookup l1 holds the lookup text l2
    And a lookup text l3
    And the lookup l1 holds the lookup text l3
    And a code map row c1
    And the code map row c1 contains the lookup text l3
    And a session s1
    When the session s1 searches this code map with the lookup l1
    Then the code analysis service returns the code map row c1

  @r30
  Scenario: A search of the code map that finds nothing says so and is no refusal
    Given a code map c1
    And the code map c1 exists
    And a lookup l1
    And a code map row contains no lookup text in the lookup l1
    And a session s1
    When the session s1 searches the code map c1 with the lookup l1
    Then the code analysis service returns `no row`
    And the code analysis service completes this request

  @r31
  Scenario: A Python file the code map holds no row for is named as without one
    Given a lookup text l2
    And a Python file p1
    And the lookup text l2 identifies the Python file p1
    And a lookup l1
    And the lookup l1 holds the lookup text l2
    And a code map c1
    And the code map c1 exists
    And no code map row describes the Python file p1
    And a session s1
    When the session s1 searches the code map c1 with the lookup l1
    Then the code analysis service returns the Python file p1
    And the code analysis service returns `no row`

  @r32
  Scenario: The code map is not searched where the context keeps none
    Given no code map exists
    And a session s1
    And a lookup l1
    When the session s1 searches this code map with the lookup l1
    Then the code analysis service refuses this request
    And the code analysis service names this code map

  @r33
  Scenario: A search of the code map gives each row that contains the lookup text, whole and in the order of the map
    Given a session s1
    And a lookup l1
    And a code map row c1
    And a lookup text l2
    And the lookup l1 holds the lookup text l2
    And the code map row c1 contains the lookup text l2
    And the row number of the code map row c1 is `2`
    And a code map row c2
    And a lookup text l3
    And the lookup l1 holds the lookup text l3
    And the code map row c2 contains the lookup text l3
    And the row number of the code map row c2 is `3`
    And a code map row c3
    And a lookup text l4
    And the lookup l1 holds the lookup text l4
    And the code map row c3 contains the lookup text l4
    And the row number of the code map row c3 is `1`
    When the session s1 searches this code map with the lookup l1
    Then the code analysis service returns the code map row c1
    And the code analysis service returns the code map row c2
    And the code analysis service returns the code map row c3
    And the code analysis service returns every code map row, ordered by row number, in ascending order
