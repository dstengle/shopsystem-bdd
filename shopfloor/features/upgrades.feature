# generated from spec/capabilities/upgrades.md by features generate; do not edit
Feature: Upgrades
  Narrator: the person

  @r1
  Scenario: Relocating a bounded context moves every old-layout directory
    Given the tracked file `decisions/0001-a.md` holds:
      """
      ---
      id: decision/0001-a
      status: accepted
      ---
      # a
      """
    And the tracked file `work/i1-cart/initiative.md` holds:
      """
      ---
      id: initiative/i1-cart
      status: done
      ---
      """
    And the tracked file `records/notes/one.md` holds:
      """
      # one
      A note of the old system, long enough that git sees the rename after migrate adds an id.
      It has a second line.
      And a third line.
      """
    And the tracked file `docs/superpowers/plans/2025-01-01-cart.md` holds:
      """
      # The cart plan
      A plan of the old system, long enough that git sees the rename after migrate adds an id.
      It has a second line.
      """
    And the tracked file `docs/superpowers/specs/2025-01-01-cart-design.md` holds:
      """
      # The cart design
      A design note of the old system, long enough that git sees the rename after migrate adds an id.
      It has a second line.
      """
    And the tracked file `docs/superpowers/requests/2025-01-02-pay.md` holds:
      """
      # Pay
      A request of the old system, long enough that git sees the rename after migrate adds an id.
      It has a second line.
      """
    And the tracked file `adrs/0001-use-git.md` holds:
      """
      # Use git
      An ADR of the old system, long enough that git sees the rename after migrate adds an id.
      It has a second line.
      """
    And the tracked file `spec/index.md` holds:
      """
      ---
      id: bounded-context/shop
      title: shop
      ---
      # shop
      """
    And the tracked file `README.md` holds:
      """
      See [the note](records/notes/one.md) and work/i1-cart/initiative.md.
      """
    And the tracked file `spec/capabilities/thing.md` holds:
      """
      ---
      title: thing
      narrator: a client
      group: service
      rests_on: []
      retired: []
      ---
      # thing
      ## Purpose
      Something.
      ## Behaviour
      - [r1] **When** a, `thing` shall a.
      """
    And an old-layout directory o1
    And this repository holds the old-layout directory o1
    And a bounded context b1
    And an old-layout directory o2
    And an old-layout directory o3
    And a file f1
    And an old-layout directory o4
    And the file f1 mentions the old-layout directory o4
    And a file f2
    And an old-layout directory o5
    And the file f2 mentions the old-layout directory o5
    And a file f3
    And an old-layout directory o6
    And the file f3 does not mention the old-layout directory o6
    When the person relocates the bounded context b1
    Then the upgrades service changes the old-layout directory o2
    And the upgrades service changes the old-layout directory o3
    And the upgrades service changes the file f1
    And the upgrades service changes the file f2
    And the upgrades service does not change the file f3

  @r2
  Scenario: Relocating a bounded context turns its decision ledger into design-decisions
    Given the tracked file `spec/index.md` holds:
      """
      ---
      id: bounded-context/shop
      title: shop
      ---
      # shop
      """
    And the tracked file `spec/decisions.md` holds:
      """
      # Decisions
      ## decision/0007-a
      We do a.
      date: 2025-03-01
      source: alice
      """
    And the tracked file `records/notes/one.md` holds:
      """
      # one
      A note of the old system, long enough that git sees the rename after migrate adds an id.
      It has a second line.
      """
    And a decision ledger d1
    And this repository has the decision ledger d1
    And a ledger entry l1
    And the decision ledger d1 has the ledger entry l1
    And a bounded context b1
    When the person relocates the bounded context b1
    Then the upgrades service keeps the design-decision d2
    And the ledger entry l1 has the design-decision d2
    And the upgrades service does not keep a decision ledger
    And the upgrades service changes the decisions index d3
    And this repository has the decisions index d3
    And the upgrades service completes this request

  @r3
  Scenario: A superseded ledger entry becomes a superseded design-decision
    Given the tracked file `spec/decisions.md` holds:
      """
      ## decision/0007-a
      We do a.
      date: 2025-03-01
      source: alice
      ## decision/0008-b
      We do b instead.
      date: 2025-03-02
      source: bob
      supersedes: decision/0007-a
      revisit_when: the cart grows
      """
    And a ledger entry l1
    And a ledger entry l2
    And the ledger entry l1 supersedes the ledger entry l2
    And a bounded context b1
    And a design-decision d1
    And a design-decision d2
    When the person relocates the bounded context b1
    Then the upgrades service keeps the design-decision d1
    And the ledger entry l2 has the design-decision d1
    And the status of the design-decision d1 is `superseded`
    And the upgrades service keeps the design-decision d2
    And the design-decision d2 supersedes the design-decision d1

  @r4
  Scenario: A superseding ledger entry's qualifier is kept
    Given the tracked file `spec/decisions.md` holds:
      """
      ## decision/0007-a
      We do a.
      date: 2025-03-01
      source: alice
      ## decision/0008-b
      We do b.
      date: 2025-03-02
      source: bob
      supersedes: decision/0007-a (in part)
      """
    And a qualifier q1
    And a ledger entry l1
    And the ledger entry l1 has the qualifier q1
    And a ledger entry l2
    And the ledger entry l1 supersedes the ledger entry l2
    And a bounded context b1
    When the person relocates the bounded context b1
    Then the upgrades service keeps the design-decision d1
    And the design-decision d1 holds the qualifier q1

  @r5
  Scenario: A ledger entry with no number is given one
    Given the tracked file `spec/decisions.md` holds:
      """
      ## decision/0007-a
      We do a.
      date: 2025-03-01
      source: alice
      ## decision/b
      We do b.
      date: 2025-03-02
      source: bob
      """
    And a ledger entry l1
    And a decision ledger d1
    And the decision ledger d1 has the ledger entry l1
    And the ledger entry l1 has no ledger number
    And a bounded context b1
    When the person relocates the bounded context b1
    Then the upgrades service keeps the ledger number l2
    And the ledger entry l1 has the ledger number l2

  @r6
  Scenario: A Behaviour line with no id is given one
    Given the tracked file `spec/capabilities/thing.md` holds:
      """
      ---
      title: thing
      narrator: a client
      group: service
      rests_on: []
      retired: [r4]
      ---
      # thing
      ## Purpose
      Something.
      ## Behaviour
      - [r2] **When** a, `thing` shall a.
      - **When** b, `thing` shall b.
      """
    And a Behaviour line b1
    And a capability c1
    And the capability c1 has the Behaviour line b1
    And the Behaviour line b1 has no line id
    And a bounded context b2
    When the person relocates the bounded context b2
    Then the upgrades service keeps the line id l1
    And the Behaviour line b1 has the line id l1

  @r7
  Scenario: A bounded context whose ledger stem clashes with a tracked file is not relocated
    Given the tracked file `spec/decisions.md` holds:
      """
      ## decision/0007-a
      We do a.
      date: 2025-03-01
      source: alice
      """
    And the tracked file `decisions/0007-a.md` holds:
      """
      ---
      id: decision/0007-a
      status: accepted
      ---
      # a, already there
      """
    And a stem s1
    And a ledger entry l1
    And the ledger entry l1 has the stem s1
    And a tracked file t1
    And an old-layout directory o1
    And the old-layout directory o1 holds the tracked file t1
    And the tracked file t1 has the stem s1
    And a bounded context b1
    When the person relocates the bounded context b1
    Then the upgrades service refuses this request
    And the upgrades service names the tracked file t1

  @r8
  Scenario: No bounded context is relocated with an uncommitted change
    Given the tracked file `decisions/0001-a.md` holds "# a"
    And an uncommitted change u1
    And this repository holds the uncommitted change u1
    And a bounded context b1
    When the person relocates the bounded context b1
    Then the upgrades service refuses this request
    And the upgrades service names the uncommitted change u1

  @r9
  Scenario: No repository is upgraded with an uncommitted change
    Given the tracked file `.shop/plugin-version` holds "0.23.1"
    And an uncommitted change u1
    And this repository holds the uncommitted change u1
    When the person upgrades this repository
    Then the upgrades service refuses this request
    And the upgrades service names the uncommitted change u1

  @r10
  Scenario: A query before 0.24.0 gives the release and every upgrade step
    Given the tracked file `.shop/plugin-version` holds "0.23.1"
    And the release of this repository is `0.23.1`
    And an upgrade step u1
    And an upgrade step u2
    When the person queries this repository
    Then the upgrades service returns the release of this repository
    And the upgrades service returns the upgrade step u1
    And the upgrades service returns the upgrade step u2
    And the upgrades service completes this request

  @r11
  Scenario: A query with no plugin version file gives every upgrade step
    Given the tracked file `.shop/records/.keep` holds "kept"
    And a shop directory s1
    And this repository has the shop directory s1
    And this repository has no plugin version file
    And an upgrade step u1
    And an upgrade step u2
    When the person queries this repository
    Then the upgrades service returns the upgrade step u1
    And the upgrades service returns the upgrade step u2

  @r12
  Scenario: A query of a plugin version file with no version is refused
    Given the tracked file `.shop/plugin-version` holds "banana"
    And a plugin version file p1
    And this repository has the plugin version file p1
    And the plugin version file p1 holds no version
    When the person queries this repository
    Then the upgrades service refuses this request
    And the upgrades service names the content c1
    And the plugin version file p1 has the content c1

  @r13
  Scenario: An upgrade before 0.24.0 renames the work-item files and stage directories
    Given the tracked file `spec/index.md` holds:
      """
      ---
      id: bounded-context/example.org/acme/shop
      title: shop
      ---
      # shop
      """
    And the tracked file `.shop/plugin-version` holds "0.23.1"
    And the tracked file `.shop/work/i1/size-check.md` holds:
      """
      ---
      id: work-item/example.org/acme/shop/size-check
      kind: work-item
      status: drafted
      ---
      # size-check
      """
    And the tracked file `.shop/work/i1/runs/size-check/1-research/notes.md` holds "Notes."
    And the tracked file `.shop/work/i1/log.jsonl` holds:
      """
      {"time": "t", "work-item": "size-check", "event": "start"}
      """
    And the release of this repository is `0.23.1`
    And an upgrade step u1
    And an upgrade step u2
    And a work-item file w1
    And a work-item file w2
    And a stage directory s1
    And a stage directory s2
    And an initiative log i1
    And an initiative log i2
    When the person upgrades this repository
    Then the upgrades service returns the upgrade step u1
    And the upgrades service returns the upgrade step u2
    And the upgrades service changes the plugin version file p1
    And this repository has the plugin version file p1
    And the upgrades service changes the work-item file w1
    And the upgrades service changes the work-item file w2
    And the upgrades service changes the stage directory s1
    And the upgrades service changes the stage directory s2
    And the upgrades service changes the initiative log i1
    And the upgrades service changes the initiative log i2

  @r14
  Scenario: An upgrade from 0.24 rewrites every work-item file
    Given the tracked file `.shop/plugin-version` holds "0.24.0"
    And the tracked file `.shop/work/i1/w1.md` holds:
      """
      ---
      id: work-item/example.org/acme/shop/w1
      kind: work-item
      status: awaiting-ruling
      ---
      # w1
      ## Rulings
      - yes
      """
    And the release of this repository is `0.24.0`
    And a work-item file w1
    And a work-item file w2
    When the person upgrades this repository
    Then the upgrades service changes the work-item file w1
    And the upgrades service changes the work-item file w2

  @r15
  Scenario: An upgrade to 0.30.0 restates a capability with no language
    Given the tracked file `.shop/plugin-version` holds "0.29.0"
    And the tracked file `spec/index.md` holds:
      """
      ---
      id: bounded-context/example.org/acme/shop
      title: shop
      ---
      # shop
      """
    And the tracked file `spec/capabilities/cart.md` holds:
      """
      ---
      id: capability/example.org/acme/shop/cart
      title: Cart
      retired: []
      ---
      # Cart
      ## Behaviour
      - [r1] **When** the shopper applies a code, `cart` shall take ten percent off.
      """
    And the tracked file `features/cart.feature` holds:
      """
      Feature: Cart
        @r1 @deprecated
        Scenario: a code takes ten percent off (deprecated)
          Given a cart
      """
    And the tracked file `.shop/work/i1/w2.md` holds:
      """
      ---
      id: work-item/example.org/acme/shop/w2
      kind: work-item
      accepts: [cart#r1]
      ---
      # w2
      """
    And the release of this repository is `0.29.0`
    And a capability c1
    And this repository has the capability c1
    And the capability c1 has no language
    When the person upgrades this repository
    Then the upgrades service keeps the restated file r1
    And the upgrades service changes the capability c1
    And the upgrades service returns the restated file r1
    And the upgrades service returns the capability c1

  @r16
  Scenario: An upgrade to 0.30.0 rewrites old references and deprecated scenarios
    Given the tracked file `.shop/plugin-version` holds "0.29.0"
    And the tracked file `spec/index.md` holds:
      """
      ---
      id: bounded-context/example.org/acme/shop
      title: shop
      ---
      # shop
      """
    And the tracked file `spec/capabilities/cart.md` holds:
      """
      ---
      id: capability/example.org/acme/shop/cart
      title: Cart
      retired: []
      ---
      # Cart
      ## Behaviour
      - [r1] **When** the shopper applies a code, `cart` shall take ten percent off.
      """
    And the tracked file `features/cart.feature` holds:
      """
      Feature: Cart
        @r1 @deprecated
        Scenario: a code takes ten percent off (deprecated)
          Given a cart
      """
    And the tracked file `.shop/work/i1/w2.md` holds:
      """
      ---
      id: work-item/example.org/acme/shop/w2
      kind: work-item
      accepts: [cart#r1]
      ---
      # w2
      """
    And the release of this repository is `0.29.0`
    And a work-item file w1
    And a requirement r1
    And the work-item file w1 mentions the requirement r1
    And a work-item file w2
    And a requirement r2
    And the work-item file w2 mentions the requirement r2
    And a work-item file w3
    And a requirement r3
    And the work-item file w3 does not mention the requirement r3
    And a feature f1
    And a scenario s1
    And the scenario s1 has the `@deprecated` tag
    And the feature f1 holds the scenario s1
    And a feature f2
    And a scenario s2
    And the scenario s2 has the `@deprecated` tag
    And the feature f2 holds the scenario s2
    And a feature f3
    And a scenario s3
    And the scenario s3 has the `@deprecated` tag
    And the feature f3 does not hold the scenario s3
    When the person upgrades this repository
    Then the upgrades service changes the work-item file w1
    And the upgrades service changes the work-item file w2
    And the upgrades service does not change the work-item file w3
    And the upgrades service changes the feature f1
    And the upgrades service changes the feature f2
    And the upgrades service does not change the feature f3

  @r19
  Scenario: A session that starts with a plugin version file of no version is told so
    Given the tracked file `.shop/plugin-version` holds "banana"
    And a plugin version file p1
    And this repository has the plugin version file p1
    And the plugin version file p1 holds no version
    And a session s1
    And a content c1
    And the plugin version file p1 has the content c1
    When the session s1 starts
    Then the upgrades service notifies the session s1 of `holds no version`
    And the upgrades service notifies the session s1 of the content c1

  @r20
  Scenario: An upgrade to 0.31.0 freezes the work queue
    Given the tracked file `.shop/plugin-version` holds "0.30.0"
    And the tracked file `spec/index.md` holds:
      """
      ---
      id: bounded-context/example.org/acme/shop
      title: shop
      ---
      # shop
      """
    And the tracked file `spec/decisions/0001-one.md` holds:
      """
      ---
      id: design-decision/example.org/acme/shop/one
      summary: One decision.
      status: accepted
      tier: judgement
      ---
      # One
      ## Decision
      One.
      """
    And the tracked file `spec/decisions/index.md` holds:
      """
      # Decisions
      Written by hand, with no tier.
      """
    And the tracked file `.shop/work/i1/initiative.md` holds:
      """
      ---
      id: initiative/example.org/acme/shop/i1
      kind: initiative
      title: A cart
      status: started
      ---
      # i1
      """
    And the tracked file `.shop/work/requests/q1.md` holds:
      """
      ---
      id: request/example.org/acme/shop/q1
      kind: request
      asker: internal
      status: open
      turn: upstream
      ---
      # An intention
      """
    And the tracked file `.shop/work/requests/q2.md` holds:
      """
      ---
      id: request/example.org/acme/shop/q2
      kind: request
      asker: bounded-context/example.org/acme/web
      status: open
      turn: upstream
      ---
      # A peer's request
      """
    And the release of this repository is `0.30.0`
    When the person upgrades this repository
    Then the upgrades service keeps the frozen notice f1
    And the upgrades service changes the decisions index d1
    And this repository has the decisions index d1

  @r21
  Scenario: An upgrade to 0.31.0 relocates each live frozen request of another asker
    Given the tracked file `.shop/plugin-version` holds "0.30.0"
    And the tracked file `spec/index.md` holds:
      """
      ---
      id: bounded-context/example.org/acme/shop
      title: shop
      ---
      # shop
      """
    And the tracked file `spec/decisions/0001-one.md` holds:
      """
      ---
      id: design-decision/example.org/acme/shop/one
      summary: One decision.
      status: accepted
      tier: judgement
      ---
      # One
      ## Decision
      One.
      """
    And the tracked file `spec/decisions/index.md` holds:
      """
      # Decisions
      Written by hand, with no tier.
      """
    And the tracked file `.shop/work/i1/initiative.md` holds:
      """
      ---
      id: initiative/example.org/acme/shop/i1
      kind: initiative
      title: A cart
      status: started
      ---
      # i1
      """
    And the tracked file `.shop/work/requests/q1.md` holds:
      """
      ---
      id: request/example.org/acme/shop/q1
      kind: request
      asker: internal
      status: open
      turn: upstream
      ---
      # An intention
      """
    And the tracked file `.shop/work/requests/q2.md` holds:
      """
      ---
      id: request/example.org/acme/shop/q2
      kind: request
      asker: bounded-context/example.org/acme/web
      status: open
      turn: upstream
      ---
      # A peer's request
      """
    And the release of this repository is `0.30.0`
    And a frozen request f1
    And the asker of the frozen request f1 is not `internal`
    And the status of the frozen request f1 is not `delivered`
    And the status of the frozen request f1 is not `refused`
    And the status of the frozen request f1 is not `withdrawn`
    When the person upgrades this repository
    Then the upgrades service changes the frozen request f1

  @r22
  Scenario: An upgrade to 0.31.0 names each open initiative
    Given the tracked file `.shop/plugin-version` holds "0.30.0"
    And the tracked file `spec/index.md` holds:
      """
      ---
      id: bounded-context/example.org/acme/shop
      title: shop
      ---
      # shop
      """
    And the tracked file `spec/decisions/0001-one.md` holds:
      """
      ---
      id: design-decision/example.org/acme/shop/one
      summary: One decision.
      status: accepted
      tier: judgement
      ---
      # One
      ## Decision
      One.
      """
    And the tracked file `spec/decisions/index.md` holds:
      """
      # Decisions
      Written by hand, with no tier.
      """
    And the tracked file `.shop/work/i1/initiative.md` holds:
      """
      ---
      id: initiative/example.org/acme/shop/i1
      kind: initiative
      title: A cart
      status: started
      ---
      # i1
      """
    And the tracked file `.shop/work/requests/q1.md` holds:
      """
      ---
      id: request/example.org/acme/shop/q1
      kind: request
      asker: internal
      status: open
      turn: upstream
      ---
      # An intention
      """
    And the tracked file `.shop/work/requests/q2.md` holds:
      """
      ---
      id: request/example.org/acme/shop/q2
      kind: request
      asker: bounded-context/example.org/acme/web
      status: open
      turn: upstream
      ---
      # A peer's request
      """
    And the release of this repository is `0.30.0`
    And an initiative i1
    And this repository has the initiative i1
    And the status of the initiative i1 is not `done`
    And the status of the initiative i1 is not `abandoned`
    And an upgrade step u1
    And the release of the upgrade step u1 is `0.31.0`
    And an upgrade step u2
    And the release of the upgrade step u2 is `0.31.0`
    And an upgrade step u3
    And the release of the upgrade step u3 is `0.24.0`
    When the person upgrades this repository
    Then the upgrades service returns the upgrade step u1
    And the upgrades service returns the upgrade step u2
    And the upgrades service does not return the upgrade step u3
    And the upgrades service returns the initiative i1

  @r23
  Scenario: An upgrade to 0.31.0 names each live internal frozen request
    Given the tracked file `.shop/plugin-version` holds "0.30.0"
    And the tracked file `spec/index.md` holds:
      """
      ---
      id: bounded-context/example.org/acme/shop
      title: shop
      ---
      # shop
      """
    And the tracked file `spec/decisions/0001-one.md` holds:
      """
      ---
      id: design-decision/example.org/acme/shop/one
      summary: One decision.
      status: accepted
      tier: judgement
      ---
      # One
      ## Decision
      One.
      """
    And the tracked file `spec/decisions/index.md` holds:
      """
      # Decisions
      Written by hand, with no tier.
      """
    And the tracked file `.shop/work/i1/initiative.md` holds:
      """
      ---
      id: initiative/example.org/acme/shop/i1
      kind: initiative
      title: A cart
      status: started
      ---
      # i1
      """
    And the tracked file `.shop/work/requests/q1.md` holds:
      """
      ---
      id: request/example.org/acme/shop/q1
      kind: request
      asker: internal
      status: open
      turn: upstream
      ---
      # An intention
      """
    And the tracked file `.shop/work/requests/q2.md` holds:
      """
      ---
      id: request/example.org/acme/shop/q2
      kind: request
      asker: bounded-context/example.org/acme/web
      status: open
      turn: upstream
      ---
      # A peer's request
      """
    And the release of this repository is `0.30.0`
    And a frozen request f1
    And the asker of the frozen request f1 is `internal`
    And the status of the frozen request f1 is not `delivered`
    And the status of the frozen request f1 is not `refused`
    And the status of the frozen request f1 is not `withdrawn`
    When the person upgrades this repository
    Then the upgrades service returns the frozen request f1

  @r24
  Scenario: An upgrade to 0.32.0 names each term that violates v_t11
    Given the tracked file `.shop/plugin-version` holds "0.31.0"
    And the tracked file `spec/index.md` holds:
      """
      ---
      id: bounded-context/example.org/acme/shop
      title: shop
      language: codified-1
      ---
      # shop
      ## Glossary
      - **cart** (kind): the goods a shopper picks.
      - **shopper** (kind): a person who buys.
      - **pick** (event): a shopper puts goods in a cart. Forms: picks, picked.
      """
    And the release of this repository is `0.31.0`
    And an upgrade step u1
    And the release of the upgrade step u1 is `0.32.0`
    And an upgrade step u2
    And the release of the upgrade step u2 is `0.32.0`
    And an upgrade step u3
    And the release of the upgrade step u3 is `0.24.0`
    And a term t1
    And the term t1 violates `v_t11`
    And a term t2
    And the term t2 violates `v_t11`
    And a term t3
    And the term t3 does not violate `v_t11`
    When the person upgrades this repository
    Then the upgrades service changes the index file i1
    And this bounded context has the index file i1
    And the upgrades service returns the upgrade step u1
    And the upgrades service returns the upgrade step u2
    And the upgrades service does not return the upgrade step u3
    And the upgrades service returns the term t1
    And the upgrades service returns the term t2
    And the upgrades service does not return the term t3

  @r25
  Scenario: An upgrade to 0.33.0 rewrites the index file and every capability
    Given the tracked file `.shop/plugin-version` holds "0.32.1"
    And the tracked file `spec/index.md` holds:
      """
      ---
      id: bounded-context/example.org/acme/shop
      title: shop
      language: codified-1
      ---
      # shop
      ## Glossary
      - **cart** (noun): the goods a shopper picks.
      - **shopper** (noun): a person who buys.
      - **pick** (verb): a shopper puts goods in a cart. Forms: picks, picked. Frame: shopper picks cart.
      """
    And the tracked file `spec/capabilities/cart.md` holds:
      """
      ---
      id: capability/example.org/acme/shop/cart
      title: Cart
      language: codified-1
      retired: []
      unbuilt: []
      ---
      # Cart
      ## Behaviour
      ### [g1] picking
      - [r1] When a shopper picks a cart, the shopper shall pick the cart.
      """
    And the release of this repository is `0.32.1`
    And a capability c1
    And a capability c2
    And an upgrade step u1
    And the release of the upgrade step u1 is `0.33.0`
    And an upgrade step u2
    And the release of the upgrade step u2 is `0.33.0`
    And an upgrade step u3
    And the release of the upgrade step u3 is `0.24.0`
    When the person upgrades this repository
    Then the upgrades service changes the index file i1
    And this bounded context has the index file i1
    And the upgrades service changes the capability c1
    And the upgrades service changes the capability c2
    And the upgrades service returns the upgrade step u1
    And the upgrades service returns the upgrade step u2
    And the upgrades service does not return the upgrade step u3

  @r26
  Scenario: An upgrade to 0.34.0 names each term that violates w_value_kind
    Given the tracked file `.shop/plugin-version` holds "0.33.0"
    And the tracked file `spec/index.md` holds:
      """
      ---
      id: bounded-context/example.org/acme/shop
      title: shop
      language: codified-2
      ---
      # shop
      ## Glossary
      - **cart** (noun): the goods a shopper picks.
      - **status** (attribute of cart): Values: `open`, `paid`.
      """
    And the release of this repository is `0.33.0`
    And an upgrade step u1
    And the release of the upgrade step u1 is `0.34.0`
    And an upgrade step u2
    And the release of the upgrade step u2 is `0.34.0`
    And an upgrade step u3
    And the release of the upgrade step u3 is `0.24.0`
    And a term t1
    And the term t1 violates `w_value_kind`
    And a term t2
    And the term t2 violates `w_value_kind`
    And a term t3
    And the term t3 does not violate `w_value_kind`
    When the person upgrades this repository
    Then the upgrades service returns the upgrade step u1
    And the upgrades service returns the upgrade step u2
    And the upgrades service does not return the upgrade step u3
    And the upgrades service returns the term t1
    And the upgrades service returns the term t2
    And the upgrades service does not return the term t3

  @r27
  Scenario: An upgrade at the plugin's release changes nothing
    Given the release of this repository is `0.34.1`
    And the release of this plugin is `0.34.1`
    When the person upgrades this repository
    Then the upgrades service returns `no upgrade step is pending`
    And the upgrades service does not change a file

  @r28
  Scenario: A session that starts after the plugin's release is told to update the plugin
    Given the release of this repository is `0.23.1`
    And the release of this plugin is `0.23.0`
    And a session s1
    When the session s1 starts
    Then the upgrades service notifies the session s1 of `update the plugin`

  @r29
  Scenario: A session that starts at the plugin's release with no open initiative is told nothing (case 1)
    Given the tracked file `.shop/work/i1/initiative.md` holds:
      """
      ---
      id: initiative/example.org/acme/shop/i1
      kind: initiative
      status: done
      ---
      # i1
      """
    And the release of this repository is `0.34.1`
    And the release of this plugin is `0.34.1`
    And an initiative i1
    And this repository has the initiative i1
    And the status of the initiative i1 is `done`
    And a session s1
    When the session s1 starts
    Then the upgrades service does not notify the session s1 of an upgrade step
    And the upgrades service does not notify the session s1 of an initiative

  @r29
  Scenario: A session that starts at the plugin's release with no open initiative is told nothing (case 2)
    Given the tracked file `.shop/work/i1/initiative.md` holds:
      """
      ---
      id: initiative/example.org/acme/shop/i1
      kind: initiative
      status: done
      ---
      # i1
      """
    And the release of this repository is `0.34.1`
    And the release of this plugin is `0.34.1`
    And an initiative i1
    And this repository has the initiative i1
    And the status of the initiative i1 is `abandoned`
    And a session s1
    When the session s1 starts
    Then the upgrades service does not notify the session s1 of an upgrade step
    And the upgrades service does not notify the session s1 of an initiative

  @r32
  Scenario: A bounded context is not founded without a context id
    When the person founds this bounded context without a context id
    Then the upgrades service refuses this request
    And the upgrades service names this bounded context

  @r33
  Scenario: A bounded context is not founded with a context id that is no bounded context id
    Given a context id c1
    And the context id c1 does not conform to the bounded context id form
    When the person founds this bounded context with the context id c1
    Then the upgrades service refuses this request
    And the upgrades service names the context id c1

  @r34
  Scenario: A bounded context that has an index file is not founded and nothing changes
    Given the tracked file `spec/index.md` holds "# notes"
    And an index file i1
    And this bounded context has the index file i1
    And a context id c1
    When the person founds this bounded context with the context id c1
    Then the upgrades service refuses this request
    And the upgrades service names the index file i1
    And the upgrades service does not change a file

  @r35
  Scenario: A repository that has a shop directory is not founded on and nothing changes
    Given the tracked file `.shop/backlog/b1.md` holds "# b1"
    And a shop directory s1
    And this repository has the shop directory s1
    And a context id c1
    When the person founds this bounded context with the context id c1
    Then the upgrades service refuses this request
    And the upgrades service names the shop directory s1
    And the upgrades service does not change a file

  @r36
  Scenario: An upgrade rewrites a scenario conftest of the old form
    Given the release of this repository is `0.23.1`
    And the release of this plugin is `0.34.1`
    And a scenario conftest s1
    And this repository has the scenario conftest s1
    And the scenario conftest s1 conforms to the old scenario conftest form
    When the person upgrades this repository
    Then the upgrades service changes the scenario conftest s1
    And the upgrades service keeps the scenario conftest s1

  @r37
  Scenario: An upgrade names a scenario conftest of neither form and leaves it alone
    Given the release of this repository is `0.23.1`
    And the release of this plugin is `0.34.1`
    And a scenario conftest s1
    And this repository has the scenario conftest s1
    And the scenario conftest s1 does not conform to the old scenario conftest form
    And the scenario conftest s1 does not conform to the scenario conftest form
    When the person upgrades this repository
    Then the upgrades service returns the scenario conftest s1
    And the upgrades service does not change the scenario conftest s1

  @r41
  Scenario: Founding a bounded context with a context purpose writes it in the index file
    Given this bounded context has no index file
    And this repository has no shop directory
    And a context id c1
    And a context purpose c2
    When the person founds this bounded context with the context id c1 and the context purpose c2
    Then the upgrades service keeps the index file i1
    And the index file i1 has the context purpose c2
    And the upgrades service completes this request

  @r42
  Scenario: Founding a bounded context adds a name an anchored entry covers only at the top
    Given the tracked file `.gitignore` holds:
      """
      .venv/
      /__pycache__/
      .pytest_cache/
      .ruff_cache/
      """
    And this bounded context has no index file
    And this repository has no shop directory
    And an ignore file i1
    And this repository has the ignore file i1
    And the ignore file i1 does not conform to the ignore file form
    And a context id c1
    When the person founds this bounded context with the context id c1
    Then the upgrades service changes the ignore file i1
    And the upgrades service keeps the context scaffold c2
    And this repository has the context scaffold c2
    And the upgrades service keeps the ignore file i1
    And the upgrades service completes this request

  @r43
  Scenario: Founding a bounded context leaves an ignore file that conforms as git reads it alone
    Given the tracked file `.gitignore` holds:
      """
      .venv
      __pycache__
      .pytest_cache/
      .ruff_cache
      """
    And this bounded context has no index file
    And this repository has no shop directory
    And an ignore file i1
    And this repository has the ignore file i1
    And the ignore file i1 conforms to the ignore file form
    And a context id c1
    When the person founds this bounded context with the context id c1
    Then the upgrades service keeps the context scaffold c2
    And this repository has the context scaffold c2
    And the upgrades service does not change the ignore file i1
    And the upgrades service completes this request

  @r46
  Scenario: A bounded context founded on a branch other than the base branch names the branch
    Given this branch differs from this base branch
    And this bounded context has no index file
    And this repository has no shop directory
    And a context id c1
    When the person founds this bounded context with the context id c1
    Then the upgrades service keeps the context scaffold c2
    And this repository has the context scaffold c2
    And the upgrades service names this branch
    And the upgrades service completes this request

  @r48
  Scenario: An upgrade to 0.45.0 names each term, transition and requirement the stricter rules fail and rewrites the Composition
    Given the tracked file `.shop/plugin-version` holds "0.44.0"
    And the tracked file `spec/index.md` holds:
      """
      ---
      id: bounded-context/example.org/acme/shop
      title: shop
      language: codified-2
      ---
      # shop
      ## Composition
      ### Areas
      - cart: the goods a shopper picks.
      """
    And the release of this repository is `0.34.1`
    And the release of this plugin is `0.86.0`
    And a term t1
    And the term t1 violates `v_t13`
    And a term t2
    And the term t2 violates `v_t13`
    And a term t3
    And the term t3 does not violate `v_t13`
    And a term t4
    And the term t4 violates `v_t22`
    And a term t5
    And the term t5 violates `v_t22`
    And a term t6
    And the term t6 does not violate `v_t22`
    And a transition t7
    And the transition t7 violates `v_m9`
    And a transition t8
    And the transition t8 violates `v_m9`
    And a transition t9
    And the transition t9 does not violate `v_m9`
    And a requirement r1
    And the requirement r1 does not conform to the language reference
    And a requirement r2
    And the requirement r2 does not conform to the language reference
    When the person upgrades this repository
    Then the upgrades service changes the index file i1
    And this bounded context has the index file i1
    And the upgrades service returns the term t1
    And the upgrades service returns the term t2
    And the upgrades service does not return the term t3
    And the upgrades service returns the term t4
    And the upgrades service returns the term t5
    And the upgrades service does not return the term t6
    And the upgrades service returns the transition t7
    And the upgrades service returns the transition t8
    And the upgrades service does not return the transition t9
    And the upgrades service returns the requirement r1
    And the upgrades service returns the requirement r2

  @r49
  Scenario: An upgrade to 0.46.0 names each part of the domain model a module in its files
    Given the tracked file `.shop/plugin-version` holds "0.45.0"
    And the tracked file `spec/index.md` holds:
      """
      ---
      id: bounded-context/example.org/acme/shop
      title: shop
      language: codified-2
      ---
      # shop
      """
    And the tracked file `spec/model/cart.md` holds:
      """
      ---
      id: model/example.org/acme/shop/cart
      area: cart
      kind: core
      imports: []
      ---
      # The cart
      """
    And the tracked file `spec/vocabulary/cart.md` holds:
      """
      ---
      id: vocabulary/example.org/acme/shop/cart
      area: cart
      ---
      # The words of cart
      ## Terms
      """
    And the tracked file `spec/capabilities/checkout.md` holds:
      """
      ---
      id: capability/example.org/acme/shop/checkout
      title: Checkout
      area: cart
      language: codified-2
      retired: []
      ---
      # Checkout
      """
    And the release of this repository is `0.45.1`
    And the release of this plugin is `0.86.0`
    And a model file m1
    And the model file m1 does not conform to the model form
    And a model file m2
    And the model file m2 does not conform to the model form
    And a vocabulary file v1
    And the vocabulary file v1 does not conform to the vocabulary form
    And a vocabulary file v2
    And the vocabulary file v2 does not conform to the vocabulary form
    And a capability c1
    And the capability c1 does not conform to the capability form
    And a capability c2
    And the capability c2 does not conform to the capability form
    When the person upgrades this repository
    Then the upgrades service changes the model file m1
    And the upgrades service changes the model file m2
    And the upgrades service changes the vocabulary file v1
    And the upgrades service changes the vocabulary file v2
    And the upgrades service changes the capability c1
    And the upgrades service changes the capability c2
    And the upgrades service keeps the model file m3
    And the model file m3 conforms to the model form
    And the upgrades service keeps the vocabulary file v3
    And the vocabulary file v3 conforms to the vocabulary form
    And the upgrades service keeps the capability c3
    And the capability c3 conforms to the capability form

  @r50
  Scenario: An upgrade to 0.46.0 keeps the Behaviour section of a capability that has no requirement
    Given the tracked file `.shop/plugin-version` holds "0.45.0"
    And the tracked file `spec/index.md` holds:
      """
      ---
      id: bounded-context/example.org/acme/shop
      title: shop
      language: codified-2
      ---
      # shop
      """
    And the tracked file `spec/model/cart.md` holds:
      """
      ---
      id: model/example.org/acme/shop/cart
      area: cart
      kind: core
      imports: []
      ---
      # The cart
      """
    And the tracked file `spec/capabilities/checkout.md` holds:
      """
      ---
      id: capability/example.org/acme/shop/checkout
      title: Checkout
      narrator: the person
      group: service
      area: cart
      specifies: service cart
      language: codified-2
      retired: [g1, r1]
      unbuilt: []
      ---
      # Checkout
      ## Purpose
      A cart paid for.
      ## Behaviour
      """
    And the release of this repository is `0.45.1`
    And the release of this plugin is `0.86.0`
    And a capability c1
    And the capability c1 has no requirement
    When the person upgrades this repository
    Then the upgrades service changes the capability c1
    And the heading of the section s1 is `Behaviour`
    And the capability c1 has the section s1
    And the upgrades service keeps the capability c1

  @r52
  Scenario: Every command of shop exits 0 but on a crash, its outcome saying what it means, and an upgrade names what gates on an exit
    Given the tracked file `.shop/plugin-version` holds "0.52.4"
    And the tracked file `spec/index.md` holds:
      """
      ---
      id: bounded-context/example.org/acme/shop
      title: shop
      language: codified-2
      ---
      # shop
      """
    And the tracked file `.github/workflows/check.yml` holds:
      """
      jobs:
        check:
          steps:
            - run: shop spec check && echo checked
      """
    And the release of this repository is `0.52.1`
    And the release of this plugin is `0.86.0`
    And a status gate s1
    And a tracked file t1
    And the tracked file t1 holds the status gate s1
    When the person upgrades this repository
    Then the upgrades service returns the tracked file t1
    And the upgrades service returns the status gate s1
    And the upgrades service keeps the tracked file t1

  @r53
  Scenario: An upgrade to 0.47.0 writes the kind of each file that has none
    Given the tracked file `.shop/plugin-version` holds "0.46.1"
    And the tracked file `spec/index.md` holds:
      """
      ---
      id: bounded-context/example.org/acme/shop
      title: shop
      language: codified-2
      ---
      # shop
      """
    And the tracked file `spec/decisions/0001-one-cart.md` holds:
      """
      ---
      id: design-decision/example.org/acme/shop/one-cart
      summary: "One cart a customer."
      date: 2026-01-01
      status: accepted
      tier: judgement
      ---
      # 0001. One cart
      """
    And the tracked file `spec/decisions/0002-one-checkout.md` holds:
      """
      ---
      id: design-decision/example.org/acme/shop/one-checkout
      kind: design-decision
      summary: "One checkout a cart."
      date: 2026-01-01
      status: accepted
      tier: judgement
      ---
      # 0002. One checkout
      """
    And the tracked file `spec/vocabulary/cart.md` holds:
      """
      ---
      id: vocabulary/example.org/acme/shop/cart
      module: cart
      ---
      # The words of cart
      ## Terms
      """
    And the tracked file `spec/capabilities/checkout.md` holds:
      """
      ---
      id: capability/example.org/acme/shop/checkout
      title: Checkout
      module: cart
      language: codified-2
      retired: []
      ---
      # Checkout
      """
    And the release of this repository is `0.46.1`
    And the release of this plugin is `0.86.0`
    And a design-decision d1
    And the design-decision d1 does not conform to the kind form
    And a design-decision d2
    And the design-decision d2 does not conform to the kind form
    And a capability c1
    And the capability c1 does not conform to the kind form
    And a capability c2
    And the capability c2 does not conform to the kind form
    And a vocabulary file v1
    And the vocabulary file v1 does not conform to the kind form
    And a vocabulary file v2
    And the vocabulary file v2 does not conform to the kind form
    And an index file i1
    And the index file i1 does not conform to the kind form
    And an index file i2
    And the index file i2 does not conform to the kind form
    When the person upgrades this repository
    Then the upgrades service changes the design-decision d1
    And the upgrades service changes the design-decision d2
    And the upgrades service changes the capability c1
    And the upgrades service changes the capability c2
    And the upgrades service changes the vocabulary file v1
    And the upgrades service changes the vocabulary file v2
    And the upgrades service changes the index file i1
    And the upgrades service changes the index file i2
    And the upgrades service keeps the design-decision d3
    And the design-decision d3 conforms to the kind form

  @r54
  Scenario: A bounded context founded imports the base pack and writes its index file and universal conditions in the kind form
    Given this bounded context has no index file
    And this repository has no shop directory
    And a context id c1
    When the person founds this bounded context with the context id c1
    Then the upgrades service keeps the bounded context b1
    And the bounded context b1 imports `base`
    And the upgrades service keeps the index file i1
    And the index file i1 conforms to the kind form
    And the upgrades service keeps the capability c2
    And the capability c2 conforms to the kind form
    And the upgrades service completes this request

  @r56
  Scenario: An upgrade to 0.47.0 changes an index file that mentions the old modules folder
    Given the tracked file `.shop/plugin-version` holds "0.46.1"
    And the tracked file `spec/index.md` holds:
      """
      ---
      id: bounded-context/example.org/acme/shop
      kind: bounded-context
      title: shop
      language: codified-2
      ---
      # shop
      The model is `spec/model/<module>.md`.
      """
    And the tracked file `spec/model/cart.md` holds:
      """
      ---
      id: module/example.org/acme/shop/cart
      kind: module
      imports: []
      ---
      # The cart
      """
    And the release of this repository is `0.46.1`
    And the release of this plugin is `0.86.0`
    And a model file m1
    And an old modules folder o1
    And the old modules folder o1 holds the model file m1
    And an index file i1
    And this bounded context has the index file i1
    And the index file i1 mentions the old modules folder o1
    When the person upgrades this repository
    Then the upgrades service changes the index file i1

  @r57
  Scenario: An upgrade to 0.47.0 moves the old modules folder to the modules folder
    Given the tracked file `.shop/plugin-version` holds "0.46.1"
    And the tracked file `spec/index.md` holds:
      """
      ---
      id: bounded-context/example.org/acme/shop
      kind: bounded-context
      title: shop
      language: codified-2
      ---
      # shop
      The model is `spec/model/<module>.md`.
      """
    And the tracked file `spec/model/cart.md` holds:
      """
      ---
      id: module/example.org/acme/shop/cart
      kind: module
      imports: []
      ---
      # The cart
      """
    And the tracked file `README.md` holds "The cart is kept in spec/model/cart.md."
    And the tracked file `CHANGELOG.md` holds "0.46.0 keeps the cart in spec/model/cart.md."
    And the release of this repository is `0.46.1`
    And the release of this plugin is `0.86.0`
    And a model file m1
    And an old modules folder o1
    And the old modules folder o1 holds the model file m1
    And a tracked file t1
    And an old modules folder o2
    And the tracked file t1 relies on the old modules folder o2
    And a tracked file t2
    And an old modules folder o3
    And the tracked file t2 relies on the old modules folder o3
    And a tracked file t3
    And an old modules folder o4
    And the tracked file t3 does not rely on the old modules folder o4
    When the person upgrades this repository
    Then the upgrades service keeps the modules folder m2
    And the modules folder m2 holds the model file m1
    And the upgrades service does not keep an old modules folder
    And the upgrades service returns the tracked file t1
    And the upgrades service returns the tracked file t2
    And the upgrades service does not return the tracked file t3

  @r58
  Scenario: An upgrade to 0.48.0 writes the kind of a capability of an adapter spec
    Given the tracked file `.shop/plugin-version` holds "0.47.0"
    And the tracked file `spec/index.md` holds:
      """
      ---
      id: bounded-context/example.org/acme/shop
      kind: bounded-context
      title: shop
      language: codified-2
      ---
      # shop
      """
    And the tracked file `adapters/depot/spec/index.md` holds:
      """
      ---
      id: bounded-context/example.org/acme/shop/adapter/depot
      kind: adapter
      title: depot
      language: codified-2
      ---
      # depot
      """
    And the tracked file `adapters/depot/spec/capabilities/stock.md` holds:
      """
      ---
      id: capability/example.org/acme/shop/adapter/depot/stock
      title: Stock
      module: stock
      language: codified-2
      retired: []
      ---
      # Stock
      """
    And the release of this repository is `0.47.0`
    And the release of this plugin is `0.86.0`
    And a capability c1
    And the capability c1 does not conform to the kind form
    And an adapter spec a1
    And the adapter spec a1 holds the capability c1
    When the person upgrades this repository
    Then the upgrades service changes the capability c1
    And the upgrades service keeps the capability c2
    And the capability c2 conforms to the kind form

  @r59
  Scenario: An upgrade to 0.48.0 names the module of a capability of an adapter spec
    Given the tracked file `.shop/plugin-version` holds "0.47.0"
    And the tracked file `spec/index.md` holds:
      """
      ---
      id: bounded-context/example.org/acme/shop
      kind: bounded-context
      title: shop
      language: codified-2
      ---
      # shop
      """
    And the tracked file `adapters/depot/spec/index.md` holds:
      """
      ---
      id: bounded-context/example.org/acme/shop/adapter/depot
      kind: adapter
      title: depot
      language: codified-2
      ---
      # depot
      """
    And the tracked file `adapters/depot/spec/capabilities/stock.md` holds:
      """
      ---
      id: capability/example.org/acme/shop/adapter/depot/stock
      title: Stock
      narrator: the person
      group: service
      area: stock
      language: codified-2
      retired: []
      ---
      # Stock
      """
    And the release of this repository is `0.47.0`
    And the release of this plugin is `0.86.0`
    And a capability c1
    And the capability c1 does not conform to the capability form
    And an adapter spec a1
    And the adapter spec a1 holds the capability c1
    When the person upgrades this repository
    Then the upgrades service changes the capability c1
    And the upgrades service keeps the capability c2
    And the capability c2 conforms to the capability form

  @r60
  Scenario: An upgrade to 0.48.0 moves the old modules folder of an adapter spec to its modules folder
    Given the tracked file `.shop/plugin-version` holds "0.47.0"
    And the tracked file `spec/index.md` holds:
      """
      ---
      id: bounded-context/example.org/acme/shop
      kind: bounded-context
      title: shop
      language: codified-2
      ---
      # shop
      """
    And the tracked file `adapters/depot/spec/index.md` holds:
      """
      ---
      id: bounded-context/example.org/acme/shop/adapter/depot
      kind: adapter
      title: depot
      language: codified-2
      ---
      # depot
      """
    And the tracked file `adapters/depot/spec/model/stock.md` holds:
      """
      ---
      id: module/example.org/acme/shop/adapter/depot/stock
      kind: module
      imports: []
      ---
      # The stock
      """
    And the release of this repository is `0.47.0`
    And the release of this plugin is `0.86.0`
    And a model file m1
    And an old modules folder o1
    And the old modules folder o1 holds the model file m1
    And an adapter spec a1
    And the adapter spec a1 holds the old modules folder o1
    When the person upgrades this repository
    Then the upgrades service keeps the modules folder m2
    And the modules folder m2 holds the model file m1
    And the upgrades service does not keep an old modules folder

  @r63
  Scenario: Relocating a bounded context writes the kind of its index file, design-decisions and capabilities
    Given the tracked file `spec/index.md` holds:
      """
      ---
      id: bounded-context/shop
      title: shop
      ---
      # shop
      """
    And the tracked file `decisions/0001-a.md` holds:
      """
      ---
      id: decision/0001-a
      status: accepted
      ---
      # a
      """
    And the tracked file `spec/capabilities/thing.md` holds:
      """
      ---
      title: thing
      narrator: a client
      group: service
      rests_on: []
      retired: []
      ---
      # thing
      ## Purpose
      Something.
      ## Behaviour
      - [r1] **When** a, `thing` shall a.
      """
    And an index file i1
    And the index file i1 does not conform to the kind form
    And a bounded context b1
    And the bounded context b1 has the index file i1
    When the person relocates the bounded context b1
    Then the upgrades service keeps the index file i2
    And the index file i2 conforms to the kind form
    And the upgrades service keeps the design-decision d1
    And the design-decision d1 conforms to the kind form
    And the upgrades service keeps the capability c1
    And the capability c1 conforms to the kind form

  @r64
  Scenario: A repository before 0.47.0 is not upgraded while a batch is open (case 1)
    Given the release of this repository is `0.23.1`
    And a batch b1
    And the status of the batch b1 is `building`
    When the person upgrades this repository
    Then the upgrades service refuses this request
    And the upgrades service names the batch b1
    And the upgrades service does not change a file

  @r64
  Scenario: A repository before 0.47.0 is not upgraded while a batch is open (case 2)
    Given the release of this repository is `0.23.1`
    And a batch b1
    And the status of the batch b1 is `in-review`
    When the person upgrades this repository
    Then the upgrades service refuses this request
    And the upgrades service names the batch b1
    And the upgrades service does not change a file

  @r64
  Scenario: A repository before 0.47.0 is not upgraded while a batch is open (case 3)
    Given the release of this repository is `0.23.1`
    And a batch b1
    And the status of the batch b1 is `awaiting-merge`
    When the person upgrades this repository
    Then the upgrades service refuses this request
    And the upgrades service names the batch b1
    And the upgrades service does not change a file

  @r65
  Scenario: A session that starts with no shop directory is told to set up the repository or type /tutorial
    Given the tracked file `README.md` holds "No shop here."
    And this repository has no shop directory
    And a session s1
    When the session s1 starts
    Then the upgrades service notifies the session s1 of `Set up this repository for the plugin`
    And the upgrades service notifies the session s1 of `/tutorial`
    And the upgrades service does not change a file

  @r66
  Scenario: A session offered an upgrade is told the steps and that the upgrade commits and pushes
    Given the tracked file `.shop/plugin-version` holds "0.23.1"
    And the release of this repository is `0.23.1`
    And a session s1
    And an upgrade step u1
    And an upgrade step u2
    When the session s1 starts
    Then the upgrades service notifies the session s1 of the release of this repository
    And the upgrades service notifies the session s1 of the upgrade step u1
    And the upgrades service notifies the session s1 of the upgrade step u2
    And the upgrades service notifies the session s1 of `only on the person's yes`
    And the upgrades service notifies the session s1 of `commits`
    And the upgrades service notifies the session s1 of `pushes`

  @r67
  Scenario: upgrades#r30 is reworded to the general rule: every upgrade step not after this repository's release, no step pending
    Given an upgrade step u1
    And the release of the upgrade step u1 is `0.24.0`
    And the release of this repository is `0.24.0`
    And the release of this plugin is `0.34.1`
    When the person upgrades this repository
    Then the upgrades service returns `no upgrade step is pending`
    And the upgrades service changes the plugin version file p1
    And this repository has the plugin version file p1
    And the upgrades service keeps the plugin version file p1

  @r68
  Scenario: An upgrade keeps an instructions file that holds no old program name
    Given the tracked file `docs/guide.md` holds:
      """
      # Guide
      The session once ran `work run` for this.
      ~~~console
      $ shop work ready b2
      work ready: b2 "notes remove keeps the note" is not passing:
        cause | work show prints the status of an item
      ~~~
      """
    And the release of this repository is `0.23.1`
    And the release of this plugin is `0.34.1`
    And an instructions file i1
    And this repository has the instructions file i1
    And the instructions file i1 holds no old program name
    When the person upgrades this repository
    Then the upgrades service keeps the instructions file i1

  @r69
  Scenario: An upgrade of a repository before 0.45.0 rewrites an old program name of an instructions file
    Given the release of this repository is `0.23.1`
    And the release of this plugin is `0.34.1`
    And an instructions file i1
    And this repository has the instructions file i1
    And an old program name o1
    And the instructions file i1 holds the old program name o1
    When the person upgrades this repository
    Then the upgrades service changes the old program name o1
    And the upgrades service keeps the instructions file i1

  @r70
  Scenario: An upgrade from 0.45.0 or later keeps an old program name of an instructions file
    Given the release of this repository is `0.45.0`
    And the release of this plugin is `0.86.0`
    And an instructions file i1
    And this repository has the instructions file i1
    And an old program name o1
    And the instructions file i1 holds the old program name o1
    When the person upgrades this repository
    Then the upgrades service does not change the old program name o1

  @r71
  Scenario: An upgrade rewrites each requirement group of a capability as its requirement under its own heading, with the group's title
    Given the tracked file `spec/capabilities/notes.md` holds:
      """
      ---
      id: capability/example.org/acme/shop/notes
      kind: capability
      title: Notes
      narrator: the person
      group: service
      module: notes
      language: codified-2
      retired: []
      unbuilt: []
      ---
      # Notes
      ## Purpose
      Notes kept.
      ## Behaviour
      ### [g1] A note added is kept
      - [r1] When the person adds a note, the notes service shall keep the note.
      """
    And the release of this repository is `0.23.1`
    And the release of this plugin is `0.34.1`
    And a requirement group r1
    And a capability c1
    And the capability c1 has the requirement group r1
    And a requirement r2
    And the requirement group r1 has the requirement r2
    And a requirement group r4
    And the capability c1 has the requirement group r4
    When the person upgrades this repository
    Then the upgrades service changes the capability c1
    And the requirement r2 has the requirement title r3
    And the upgrades service keeps the requirement r2
    And the upgrades service does not keep the requirement group r4

  @r72
  Scenario: An upgrade keeps the job a requirement group serves as its requirement's serves line
    Given the release of this repository is `0.23.1`
    And the release of this plugin is `0.34.1`
    And a requirement group r1
    And a job j1
    And the requirement group r1 serves the job j1
    And a requirement r2
    And a capability c1
    And the capability c1 has the requirement r2
    And the requirement group r1 has the requirement r2
    When the person upgrades this repository
    Then the requirement r2 serves the job j1
    And the upgrades service keeps the requirement r2

  @r73
  Scenario: An upgrade keeps a requirement group's given block as its requirement's
    Given the release of this repository is `0.23.1`
    And the release of this plugin is `0.34.1`
    And a given block g1
    And a requirement group r1
    And the requirement group r1 has the given block g1
    And a requirement r2
    And a capability c1
    And the capability c1 has the requirement r2
    And the requirement group r1 has the requirement r2
    When the person upgrades this repository
    Then the requirement r2 has the given block g1
    And the upgrades service keeps the requirement r2

  @r74
  Scenario: An upgrade keeps the operation a requirement group joins as its requirement's graph line
    Given the release of this repository is `0.23.1`
    And the release of this plugin is `0.34.1`
    And a requirement group r1
    And an operation o1
    And the requirement group r1 joins the operation o1
    And a requirement r2
    And a capability c1
    And the capability c1 has the requirement r2
    And the requirement group r1 has the requirement r2
    When the person upgrades this repository
    Then the requirement r2 joins the operation o1
    And the upgrades service keeps the requirement r2

  @r75
  Scenario: An upgrade rewrites an item's given block of a requirement group to the group's requirement id
    Given the release of this repository is `0.23.1`
    And the release of this plugin is `0.34.1`
    And a given block g1
    And a requirement group r1
    And the requirement group r1 has the given block g1
    And an item i1
    And the item i1 holds the given block g1
    And a requirement r2
    And the requirement group r1 has the requirement r2
    When the person upgrades this repository
    Then the upgrades service changes the item i1
    And the requirement r2 has the given block g2
    And the item i1 holds the given block g2
    And the upgrades service keeps the item i1

  @r76
  Scenario: An upgrade rewrites an item's graph line of a requirement group to the group's requirement id
    Given the release of this repository is `0.23.1`
    And the release of this plugin is `0.34.1`
    And a graph line g1
    And a requirement group r1
    And the graph line g1 is for the requirement group r1
    And an item i1
    And the item i1 holds the graph line g1
    And a requirement r2
    And the requirement group r1 has the requirement r2
    When the person upgrades this repository
    Then the upgrades service changes the item i1
    And the graph line g2 is for the requirement r2
    And the item i1 holds the graph line g2
    And the upgrades service keeps the item i1

  @r77
  Scenario: An upgrade leaves a capability whose requirements no group has unchanged, so it can run again
    Given the release of this repository is `0.23.1`
    And the release of this plugin is `0.34.1`
    And a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And no requirement group has a requirement of the capability c1
    When the person upgrades this repository
    Then the upgrades service does not change the capability c1

  @r80
  Scenario: An upgrade on a plugin of 0.85.x keeps each requirement group, whatever the repository's release
    Given the release of this plugin is `0.85.1`
    And the release of this repository is `0.23.1`
    And a requirement group r1
    And a capability c1
    And the capability c1 has the requirement group r1
    And a requirement r2
    And the requirement group r1 has the requirement r2
    When the person upgrades this repository
    Then the upgrades service does not change the capability c1

  @r81
  Scenario: A query on a plugin of 0.85.x offers no requirement groups upgrade step, whatever the repository's release
    Given the release of this plugin is `0.85.1`
    And a plugin version file p1
    And this repository has the plugin version file p1
    And the release of this repository is `0.24.0`
    And an upgrade step u1
    And the release of the upgrade step u1 is `0.85.0`
    When the person queries this repository
    Then the upgrades service returns the release of this repository
    And the upgrades service does not return the upgrade step u1

  @r82
  Scenario: An upgrade rewrites each group id of a test module that binds a capability's feature to the id of the group's requirement
    Given the release of this repository is `0.23.1`
    And the release of this plugin is `0.34.1`
    And a feature f1
    And a capability c1
    And the capability c1 has the feature f1
    And a test module t1
    And the test module t1 binds the feature f1
    And an upgrade step u1
    And the upgrade step u1 rewrites the capability c1
    And a requirement group r1
    And the capability c1 has the requirement group r1
    And a group id g1
    And the requirement group r1 has the group id g1
    And the test module t1 holds the group id g1
    And a requirement r2
    And the requirement group r1 has the requirement r2
    When the person upgrades this repository
    Then the upgrades service changes the test module t1
    And the requirement group r1 has the requirement r3
    And the requirement r3 has the requirement id r4
    And the test module t1 holds the requirement id r4
    And the upgrades service keeps the test module t1

  @r83
  Scenario: An upgrade names a group id of a test module that no group of a capability it binds has, and leaves the test module unchanged
    Given the release of this repository is `0.23.1`
    And the release of this plugin is `0.34.1`
    And a group id g1
    And a test module t1
    And the test module t1 holds the group id g1
    And the test module t1 binds no feature
    When the person upgrades this repository
    Then the upgrades service names the test module t1
    And the upgrades service names the group id g1
    And the upgrades service does not change the test module t1

  @r85
  Scenario: An upgrade keeps a group id of a test module whose capability it leaves in groups, unchanged and not named
    Given the release of this repository is `0.23.1`
    And the release of this plugin is `0.34.1`
    And a feature f1
    And a capability c1
    And the capability c1 has the feature f1
    And a test module t1
    And the test module t1 binds the feature f1
    And a requirement group r1
    And the capability c1 has the requirement group r1
    And a group id g1
    And the requirement group r1 has the group id g1
    And the test module t1 holds the group id g1
    And no upgrade step rewrites the capability c1
    When the person upgrades this repository
    Then the upgrades service does not change the group id g1
    And the upgrades service does not name the group id g1

  @r86
  Scenario: An upgrade leaves a test module unchanged that holds the group id of a group with several requirements
    Given the release of this repository is `0.23.1`
    And the release of this plugin is `0.34.1`
    And a feature f1
    And a capability c1
    And the capability c1 has the feature f1
    And a test module t1
    And the test module t1 binds the feature f1
    And a requirement group r1
    And the capability c1 has the requirement group r1
    And a group id g1
    And the requirement group r1 has the group id g1
    And the test module t1 holds the group id g1
    And a requirement r2
    And the requirement group r1 has the requirement r2
    And a requirement r3
    And the requirement group r1 has the requirement r3
    When the person upgrades this repository
    Then the upgrades service names the test module t1
    And the upgrades service names the group id g1
    And the upgrades service does not change the group id g1

  @r87
  Scenario: A query on a plugin of 0.86.0 or later offers a repository of 0.85.x the requirement groups upgrade step, keyed 0.86.0
    Given the release of this plugin is `0.86.0`
    And the release of this repository is `0.85.0`
    And a requirement group r1
    And a capability c1
    And the capability c1 has the requirement group r1
    And a requirement r2
    And the requirement group r1 has the requirement r2
    When the person queries this repository
    Then the upgrades service returns the release of this repository
    And the upgrades service returns the upgrade step u1
    And the release of the upgrade step u1 is `0.86.0`

  @r88
  Scenario: An upgrade links an item to each quote its notes name, the notes unchanged
    Given the release of this repository is `0.23.1`
    And the release of this plugin is `0.34.1`
    And a shaping note s1
    And an item i1
    And the item i1 has the shaping note s1
    And a quote q1
    And the shaping note s1 mentions the quote q1
    And a shop directory s2
    And this repository has the shop directory s2
    And the shop directory s2 holds the quote q1
    When the person upgrades this repository
    Then the item i1 refers to the quote q1
    And the upgrades service keeps the item i1
    And the upgrades service does not change the shaping note s1

  @r89
  Scenario: An upgrade links an item to each decision its notes name, the notes unchanged
    Given the tracked file `.shop/backlog/i1.md` holds:
      """
      # Notes print
      ## Notes
      As decision 0001 says.
      """
    And the tracked file `.shop/backlog/i2.md` holds:
      """
      # Notes sort
      ## Notes
      As design-decision/a-note-is-kept says.
      """
    And the release of this repository is `0.23.1`
    And the release of this plugin is `0.34.1`
    And a shaping note s1
    And an item i1
    And the item i1 has the shaping note s1
    And a design-decision d1
    And the shaping note s1 mentions the design-decision d1
    And an index entry i2
    And the design-decision d1 has the index entry i2
    And this decisions index holds the index entry i2
    When the person upgrades this repository
    Then the item i1 refers to the design-decision d1
    And the upgrades service keeps the item i1
    And the upgrades service does not change the shaping note s1

  @r94
  Scenario: An upgrade run again adds no second link to a quote
    Given the release of this repository is `0.23.1`
    And the release of this plugin is `0.34.1`
    And a shaping note s1
    And an item i1
    And the item i1 has the shaping note s1
    And a quote q1
    And the shaping note s1 mentions the quote q1
    And the item i1 refers to the quote q1
    And a quote q2
    And a quote q3
    When the person upgrades this repository
    Then the upgrades service keeps the item i2
    And the item i2 refers to one quote
    And the upgrades service does not change the shaping note s1

  @r95
  Scenario: An upgrade run again adds no second link to a decision
    Given the release of this repository is `0.23.1`
    And the release of this plugin is `0.34.1`
    And a shaping note s1
    And an item i1
    And the item i1 has the shaping note s1
    And a design-decision d1
    And the shaping note s1 mentions the design-decision d1
    And the item i1 refers to the design-decision d1
    And a design-decision d2
    And a design-decision d3
    When the person upgrades this repository
    Then the upgrades service keeps the item i2
    And the item i2 refers to one design-decision
    And the upgrades service does not change the shaping note s1

  @r96
  Scenario: An upgrade links an item once to a quote its note names more than once
    Given the tracked file `.shop/backlog/i1.md` holds:
      """
      # Notes print
      ## Notes
      The person: quote-1. Settled with quote-1.
      """
    And the release of this repository is `0.23.1`
    And the release of this plugin is `0.34.1`
    And a shaping note s1
    And an item i1
    And the item i1 has the shaping note s1
    And a quote q1
    And the shaping note s1 mentions the quote q1
    And a shop directory s2
    And this repository has the shop directory s2
    And the shop directory s2 holds the quote q1
    And the item i1 refers to no quote
    And a quote q2
    And a quote q3
    When the person upgrades this repository
    Then the upgrades service keeps the item i2
    And the item i2 refers to one quote

  @r97
  Scenario: An upgrade links an item once to a decision its note names more than once
    Given the tracked file `.shop/backlog/i1.md` holds:
      """
      # Notes print
      ## Notes
      As decision 0001 says, design-decision/a-note-is-kept.
      """
    And the release of this repository is `0.23.1`
    And the release of this plugin is `0.34.1`
    And a shaping note s1
    And an item i1
    And the item i1 has the shaping note s1
    And a design-decision d1
    And the shaping note s1 mentions the design-decision d1
    And an index entry i2
    And the design-decision d1 has the index entry i2
    And this decisions index holds the index entry i2
    And the item i1 refers to no design-decision
    And a design-decision d2
    And a design-decision d3
    When the person upgrades this repository
    Then the upgrades service keeps the item i3
    And the item i3 refers to one design-decision

  @r98
  Scenario: An upgrade makes the item that an item derives from its origin
    Given the release of this repository is `0.23.1`
    And the release of this plugin is `0.34.1`
    And a source item s1
    And the source item s1 exists
    And an item i1
    And the item i1 derives from the source item s1
    And the item i1 has no origin
    When the person upgrades this repository
    Then the origin o1 names the source item s1
    And the item i1 has the origin o1
    And the upgrades service keeps the item i1
    And the upgrades service keeps the item i2
    And the item i2 does not derive from the source item s1

  @r99
  Scenario: An upgrade leaves the origin of an item that has one and takes out what it derives from
    Given the release of this repository is `0.23.1`
    And the release of this plugin is `0.34.1`
    And a source item s1
    And the source item s1 exists
    And an item i1
    And the item i1 derives from the source item s1
    And an origin o1
    And the item i1 has the origin o1
    When the person upgrades this repository
    Then the upgrades service does not change the origin o2
    And the item i1 has the origin o2
    And the upgrades service keeps the item i2
    And the item i2 does not derive from the source item s1

  @r100
  Scenario: An upgrade makes the context request an item was taken in from its origin
    Given the release of this repository is `0.23.1`
    And the release of this plugin is `0.34.1`
    And an item i1
    And a context request c1
    And the item i1 refers to the context request c1
    And the item i1 has no origin
    And the item i1 derives from no item
    When the person upgrades this repository
    Then the origin o1 names the context request c1
    And the item i1 has the origin o1
    And the upgrades service keeps the item i1

  @r101
  Scenario: An upgrade makes the one quote of an item's opening note its origin
    Given the release of this repository is `0.23.1`
    And the release of this plugin is `0.34.1`
    And an item i1
    And the item i1 has no origin
    And the item i1 derives from no item
    And the item i1 refers to no context request
    And an opening note o1
    And the item i1 has the opening note o1
    And a quote q1
    And the opening note o1 mentions the quote q1
    When the person upgrades this repository
    Then the origin o2 names the quote q1
    And the item i1 has the origin o2
    And the upgrades service keeps the item i1

  @r102
  Scenario: An upgrade makes the review finding of an opening note that does not name one quote the item's origin (case 1)
    Given the release of this repository is `0.23.1`
    And the release of this plugin is `0.34.1`
    And an item i1
    And the item i1 has no origin
    And the item i1 derives from no item
    And the item i1 refers to no context request
    And an opening note o1
    And the item i1 has the opening note o1
    And a review finding r1
    And the opening note o1 mentions the review finding r1
    And the opening note o1 mentions no quote
    When the person upgrades this repository
    Then the origin o2 names the review finding r1
    And the item i1 has the origin o2
    And the upgrades service keeps the item i1

  @r102
  Scenario: An upgrade makes the review finding of an opening note that does not name one quote the item's origin (case 2)
    Given the release of this repository is `0.23.1`
    And the release of this plugin is `0.34.1`
    And an item i1
    And the item i1 has no origin
    And the item i1 derives from no item
    And the item i1 refers to no context request
    And an opening note o1
    And the item i1 has the opening note o1
    And a review finding r1
    And the opening note o1 mentions the review finding r1
    And a quote q1
    And the opening note o1 mentions the quote q1
    And a quote q2
    And the opening note o1 mentions the quote q2
    When the person upgrades this repository
    Then the origin o2 names the review finding r1
    And the item i1 has the origin o2
    And the upgrades service keeps the item i1

  @r103
  Scenario: An upgrade makes the batch of an opening note that names neither one quote nor a review finding the item's origin (case 1)
    Given the release of this repository is `0.23.1`
    And the release of this plugin is `0.34.1`
    And an item i1
    And the item i1 has no origin
    And the item i1 derives from no item
    And the item i1 refers to no context request
    And an opening note o1
    And the item i1 has the opening note o1
    And a batch b1
    And the opening note o1 mentions the batch b1
    And the opening note o1 mentions no review finding
    And the opening note o1 mentions no quote
    When the person upgrades this repository
    Then the origin o2 names the batch b1
    And the item i1 has the origin o2
    And the upgrades service keeps the item i1

  @r103
  Scenario: An upgrade makes the batch of an opening note that names neither one quote nor a review finding the item's origin (case 2)
    Given the release of this repository is `0.23.1`
    And the release of this plugin is `0.34.1`
    And an item i1
    And the item i1 has no origin
    And the item i1 derives from no item
    And the item i1 refers to no context request
    And an opening note o1
    And the item i1 has the opening note o1
    And a batch b1
    And the opening note o1 mentions the batch b1
    And the opening note o1 mentions no review finding
    And a quote q1
    And the opening note o1 mentions the quote q1
    And a quote q2
    And the opening note o1 mentions the quote q2
    When the person upgrades this repository
    Then the origin o2 names the batch b1
    And the item i1 has the origin o2
    And the upgrades service keeps the item i1

  @r104
  Scenario: The person is told of each context of the shop that needs an upgrade, wherever in the shop the session starts
    Given a context folder c1
    And this shop has the context folder c1
    And a repository r1
    And the context folder c1 holds the repository r1
    And the release of the repository r1 is `0.23.1`
    And the release of this plugin is `0.34.1`
    And an upgrade step u1
    And the release of the upgrade step u1 is `0.24.0`
    And a session s1
    And a context name c2
    And the context folder c1 has the context name c2
    And a context name c3
    And the context folder c1 has the context name c3
    And a context name c4
    And the context folder c1 does not have the context name c4
    When the session s1 starts
    Then the upgrades service notifies the person of `an upgrade is needed`
    And the upgrades service notifies the person of the context name c2
    And the upgrades service notifies the person of the context name c3
    And the upgrades service does not notify the person of the context name c4
    And the upgrades service notifies the person of the release of the repository r1
    And the upgrades service notifies the person of the release of this plugin
    And the upgrades service notifies the person of `ask for the upgrade`
    And the upgrades service does not change a file

  @r105
  Scenario: The person is told once of each context of the shop that the plugin changed and needs no upgrade, wherever in the shop the session starts
    Given a context folder c1
    And this shop has the context folder c1
    And a repository r1
    And the context folder c1 holds the repository r1
    And the release of the repository r1 is `0.23.1`
    And the release of this plugin is `0.34.1`
    And an upgrade step u1
    And the release of the upgrade step u1 is `0.23.0`
    And a plugin notice p1
    And the plugin notice p1 is for the context folder c1
    And the release of the plugin notice p1 is `0.86.0`
    And a session s1
    And a context name c2
    And the context folder c1 has the context name c2
    And a context name c3
    And the context folder c1 has the context name c3
    And a context name c4
    And the context folder c1 does not have the context name c4
    When the session s1 starts
    Then the upgrades service notifies the person of `nothing is to be done`
    And the upgrades service notifies the person of the context name c2
    And the upgrades service notifies the person of the context name c3
    And the upgrades service does not notify the person of the context name c4
    And the upgrades service notifies the person of the release of the repository r1
    And the upgrades service notifies the person of the release of this plugin

  @r106
  Scenario: That the person was told of the plugin's release is kept for each context, outside the repository, and no file of the repository is changed
    Given a context folder c1
    And this shop has the context folder c1
    And a repository r1
    And the context folder c1 holds the repository r1
    And the release of the repository r1 is `0.23.1`
    And the release of this plugin is `0.34.1`
    And an upgrade step u1
    And the release of the upgrade step u1 is `0.23.0`
    And a plugin notice p1
    And the plugin notice p1 is for the context folder c1
    And the release of the plugin notice p1 is `0.86.0`
    And a session s1
    When the session s1 starts
    Then the upgrades service keeps the plugin notice p2
    And the plugin notice p2 is for the context folder c1
    And the upgrades service keeps the release of this plugin
    And the upgrades service does not change a file
