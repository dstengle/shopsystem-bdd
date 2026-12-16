# generated from spec/capabilities/toolchain.md by features generate; do not edit
Feature: Toolchain
  Narrator: the person

  @g1 @r1
  Scenario: A probe with a Python interpreter gives that interpreter
    Given a Python interpreter p1
    When the person probes this toolchain with the Python interpreter p1
    Then the toolchain service returns the Python interpreter p1

  @g2 @r2
  Scenario: A probe finds the `.venv` interpreter first
    Given the `.venv/bin/python` Python interpreter exists
    When the person probes this toolchain without a Python interpreter
    Then the toolchain service returns `.venv/bin/python`

  @g3 @r3
  Scenario: A probe finds the `venv` interpreter when there is no `.venv` one
    Given the `venv/bin/python` Python interpreter exists
    And the `.venv/bin/python` Python interpreter does not exist
    When the person probes this toolchain without a Python interpreter
    Then the toolchain service returns `venv/bin/python`

  @g4 @r4
  Scenario: A probe finds the active virtualenv's interpreter when there is no local one
    Given the `$VIRTUAL_ENV/bin/python` Python interpreter exists
    And the `.venv/bin/python` Python interpreter does not exist
    And the `venv/bin/python` Python interpreter does not exist
    When the person probes this toolchain without a Python interpreter
    Then the toolchain service returns `$VIRTUAL_ENV/bin/python`

  @g6 @r6
  Scenario: A probe does not give the `venv` interpreter beside a `.venv` one
    Given the `.venv/bin/python` Python interpreter exists
    And the `venv/bin/python` Python interpreter exists
    When the person probes this toolchain without a Python interpreter
    Then the toolchain service does not return `venv/bin/python`

  @g8 @r8
  Scenario: A probe with a missing analysis tool fails naming it
    Given an analysis tool a1
    And the presence of the analysis tool a1 is `missing`
    When the person probes this toolchain
    Then the toolchain service fails this check
    And the toolchain service names the analysis tool a1

  @g9 @r9
  Scenario: A probe with the log gives one log line and every analysis tool
    Given a log line l1
    And a log line l2
    And an analysis tool a1
    And an analysis tool a2
    When the person probes this toolchain with the log
    Then the toolchain service returns one log line
    And the toolchain service returns the analysis tool a1
    And the toolchain service returns the analysis tool a2

  @g10 @r10
  Scenario: An install in a virtualenv installs every missing analysis tool and changes no dependency file
    Given the dependency file `requirements.txt` holds "pytest"
    And the environment of this Python interpreter is `virtualenv`
    And an analysis tool a1
    And the presence of the analysis tool a1 is `missing`
    And an analysis tool a2
    And the presence of the analysis tool a2 is `missing`
    And an analysis tool a3
    And the presence of the analysis tool a3 is `installed`
    When the person installs this toolchain
    Then the toolchain service installs the analysis tool a1
    And the toolchain service installs the analysis tool a2
    And the toolchain service does not install the analysis tool a3
    And the toolchain service does not change a dependency file

  @g11 @r11
  Scenario: An install installs the version of `ruff` the plugin pins
    Given the presence of `ruff` is `missing`
    And the environment of this Python interpreter is `virtualenv`
    When the person installs this toolchain
    Then the toolchain service installs the version v1
    And `ruff` has the version v1
    And this plugin pins the version v1

  @g12 @r12
  Scenario: An install outside a virtualenv is refused
    Given an analysis tool a1
    And the presence of the analysis tool a1 is `missing`
    And the environment of this Python interpreter is `system`
    When the person installs this toolchain
    Then the toolchain service refuses this request
    And the toolchain service names the analysis tool a1

  @g14 @r14
  Scenario: A function is not traced while `coverage` is missing
    Given the presence of `coverage` is `missing`
    And a function f1
    When the person traces the function f1
    Then the code analysis service refuses this request
    And the code analysis service names `coverage`

  @g15 @r15
  Scenario: An identifier is not located while `jedi` is missing
    Given the presence of `jedi` is `missing`
    And an identifier i1
    When the person locates the identifier i1
    Then the code analysis service refuses this request
    And the code analysis service names `jedi`

  @g16 @r16
  Scenario: An install in a virtualenv installs a missing `gf-rgl`
    Given the presence of `gf-rgl` is `missing`
    And the environment of this Python interpreter is `virtualenv`
    When the person installs this toolchain
    Then the toolchain service installs `gf-rgl`

  @g17 @r17
  Scenario: A probe gives `gf-rgl`
    When the person probes this toolchain
    Then the toolchain service returns `gf-rgl`

  @g18 @r18
  Scenario: An install in a repository with no Python file installs `gf-rgl`
    Given no Python file exists
    And the presence of `gf-rgl` is `missing`
    And the environment of this Python interpreter is `virtualenv`
    When the person installs this toolchain
    Then the toolchain service installs `gf-rgl`
    And the toolchain service completes this request

  @g19 @r19
  Scenario: A probe in a repository with no Python file gives `gf-rgl`
    Given no Python file exists
    When the person probes this toolchain
    Then the toolchain service returns `gf-rgl`
    And the toolchain service completes this request

  @g20 @r20
  Scenario: A probe in a worktree finds the main checkout's `.venv` interpreter when there is no local or active one
    Given the `<main-checkout>/.venv/bin/python` Python interpreter exists
    And the `.venv/bin/python` Python interpreter does not exist
    And the `venv/bin/python` Python interpreter does not exist
    And the `$VIRTUAL_ENV/bin/python` Python interpreter does not exist
    When the person probes this toolchain without a Python interpreter
    Then the toolchain service returns `<main-checkout>/.venv/bin/python`

  @g21 @r21
  Scenario: A probe in a worktree finds the main checkout's `venv` interpreter when it has no `.venv` one
    Given the `<main-checkout>/venv/bin/python` Python interpreter exists
    And the `<main-checkout>/.venv/bin/python` Python interpreter does not exist
    And the `.venv/bin/python` Python interpreter does not exist
    And the `venv/bin/python` Python interpreter does not exist
    And the `$VIRTUAL_ENV/bin/python` Python interpreter does not exist
    When the person probes this toolchain without a Python interpreter
    Then the toolchain service returns `<main-checkout>/venv/bin/python`

  @g22 @r22
  Scenario: A probe falls back to the interpreter that executes the tools when the main checkout has none
    Given the `.venv/bin/python` Python interpreter does not exist
    And the `venv/bin/python` Python interpreter does not exist
    And the `$VIRTUAL_ENV/bin/python` Python interpreter does not exist
    And the `<main-checkout>/.venv/bin/python` Python interpreter does not exist
    And the `<main-checkout>/venv/bin/python` Python interpreter does not exist
    When the person probes this toolchain without a Python interpreter
    Then the toolchain service returns the Python interpreter p1
    And the Python interpreter p1 executes `scripts/tools`

  @g25 @r25
  Scenario: A session that starts in a repository with no index file is told nothing of the grammar tools
    Given a grammar tool g1
    And the presence of the grammar tool g1 is `missing`
    And this repository holds no index file
    And a session s1
    When the session s1 starts
    Then the toolchain service changes nothing

  @g28 @r28
  Scenario: An install unpacks GF without dpkg-deb
    Given the presence of `gf` is `missing`
    And `dpkg-deb` does not exist
    And the environment of this Python interpreter is `virtualenv`
    When the person installs this toolchain
    Then the toolchain service installs `gf`
    And the toolchain service completes this request

  @g33 @r33
  Scenario: An install of an uninstallable analysis tool gives its pip installation and is refused
    Given an analysis tool a1
    And the presence of the analysis tool a1 is `uninstallable`
    And the environment of this Python interpreter is `virtualenv`
    And a pip installation p1
    And the analysis tool a1 has the pip installation p1
    When the person installs this toolchain
    Then the toolchain service returns the pip installation p1
    And the toolchain service refuses this request
    And the toolchain service names the analysis tool a1

  @g34 @r34
  Scenario: A parse with a missing grammar tool is refused naming the installation of the toolchain by the plugin's scripts path
    Given a grammar tool g1
    And the presence of the grammar tool g1 is `missing`
    And a requirement r1
    When the person parses the requirement r1
    Then the language service refuses this request
    And the language service names the grammar tool g1
    And the language service names the installation i1
    And this toolchain has the installation i1

  @g35 @r35
  Scenario: An install into an externally managed interpreter is refused naming the virtualenv to make and the installation of the toolchain
    Given the presence of `pgf` is `missing`
    And no analysis tool whose presence is `uninstallable` exists
    And the management of this Python interpreter is `externally-managed`
    When the person installs this toolchain
    Then the toolchain service refuses this request
    And the toolchain service names the virtualenv creation v1
    And this toolchain has the virtualenv creation v1
    And the toolchain service names the installation i1
    And this toolchain has the installation i1

  @g36 @r36
  Scenario: A session that starts with a missing grammar tool on a supported platform is told to install the toolchain without asking the person
    Given a grammar tool g1
    And the presence of the grammar tool g1 is `missing`
    And an index file i1
    And this repository holds the index file i1
    And a platform p1
    And this toolchain has the platform p1
    And the support of the platform p1 is `supported`
    And a session s1
    And an installation i2
    And this toolchain has the installation i2
    When the session s1 starts
    Then the toolchain service notifies the session s1 of the installation i2
    And the toolchain service notifies the session s1 of `without asking the person`
    And the toolchain service does not change a file

  @g37 @r37
  Scenario: A session that starts with a grammar tool off its pin on a supported platform is told to install the toolchain without asking the person
    Given a version v1
    And this plugin does not pin the version v1
    And a grammar tool g1
    And the grammar tool g1 has the version v1
    And an index file i1
    And this repository holds the index file i1
    And a platform p1
    And this toolchain has the platform p1
    And the support of the platform p1 is `supported`
    And a session s1
    And an installation i2
    And this toolchain has the installation i2
    When the session s1 starts
    Then the toolchain service notifies the session s1 of the installation i2
    And the toolchain service notifies the session s1 of `without asking the person`
    And the toolchain service does not change a file

  @g38 @r38
  Scenario: An install on macOS on Apple silicon installs GF
    Given the presence of `gf` is `missing`
    And the machine of this platform is `macos-arm64`
    And the environment of this Python interpreter is `virtualenv`
    When the person installs this toolchain
    Then the toolchain service installs `gf`
    And the toolchain service completes this request

  @g39 @r39
  Scenario: An install on a platform other than Linux x86_64 and macOS on Apple silicon is refused naming the platform
    Given the machine of this platform is `other-machine`
    And no analysis tool whose presence is `uninstallable` exists
    When the person installs this toolchain
    Then the toolchain service refuses this request
    And the toolchain service names this platform

  @g40 @r40
  Scenario: A session that starts with a missing grammar tool on macOS on Apple silicon is told to install the toolchain, not the platform note
    Given a grammar tool g1
    And the presence of the grammar tool g1 is `missing`
    And an index file i1
    And this repository holds the index file i1
    And the machine of this platform is `macos-arm64`
    And a session s1
    And an installation i2
    And this toolchain has the installation i2
    When the session s1 starts
    Then the toolchain service notifies the session s1 of the installation i2
    And the toolchain service notifies the session s1 of `without asking the person`
    And the toolchain service does not notify the session s1 of the platform note p1
    And this toolchain has the platform note p1
    And the toolchain service does not change a file

  @g41 @r41
  Scenario: A session that starts with a missing grammar tool on a platform other than Linux x86_64 and macOS on Apple silicon is told the platforms the grammar tools need
    Given a grammar tool g1
    And the presence of the grammar tool g1 is `missing`
    And an index file i1
    And this repository holds the index file i1
    And the machine of this platform is `other-machine`
    And a session s1
    And a platform note p1
    And this toolchain has the platform note p1
    When the session s1 starts
    Then the toolchain service notifies the session s1 of the platform note p1
    And the toolchain service does not change a file

  @g42 @r42
  Scenario: A probe with no missing analysis tool and LangGraph installed gives every analysis tool
    Given no analysis tool whose presence is `missing` exists
    And the presence of `langgraph` is `installed`
    And an analysis tool a1
    And an analysis tool a2
    When the person probes this toolchain
    Then the toolchain service returns the analysis tool a1
    And the toolchain service returns the analysis tool a2
    And the toolchain service completes this request

  @g43 @r43
  Scenario: An install installs the version of LangGraph the plugin pins
    Given the presence of `langgraph` is `missing`
    When the person installs this toolchain
    Then the toolchain service installs the version v1
    And `langgraph` has the version v1
    And this plugin pins the version v1

  @g44 @r44
  Scenario: An install that cannot install LangGraph installs every missing analysis tool and fails naming LangGraph and its version
    Given the machine of this platform is not `other-machine`
    And the presence of `langgraph` is `missing`
    And the availability of `langgraph` is `unavailable`
    And no analysis tool whose presence is `uninstallable` exists
    And the environment of this Python interpreter is `virtualenv`
    And the management of this Python interpreter is `unmanaged`
    And an analysis tool a1
    And the presence of the analysis tool a1 is `missing`
    And an analysis tool a2
    And the presence of the analysis tool a2 is `missing`
    And an analysis tool a3
    And the presence of the analysis tool a3 is `installed`
    When the person installs this toolchain
    Then the toolchain service installs the analysis tool a1
    And the toolchain service installs the analysis tool a2
    And the toolchain service does not install the analysis tool a3
    And the toolchain service fails this request
    And the toolchain service names `langgraph`
    And the toolchain service names the version v1
    And `langgraph` has the version v1
    And this plugin pins the version v1

  @g45 @r45
  Scenario: A probe gives LangGraph and its version
    Given the presence of `langgraph` is `installed`
    When the person probes this toolchain
    Then the toolchain service returns `langgraph`
    And the toolchain service returns the version v1
    And `langgraph` has the version v1

  @g46 @r46
  Scenario: A probe with LangGraph missing fails naming it
    Given the presence of `langgraph` is `missing`
    When the person probes this toolchain
    Then the toolchain service fails this check
    And the toolchain service names `langgraph`

  @g47 @r47
  Scenario: An install in a virtualenv installs each missing context package the dependency file of the repository holds
    Given the dependency file `requirements.txt` holds "textual>=8.2"
    And a context package c1
    And a dependency file d1
    And the dependency file d1 holds the context package c1
    And the presence of the context package c1 is `missing`
    And the environment of this Python interpreter is `virtualenv`
    When the person installs this toolchain
    Then the toolchain service installs the context package c1
    And the toolchain service does not change a dependency file
