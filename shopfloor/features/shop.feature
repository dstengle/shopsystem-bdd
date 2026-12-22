# generated from spec/capabilities/shop.md by features generate; do not edit
Feature: Shop
  Narrator: the person

  @r1
  Scenario: A bounded context entrusted to the shop is kept
    Given a bounded context b1
    And an id i1
    When the person entrusts the bounded context b1 with the id i1
    Then this shop holds the bounded context b1
    And the shop service keeps the bounded context b1
    And the shop service completes this request

  @r4
  Scenario: The bounded contexts the shop keeps are listed
    Given a bounded context b1
    And this shop holds the bounded context b1
    And a bounded context b2
    And this shop holds the bounded context b2
    And a bounded context b3
    And this shop does not hold the bounded context b3
    When the person lists this shop
    Then the shop service returns the bounded context b1
    And the shop service returns the bounded context b2
    And the shop service does not return the bounded context b3

  @r5
  Scenario: A shop that keeps no bounded context lists this bounded context
    Given this shop holds no bounded context
    When the person lists this shop
    Then the shop service returns this bounded context

  @r6
  Scenario: The shop's product id is the product's id
    Given a product p1
    And this shop has the product p1
    And an id i1
    And the product p1 has the id i1
    And an id i2
    And the id i1 does not cover the id i2
    And a bounded context b1
    When the person entrusts the bounded context b1 with the id i2
    Then the shop service refuses this request
    And the shop service names the id i2

  @r7
  Scenario: A bounded context with an id out of the context id form is not entrusted to the shop
    Given an id i1
    And the id i1 does not conform to the context id form
    And a bounded context b1
    When the person entrusts the bounded context b1 with the id i1
    Then the shop service refuses this request
    And the shop service names the id i1

  @r8
  Scenario: A kept bounded context whose id is out of the context id form fails the inspection of the shop
    Given an id i1
    And a bounded context b1
    And the bounded context b1 has the id i1
    And the id i1 does not conform to the context id form
    And this shop holds the bounded context b1
    When the person inspects this shop
    Then the shop service fails this check
    And the shop service names the id i1

  @r9
  Scenario: A shop of a repository with no plugin version file fails its inspection
    Given this repository has no plugin version file
    When the person inspects this shop
    Then the shop service fails this check
    And the shop service names this repository

  @r10
  Scenario: A shop of a repository whose plugin version file holds no version fails its inspection
    Given a plugin version file p1
    And this repository has the plugin version file p1
    And the plugin version file p1 holds no version
    When the person inspects this shop
    Then the shop service fails this check
    And the shop service names the plugin version file p1

  @r11
  Scenario: A shop that keeps its configuration passes its inspection
    Given an id i1
    And a bounded context b1
    And the bounded context b1 has the id i1
    And the id i1 conforms to the context id form
    And this shop holds the bounded context b1
    And a version v1
    And a plugin version file p1
    And the plugin version file p1 holds the version v1
    And this repository has the plugin version file p1
    When the person inspects this shop
    Then the shop service completes this request

  @r12
  Scenario: A shop that keeps no bounded context fails its inspection
    Given this shop holds no bounded context
    When the person inspects this shop
    Then the shop service fails this check
    And the shop service names the context configuration

  @r13
  Scenario: A context configuration out of its form fails the inspection of the shop
    Given the context configuration does not conform to the context configuration form
    When the person inspects this shop
    Then the shop service fails this check
    And the shop service names the context configuration

  @r14
  Scenario: A layout file that has a spec folder moves the bounded context's spec
    Given a spec folder s1
    And a layout file l1
    And the layout file l1 has the spec folder s1
    And a context folder c1
    And the context folder c1 holds the layout file l1
    And a spec folder s2
    And the layout file l1 has the spec folder s2
    When the person locates the context folder c1
    Then the shop service returns the spec folder s2

  @r15
  Scenario: A context folder with no layout file keeps the default layout
    Given a context folder c1
    And the context folder c1 holds no layout file
    When the person locates the context folder c1
    Then the shop service returns the default layout

  @r16
  Scenario: A layout file out of its form is not read
    Given a layout file l1
    And the layout file l1 does not conform to the layout file form
    And a context folder c1
    And the context folder c1 holds the layout file l1
    When the person locates the context folder c1
    Then the shop service refuses this request
    And the shop service names the layout file l1

  @r17
  Scenario: A repository with no spec keeps its default layout, not an outer context's
    Given a context folder c1
    And the context folder c1 holds this repository
    And this repository holds no index file
    And this repository holds no layout file
    And a context folder c2
    And this repository has the context folder c2
    When the person locates the context folder c2
    Then the shop service returns the default layout

  @r18
  Scenario: A shop file lists the context folders of its shop
    Given a context folder c1
    And a shop file s2
    And the shop file s2 holds the context folder c1
    And a shop folder s1
    And the shop folder s1 holds the shop file s2
    And a context folder c2
    And the shop file s2 holds the context folder c2
    And a context folder c3
    And the shop file s2 holds the context folder c3
    And a context folder c4
    And the shop file s2 does not hold the context folder c4
    When the person locates the contexts of the shop folder s1
    Then the shop service returns the context folder c2
    And the shop service returns the context folder c3
    And the shop service does not return the context folder c4

  @r19
  Scenario: A shop folder whose shop file lists no context folder is its one context folder
    Given a shop folder s1
    And no shop file in the shop folder s1 holds a context folder
    When the person locates the contexts of the shop folder s1
    Then the shop service returns the shop folder s1

  @r20
  Scenario: A shop folder that lists context folders and holds no bounded context is not located
    Given a context folder c1
    And a shop file s2
    And the shop file s2 holds the context folder c1
    And a shop folder s1
    And the shop folder s1 holds the shop file s2
    And the shop folder s1 holds no index file
    And the shop folder s1 holds no layout file
    When the person locates the shop folder s1
    Then the shop service refuses this request
    And the shop service names the shop file s2

  @r22
  Scenario: Keeping a bounded context refuses a project folder outside the shop folder
    Given a project folder p1
    And no shop folder holds the project folder p1
    And a bounded context b1
    And an id i1
    When the person entrusts the bounded context b1 with the id i1 and the project folder p1
    Then the shop service refuses this request
    And the shop service names the project folder p1

  @r23
  Scenario: A shop whose settings give an agent role an agent model outside the delivery settings form fails its inspection naming the agent role
    Given an agent role a1
    And a settings file s1
    And the settings file s1 holds the agent role a1
    And an agent model a2
    And the agent role a1 has the agent model a2
    And the agent model a2 does not conform to the delivery settings form
    When the person inspects this shop
    Then the shop service fails this check
    And the shop service names the agent role a1

  @r24
  Scenario: A context folder given to the shop program is the one the plugin tool works from
    Given a plugin tool p1
    And a context folder c1
    When the person runs the plugin tool p1 with the context folder c1
    Then the shop service locates the context folder c1
    And the shop service completes this request

  @r25
  Scenario: A shop whose settings give an agent role an agent effort outside the delivery settings form fails its inspection naming the agent role
    Given an agent role a1
    And a settings file s1
    And the settings file s1 holds the agent role a1
    And an agent effort a2
    And the agent role a1 has the agent effort a2
    And the agent effort a2 does not conform to the delivery settings form
    When the person inspects this shop
    Then the shop service fails this check
    And the shop service names the agent role a1

  @r26
  Scenario: A shop whose settings give an agent role a plugin agent outside the delivery settings form fails its inspection naming the agent role
    Given an agent role a1
    And a settings file s1
    And the settings file s1 holds the agent role a1
    And a plugin agent p1
    And the agent role a1 has the plugin agent p1
    And the plugin agent p1 does not conform to the delivery settings form
    When the person inspects this shop
    Then the shop service fails this check
    And the shop service names the agent role a1

  @r27
  Scenario: A shop whose settings hold a node setting outside the delivery settings form fails its inspection naming the node setting
    Given a node setting n1
    And a settings file s1
    And the settings file s1 holds the node setting n1
    And the node setting n1 does not conform to the delivery settings form
    When the person inspects this shop
    Then the shop service fails this check
    And the shop service names the node setting n1

  @r29
  Scenario: A bounded context kept with a project folder is founded there with the context scaffold and listed in the shop file
    Given a bounded context b1
    And an id i1
    And a project folder p1
    When the person entrusts the bounded context b1 with the id i1 and the project folder p1
    Then this shop holds the bounded context b1
    And the shop service keeps the bounded context b1
    And the shop service keeps the shop file s1
    And the shop file s1 holds the project folder p1
    And the shop service keeps the context scaffold c1
    And the project folder p1 holds the context scaffold c1
    And the shop service keeps the layout file l1
    And the project folder p1 holds the layout file l1
    And the shop service keeps the shop directory s2
    And the project folder p1 holds the shop directory s2
    And the shop service keeps the pytest configuration p2
    And the project folder p1 holds the pytest configuration p2
    And the shop service completes this request

  @r30
  Scenario: A bounded context kept with a project folder and a context purpose has the context purpose in its index file
    Given a bounded context b1
    And an id i1
    And a project folder p1
    And a context purpose c1
    When the person entrusts the bounded context b1 with the id i1 and the project folder p1 and the context purpose c1
    Then the shop service keeps the index file i2
    And the project folder p1 holds the index file i2
    And the index file i2 has the context purpose c1
    And the shop service completes this request

  @r31
  Scenario: A bounded context is not kept twice under one id without a project folder
    Given an id i1
    And a bounded context b1
    And the bounded context b1 has the id i1
    And this shop holds the bounded context b1
    And a bounded context b2
    When the person entrusts the bounded context b2 with the id i1 and without a project folder
    Then the shop service refuses this request
    And the shop service names the id i1

  @r32
  Scenario: A bounded context kept again with its project folder completes the context scaffold there
    Given the tracked file `shop.toml` holds:
      """
      [contexts]
      messaging = "messaging"
      """
    And the tracked file `messaging/spec/index.md` holds:
      """
      ---
      id: bounded-context/example.org/acme/messaging
      kind: bounded-context
      language: codified-2
      ---
      # messaging
      """
    And the tracked file `messaging/.shop/contexts.toml` holds:
      """
      contexts = ["bounded-context/example.org/acme/messaging"]
      """
    And an id i1
    And a bounded context b1
    And the bounded context b1 has the id i1
    And this shop holds the bounded context b1
    And a project folder p1
    And a shop file s1
    And the shop file s1 holds the project folder p1
    And a bounded context b2
    When the person entrusts the bounded context b2 with the id i1 and the project folder p1
    Then the shop service keeps the context scaffold c1
    And the project folder p1 holds the context scaffold c1
    And the shop service completes this request

  @r33
  Scenario: The shop program runs one node of a batch's graph and gives a review reply's findings, and a context's paths name its backlog, delivery settings, plugin-version file and scratch folder
    Given a settings file s2
    And a shop directory s1
    And the shop directory s1 holds the settings file s2
    And this repository has the shop directory s1
    And a scratch folder s3
    And the shop directory s1 holds the scratch folder s3
    And a context folder c1
    And this repository has the context folder c1
    And a plugin version file p1
    And this repository has the plugin version file p1
    When the person locates the context folder c1
    Then the shop service returns this backlog
    And the shop service returns the settings file s2
    And the shop service returns the plugin version file p1
    And the shop service returns the scratch folder s3

  @r34
  Scenario: A context folder given after any subcommand of a plugin tool is the one the plugin tool works from
    Given a context folder c1
    And a plugin tool p1
    And the plugin tool p1 has the context folder c1
    When the person runs the plugin tool p1 without a context folder
    Then the shop service locates the context folder c2
    And the plugin tool p1 has the context folder c2
    And the shop service completes this request

  @r35
  Scenario: Two different context folders given before and after the plugin tool's subcommand are refused
    Given a context folder c1
    And a plugin tool p1
    And the plugin tool p1 has the context folder c1
    And a context folder c2
    When the person runs the plugin tool p1 with the context folder c2
    Then the shop service refuses this request
    And the shop service names the context folder c2
    And the shop service names the context folder c3
    And the plugin tool p1 has the context folder c3
