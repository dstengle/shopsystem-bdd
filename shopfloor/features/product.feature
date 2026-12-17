# generated from spec/capabilities/product.md by features generate; do not edit
Feature: Product
  Narrator: the person

  @g1 @r1
  Scenario: The product is declared with its id and purpose
    Given a product p1
    And an id i1
    And a purpose p2
    When the person declares the product p1 with the id i1 and the purpose p2
    Then the product service keeps the product p1
    And the product service completes this request

  @g2 @r2
  Scenario: An actor of the product is declared
    Given a product actor p1
    When the person declares the product actor p1
    Then this product holds the product actor p1
    And the product service keeps the product actor p1
    And the product service completes this request

  @g3 @r3
  Scenario: A job to be done is declared with its actors and statement
    Given a job j1
    And an id i1
    And a product actor p1
    And a job statement j2
    When the person declares the job j1 with the id i1 and the product actor p1 and the job statement j2
    Then this product holds the job j1
    And the product service keeps the job j1
    And the product service completes this request

  @g7 @r7
  Scenario: A job whose needs close a cycle is refused
    Given a need n1
    And a job j1
    And the need n1 depends on the job j1
    When the person declares the job j1 with the need n1
    Then the product service refuses this request
    And the product service names the need n1

  @g8 @r8
  Scenario: A product declared again keeps the product's details
    Given a product detail p1
    And this product holds the product detail p1
    And a product p2
    And an id i1
    And a purpose p3
    When the person declares the product p2 with the id i1 and the purpose p3
    Then the product p2 holds the product detail p1
    And the product service keeps the product detail p1
    And the product service completes this request

  @g9 @r9
  Scenario: A product actor declared keeps the product's details
    Given a product detail p1
    And this product holds the product detail p1
    And a product actor p2
    When the person declares the product actor p2
    Then this product holds the product detail p1
    And the product service keeps the product detail p1
    And the product service completes this request

  @g10 @r10
  Scenario: A job declared keeps the product's details
    Given a product detail p1
    And this product holds the product detail p1
    And a job j1
    And an id i1
    And a product actor p2
    And a job statement j2
    When the person declares the job j1 with the id i1 and the product actor p2 and the job statement j2
    Then this product holds the product detail p1
    And the product service keeps the product detail p1
    And the product service completes this request

  @g11 @r11
  Scenario: A product not of the product form is not declared again
    Given this product does not conform to the product form
    And a product p1
    And an id i1
    And a purpose p2
    When the person declares the product p1 with the id i1 and the purpose p2
    Then the product service refuses this request
    And the product service names this product

  @g12 @r12
  Scenario: No product actor is declared in a product not of the product form
    Given this product does not conform to the product form
    And a product actor p1
    When the person declares the product actor p1
    Then the product service refuses this request
    And the product service names this product

  @g13 @r13
  Scenario: No job is declared in a product not of the product form
    Given this product does not conform to the product form
    And a job j1
    And an id i1
    And a product actor p1
    And a job statement j2
    When the person declares the job j1 with the id i1 and the product actor p1 and the job statement j2
    Then the product service refuses this request
    And the product service names this product

  @g15 @r15
  Scenario: A subdomain is declared with its id, type and jobs
    Given a subdomain s1
    And an id i1
    And a subdomain type s2
    And a job j1
    When the person declares the subdomain s1 with the id i1 and the subdomain type s2 and the job j1
    Then this product holds the subdomain s1
    And the product service keeps the subdomain s1
    And the product service completes this request

  @g19 @r19
  Scenario: A third-party provider is declared as a bounded context no shop keeps
    Given a bounded context b1
    And an id i1
    And a subdomain s1
    When the person declares the bounded context b1 with the id i1 and the subdomain s1 and without a shop
    Then this product holds the bounded context b1
    And the product service keeps the bounded context b1
    And the product service completes this request

  @g22 @r22
  Scenario: A job is assigned to the bounded context that serves it
    Given a job j1
    And a bounded context b1
    When the person assigns the job j1 to the bounded context b1
    Then the bounded context b1 holds the job j1
    And the product service keeps the job j1
    And the product service completes this request

  @g23 @r23
  Scenario: A job assigned to a bounded context is not assigned again
    Given a job j1
    And a bounded context b1
    And the bounded context b1 holds the job j1
    And a bounded context b2
    When the person assigns the job j1 to the bounded context b2
    Then the product service refuses this request
    And the product service names the job j1

  @g24 @r24
  Scenario: A product actor is mapped to the actor a bounded context calls it by
    Given a product actor p1
    And a bounded context b1
    And an actor a1
    When the person maps the product actor p1 with the bounded context b1 and the actor a1
    Then the bounded context b1 holds the product actor p1
    And the product service keeps the product actor p1
    And the product service completes this request

  @g25 @r25
  Scenario: A product actor the product does not hold is not mapped
    Given a product actor p1
    And this product does not hold the product actor p1
    When the person maps the product actor p1
    Then the product service refuses this request
    And the product service names the product actor p1

  @g26 @r26
  Scenario: A job's trace holds the requirements of the groups that serve it
    Given a requirement group r1
    And a job j1
    And the requirement group r1 serves the job j1
    And a requirement r2
    And the requirement group r1 has the requirement r2
    When the person traces the job j1
    Then the product service returns the requirement r2

  @g27 @r27
  Scenario: A job's trace holds the requirements that govern the operations its requirements use
    Given a requirement group r1
    And a job j1
    And the requirement group r1 serves the job j1
    And a requirement r2
    And the requirement group r1 has the requirement r2
    And an operation o1
    And the requirement r2 uses the operation o1
    And a requirement r3
    And the requirement r3 governs the operation o1
    When the person traces the job j1
    Then the product service returns the requirement r3

  @g28 @r28
  Scenario: A job's trace holds the adapter specs that realise the port lines it reaches
    Given a requirement group r1
    And a job j1
    And the requirement group r1 serves the job j1
    And a requirement r2
    And the requirement group r1 has the requirement r2
    And an operation o1
    And the requirement r2 uses the operation o1
    And a port line p1
    And the port line p1 governs the operation o1
    And a requirement id r3
    And the port line p1 has the requirement id r3
    And an adapter spec a1
    And the adapter spec a1 realises the requirement id r3
    When the person traces the job j1
    Then the product service returns the adapter spec a1

  @g29 @r29
  Scenario: A job's trace holds the traces of the jobs it needs
    Given a requirement group r1
    And a need n1
    And the requirement group r1 serves the need n1
    And a requirement r2
    And the requirement group r1 has the requirement r2
    And a job j1
    And the job j1 needs the need n1
    When the person traces the job j1
    Then the product service returns the requirement r2

  @g30 @r30
  Scenario: A job that no requirement group serves is not traced
    Given a job j1
    And no requirement group serves the job j1
    When the person traces the job j1
    Then the product service refuses this request
    And the product service names the job j1

  @g31 @r31
  Scenario: A job whose trace makes a port request no line awaits is coordinated by a port request
    Given a requirement group r1
    And a job j1
    And the requirement group r1 serves the job j1
    And a requirement r2
    And the requirement group r1 has the requirement r2
    And an operation o1
    And the requirement r2 uses the operation o1
    And a port line p1
    And the port line p1 governs the operation o1
    And no property of the operation o1 refers to an operation
    And no requirement handles an operation outcome of the operation o1
    When the person traces the job j1
    Then the coordination of the job j1 is `port request`
    And the product service returns the job j1

  @g32 @r32
  Scenario: A job whose trace awaits a port's reply in a lifecycle is coordinated by a long-running process
    Given a requirement group r1
    And a job j1
    And the requirement group r1 serves the job j1
    And a requirement r2
    And the requirement group r1 has the requirement r2
    And an operation o1
    And the requirement r2 uses the operation o1
    And a port line p1
    And the port line p1 governs the operation o1
    And an operation outcome o2
    And the operation o1 has the operation outcome o2
    And a requirement r3
    And the requirement r3 handles the operation outcome o2
    And an operation o3
    And a transition t1
    And the operation o3 performs the transition t1
    And the requirement r3 uses the operation o3
    When the person traces the job j1
    Then the coordination of the job j1 is `long-running process`
    And the product service returns the job j1

  @g33 @r33
  Scenario: A job whose trace makes compensated requests of two ports is coordinated by a saga
    Given a requirement group r1
    And a job j1
    And the requirement group r1 serves the job j1
    And a requirement r2
    And the requirement group r1 has the requirement r2
    And an operation o1
    And a driven port d1
    And the driven port d1 holds the operation o1
    And a property p1
    And an operation o2
    And the property p1 refers to the operation o2
    And the operation o1 has the property p1
    And the requirement r2 uses the operation o1
    And an operation o3
    And the driven port d1 holds the operation o3
    And the operation o3 has the property p1
    And the requirement r2 uses the operation o3
    When the person traces the job j1
    Then the coordination of the job j1 is `saga`
    And the product service returns the job j1

  @g34 @r34
  Scenario: A bounded context a shop keeps is declared in the product the shop has
    Given a product p1
    And a shop s1
    And the shop s1 has the product p1
    And a bounded context b1
    And an id i1
    And a subdomain s2
    When the person declares the bounded context b1 with the id i1 and the subdomain s2 and the shop s1
    Then the product p1 holds the bounded context b1
    And the product service keeps the bounded context b1
    And the product service completes this request

  @g35 @r35
  Scenario: A trace follows each provider operation an adapter spec uses
    Given a requirement group r1
    And a job j1
    And the requirement group r1 serves the job j1
    And a requirement r2
    And the requirement group r1 has the requirement r2
    And an operation o1
    And the requirement r2 uses the operation o1
    And a port line p1
    And the port line p1 governs the operation o1
    And a requirement id r3
    And the port line p1 has the requirement id r3
    And an adapter spec a1
    And the adapter spec a1 realises the requirement id r3
    And an operation o2
    And the operation o1 uses the operation o2
    And a requirement r4
    And the requirement r4 governs the operation o2
    And a contract c1
    And the contract c1 holds the requirement r4
    And the adapter spec a1 holds the contract c1
    When the person traces the job j1
    Then the product service returns the requirement r4

  @g36 @r36
  Scenario: A trace keeps a provider's requirement whose id is a local requirement's
    Given a requirement group r1
    And a job j1
    And the requirement group r1 serves the job j1
    And a requirement r2
    And the requirement group r1 has the requirement r2
    And an operation o1
    And the requirement r2 uses the operation o1
    And a port line p1
    And the port line p1 governs the operation o1
    And a requirement id r3
    And the port line p1 has the requirement id r3
    And an adapter spec a1
    And the adapter spec a1 realises the requirement id r3
    And an operation o2
    And the operation o1 uses the operation o2
    And a requirement r4
    And the requirement r4 governs the operation o2
    And a contract c1
    And the contract c1 holds the requirement r4
    And the adapter spec a1 holds the contract c1
    And the requirement r4 has the requirement id r3
    When the person traces the job j1
    Then the product service returns the requirement r4

  @g38 @r38
  Scenario: A job is not assigned to a bounded context whose id is out of the context id form
    Given an id i1
    And a bounded context b1
    And the bounded context b1 has the id i1
    And the id i1 does not conform to the context id form
    And a job j1
    When the person assigns the job j1 to the bounded context b1
    Then the product service refuses this request
    And the product service names the id i1

  @g39 @r39
  Scenario: A job assigned to a bounded context the product does not hold is refused
    Given a bounded context b1
    And this product does not hold the bounded context b1
    And a job j1
    When the person assigns the job j1 to the bounded context b1
    Then the product service refuses this request
    And the product service names the bounded context b1

  @g41 @r41
  Scenario: A product actor is not mapped in a bounded context whose id is out of the context id form
    Given an id i1
    And a bounded context b1
    And the bounded context b1 has the id i1
    And the id i1 does not conform to the context id form
    And a product actor p1
    And an actor a1
    When the person maps the product actor p1 with the bounded context b1 and the actor a1
    Then the product service refuses this request
    And the product service names the id i1

  @g42 @r42
  Scenario: A job whose statement mentions an actor the product does not hold is refused
    Given a product actor p1
    And this product does not hold the product actor p1
    And a job statement j2
    And the job statement j2 mentions the product actor p1
    And a job j1
    When the person declares the job j1 with the job statement j2
    Then the product service refuses this request
    And the product service names the product actor p1

  @g44 @r44
  Scenario: A job whose statement's situation is one word is declared
    Given the job statement `j2` holds "When x, the developer wants y, so they can z."
    And a job statement j2
    And the job statement j2 conforms to the job statement form
    And a job j1
    And a product actor p1
    When the person declares the job j1 with the product actor p1 and the job statement j2
    Then this product holds the job j1
    And the product service keeps the job j1
    And the product service completes this request

  @g46 @r46
  Scenario: A subdomain is dropped from the product
    Given a subdomain s1
    When the person drops the subdomain s1
    Then this product does not hold the subdomain s1
    And the product service does not keep the subdomain s1
    And the product service completes this request

  @g48 @r48
  Scenario: A bounded context is dropped from the product
    Given a bounded context b1
    When the person drops the bounded context b1
    Then this product does not hold the bounded context b1
    And the product service does not keep the bounded context b1
    And the product service completes this request

  @g50 @r50
  Scenario: A job is unassigned from a bounded context
    Given a job j1
    And a bounded context b1
    When the person unassigns the job j1 from the bounded context b1
    Then the bounded context b1 does not hold the job j1
    And the product service does not keep the job j1
    And the product service completes this request

  @g51 @r51
  Scenario: A job a bounded context does not hold is not unassigned from it
    Given a job j1
    And a bounded context b1
    And the bounded context b1 does not hold the job j1
    When the person unassigns the job j1 from the bounded context b1
    Then the product service refuses this request
    And the product service names the job j1

  @g52 @r52
  Scenario: A job is dropped from the product
    Given a job j1
    When the person drops the job j1
    Then this product does not hold the job j1
    And the product service does not keep the job j1
    And the product service completes this request

  @g56 @r56
  Scenario: A product actor is dropped from the product
    Given a product actor p1
    When the person drops the product actor p1
    Then this product does not hold the product actor p1
    And the product service does not keep the product actor p1
    And the product service completes this request

  @g58 @r58
  Scenario: A job's trace for an item holds the requirements of the item's groups that serve it
    Given a requirement group r1
    And an item i1
    And the item i1 holds the requirement group r1
    And a job j1
    And the requirement group r1 serves the job j1
    And a requirement r2
    And the requirement group r1 has the requirement r2
    When the person traces the job j1 with the item i1
    Then the product service returns the requirement r2

  @g59 @r59
  Scenario: A job the product does not hold is not assigned
    Given a job j1
    And this product does not hold the job j1
    And a bounded context b1
    When the person assigns the job j1 to the bounded context b1
    Then the product service refuses this request
    And the product service names the job j1

  @g60 @r60
  Scenario: A job whose statement mentions another actor of the product than the job's is refused
    Given a product actor p1
    And this product holds the product actor p1
    And a product actor p2
    And this product holds the product actor p2
    And a job statement j2
    And the job statement j2 mentions the product actor p2
    And a job j1
    When the person declares the job j1 with the product actor p1 and the job statement j2
    Then the product service refuses this request
    And the product service names the job statement j2

  @g61 @r61
  Scenario: A product actor of the product is not mapped to an actor the domain model does not hold
    Given a product actor p1
    And this product holds the product actor p1
    And an actor a1
    And this domain model does not hold the actor a1
    When the person maps the product actor p1 with this bounded context and the actor a1
    Then the product service refuses this request
    And the product service names the actor a1

  @g63 @r63
  Scenario: A bounded context whose id is out of the context id form is not dropped
    Given an id i1
    And a bounded context b1
    And the bounded context b1 has the id i1
    And the id i1 does not conform to the context id form
    When the person drops the bounded context b1
    Then the product service refuses this request
    And the product service names the id i1

  @g68 @r68
  Scenario: A job only an item's groups serve is traced with the item
    Given a requirement group r1
    And a job j1
    And the requirement group r1 serves the job j1
    And an item i1
    And the item i1 holds the requirement group r1
    And no capability has a requirement group that serves the job j1
    When the person traces the job j1 without an item
    Then the product service refuses this request
    And the product service names the item i1

  @g69 @r69
  Scenario: A product actor is not mapped in a bounded context the product does not hold
    Given a product actor p1
    And this product holds the product actor p1
    And a bounded context b1
    And this product does not hold the bounded context b1
    And an actor a1
    When the person maps the product actor p1 with the bounded context b1 and the actor a1
    Then the product service refuses this request
    And the product service names the bounded context b1

  @g70 @r70
  Scenario: A product declared again with another id is refused
    Given an id i1
    And this product has the id i1
    And an id i2
    And this product does not have the id i2
    And a product p1
    When the person declares the product p1 with the id i2
    Then the product service refuses this request
    And the product service names the id i2

  @g71 @r71
  Scenario: A product whose id is out of the product id form is refused
    Given an id i1
    And the id i1 does not conform to the product id form
    And a product p1
    When the person declares the product p1 with the id i1
    Then the product service refuses this request
    And the product service names the id i1

  @g74 @r74
  Scenario: A product actor is not declared before the product has an id
    Given this product has no id
    And a product actor p1
    When the person declares the product actor p1
    Then the product service refuses this request
    And the product service names this product

  @g75 @r75
  Scenario: A subdomain declared keeps a product detail of inf and nan
    Given the product detail `p1` holds "v = [inf, -inf, nan]"
    And a product detail p1
    And this product holds the product detail p1
    And a subdomain s1
    And an id i1
    And a subdomain type s2
    When the person declares the subdomain s1 with the id i1 and the subdomain type s2
    Then this product holds the product detail p1
    And the product service keeps the product detail p1
    And the product service completes this request

  @g76 @r76
  Scenario: A bounded context declared keeps a product detail of a character outside the BMP
    Given the product detail `p1` holds "v = '😀'"
    And a product detail p1
    And this product holds the product detail p1
    And a bounded context b1
    And an id i1
    And a subdomain s1
    When the person declares the bounded context b1 with the id i1 and the subdomain s1
    Then this product holds the product detail p1
    And the product service keeps the product detail p1
    And the product service completes this request

  @g78 @r78
  Scenario: A bounded context whose id lies outside the product is refused naming the id
    Given an id i1
    And this product has the id i1
    And an id i2
    And the id i1 does not cover the id i2
    And a bounded context b1
    When the person declares the bounded context b1 with the id i2
    Then the product service refuses this request
    And the product service names the id i2

  @g79 @r79
  Scenario: A job is not reassigned to the bounded context that holds it
    Given a job j1
    And a bounded context b1
    And the bounded context b1 holds the job j1
    When the person reassigns the job j1 to the bounded context b1
    Then the product service refuses this request
    And the product service names the bounded context b1

  @g80 @r80
  Scenario: A job is not reassigned to a bounded context the product does not hold
    Given a bounded context b1
    And this product does not hold the bounded context b1
    And a job j1
    When the person reassigns the job j1 to the bounded context b1
    Then the product service refuses this request
    And the product service names the bounded context b1

  @g81 @r81
  Scenario: A job is not reassigned to a bounded context whose id is out of the context id form
    Given an id i1
    And a bounded context b1
    And the bounded context b1 has the id i1
    And the id i1 does not conform to the context id form
    And a job j1
    When the person reassigns the job j1 to the bounded context b1
    Then the product service refuses this request
    And the product service names the id i1

  @g82 @r82
  Scenario: A job the product does not hold is not reassigned
    Given a job j1
    And this product does not hold the job j1
    And a bounded context b1
    When the person reassigns the job j1 to the bounded context b1
    Then the product service refuses this request
    And the product service names the job j1

  @g83 @r83
  Scenario: A job is reassigned to another bounded context, which holds it from then on
    Given a job j1
    And a bounded context b1
    And the bounded context b1 holds the job j1
    And a bounded context b2
    When the person reassigns the job j1 to the bounded context b2
    Then the bounded context b2 holds the job j1
    And the product service keeps the job j1
    And the product service completes this request

  @g84 @r84
  Scenario: A job reassigned is no longer held by the bounded context it leaves, an earlier assignment of it
    Given a holder h1
    And a job j1
    And the job j1 has the holder h1
    And a bounded context b1
    And the bounded context b1 does not hold the job j1
    When the person reassigns the job j1 to the bounded context b1
    Then the holder h1 does not hold the job j1
    And the product service does not keep the job j1
    And the product service keeps the earlier assignment e1
    And the job j1 has the earlier assignment e1
    And the earlier assignment e1 holds the holder h1

  @g85 @r85
  Scenario: A job reassigned keeps its earlier assignments
    Given an earlier assignment e1
    And a job j1
    And the job j1 has the earlier assignment e1
    And a bounded context b1
    And the bounded context b1 holds the job j1
    And a bounded context b2
    When the person reassigns the job j1 to the bounded context b2
    Then the product service keeps the earlier assignment e1
    And the product service completes this request

  @g86 @r86
  Scenario: A job that no bounded context holds is not reassigned
    Given a job j1
    And no bounded context holds the job j1
    And a bounded context b1
    When the person reassigns the job j1 to the bounded context b1
    Then the product service refuses this request
    And the product service names the job j1

  @g87 @r87
  Scenario: A bounded context is not declared before the product has an id
    Given this product has no id
    And a bounded context b1
    When the person declares the bounded context b1
    Then the product service refuses this request
    And the product service names this product

  @g88 @r88
  Scenario: A subdomain is not declared before the product has an id
    Given this product has no id
    And a subdomain s1
    When the person declares the subdomain s1
    Then the product service refuses this request
    And the product service names this product

  @g89 @r89
  Scenario: A job whose id is out of the job id form is refused
    Given an id i1
    And the id i1 does not conform to the job id form
    And a job j1
    When the person declares the job j1 with the id i1
    Then the product service refuses this request
    And the product service names the id i1

  @g91 @r91
  Scenario: A job outside the product that no requirement group serves is not traced
    Given a job j1
    And this product does not hold the job j1
    And no requirement group serves the job j1
    When the person traces the job j1
    Then the product service refuses this request
    And the product service names the job j1
    And the product service names `job outside the product`

  @g92 @r92
  Scenario: A job not dropped names everything that refers to it
    Given a job j1
    And a need n1
    And the job j1 needs the need n1
    And a bounded context b1
    And the bounded context b1 holds the need n1
    And a subdomain s1
    And the subdomain s1 serves the need n1
    And a job j2
    And the job j2 needs the need n1
    And a job j3
    And the job j3 needs the need n1
    And a job j4
    And the job j4 does not need the need n1
    And a subdomain s2
    And the subdomain s2 serves the need n1
    And a subdomain s3
    And the subdomain s3 serves the need n1
    And a subdomain s4
    And the subdomain s4 does not serve the need n1
    When the person drops the need n1
    Then the product service refuses this request
    And the product service names the job j2
    And the product service names the job j3
    And the product service does not name the job j4
    And the product service names the bounded context b1
    And the product service names the subdomain s2
    And the product service names the subdomain s3
    And the product service does not name the subdomain s4

  @g93 @r93
  Scenario: A product actor not dropped names everything that refers to it
    Given a product actor p1
    And a job j1
    And the job j1 has the product actor p1
    And a bounded context b1
    And the bounded context b1 holds the product actor p1
    And a job j2
    And the job j2 has the product actor p1
    And a job j3
    And the job j3 has the product actor p1
    And a job j4
    And the job j4 does not have the product actor p1
    And a bounded context b2
    And the bounded context b2 holds the product actor p1
    And a bounded context b3
    And the bounded context b3 holds the product actor p1
    And a bounded context b4
    And the bounded context b4 does not hold the product actor p1
    When the person drops the product actor p1
    Then the product service refuses this request
    And the product service names the job j2
    And the product service names the job j3
    And the product service does not name the job j4
    And the product service names the bounded context b2
    And the product service names the bounded context b3
    And the product service does not name the bounded context b4

  @g94 @r94
  Scenario: A subdomain not dropped names every bounded context that addresses it
    Given a bounded context b1
    And a subdomain s1
    And the bounded context b1 addresses the subdomain s1
    And a bounded context b2
    And the bounded context b2 addresses the subdomain s1
    And a bounded context b3
    And the bounded context b3 addresses the subdomain s1
    And a bounded context b4
    And the bounded context b4 does not address the subdomain s1
    When the person drops the subdomain s1
    Then the product service refuses this request
    And the product service names the bounded context b2
    And the product service names the bounded context b3
    And the product service does not name the bounded context b4

  @g95 @r95
  Scenario: A bounded context not dropped names every job it holds
    Given a job j1
    And a bounded context b1
    And the bounded context b1 holds the job j1
    And a job j2
    And the bounded context b1 holds the job j2
    And a job j3
    And the bounded context b1 holds the job j3
    And a job j4
    And the bounded context b1 does not hold the job j4
    When the person drops the bounded context b1
    Then the product service refuses this request
    And the product service names the job j2
    And the product service names the job j3
    And the product service does not name the job j4

  @g96 @r96
  Scenario: A job of no product that a bounded context holds is unassigned from it
    Given a job j1
    And this product does not hold the job j1
    And a bounded context b1
    And the bounded context b1 holds the job j1
    When the person unassigns the job j1 from the bounded context b1
    Then the bounded context b1 does not hold the job j1
    And the product service does not keep the job j1
    And the product service completes this request

  @g97 @r97
  Scenario: A job outside the product that the bounded context does not hold is not unassigned
    Given a job j1
    And this product does not hold the job j1
    And a bounded context b1
    And the bounded context b1 does not hold the job j1
    When the person unassigns the job j1 from the bounded context b1
    Then the product service refuses this request
    And the product service names the job j1
    And the product service names `job outside the product`

  @g100 @r100
  Scenario: While the product has an id, a bounded context whose id is out of the context id form is not declared
    Given an id i1
    And this product has the id i1
    And an id i2
    And the id i2 does not conform to the context id form
    And a bounded context b1
    When the person declares the bounded context b1 with the id i2
    Then the product service refuses this request
    And the product service names the id i2

  @g102 @r102
  Scenario: While the product has an id, a bounded context that addresses no subdomain is not declared
    Given an id i1
    And this product has the id i1
    And a bounded context b1
    And an id i2
    When the person declares the bounded context b1 with the id i2 and without a subdomain
    Then the product service refuses this request
    And the product service names the bounded context b1

  @g104 @r104
  Scenario: While the product has an id, a subdomain whose id is out of the subdomain id form is refused
    Given an id i1
    And this product has the id i1
    And an id i2
    And the id i2 does not conform to the subdomain id form
    And a subdomain s1
    When the person declares the subdomain s1 with the id i2
    Then the product service refuses this request
    And the product service names the id i2

  @g115 @r115
  Scenario: A product declared from a project folder of a shop is kept in the product file at the shop's top level
    Given a session s1
    And a project folder p1
    And the session s1 works in the project folder p1
    And a shop file s3
    And the shop file s3 holds the project folder p1
    And a shop folder s2
    And the shop folder s2 holds the shop file s3
    And a product p2
    And an id i1
    And a purpose p3
    When the person declares the product p2 with the id i1 and the purpose p3
    Then the shop folder s2 holds the product file p4
    And the product file p4 holds the product p2
    And the product service keeps the product p2
    And the product service completes this request

  @g116 @r116
  Scenario: A job assigned from a project folder of a shop is read from the product file at the shop's top level
    Given a session s1
    And a project folder p1
    And the session s1 works in the project folder p1
    And a shop file s3
    And the shop file s3 holds the project folder p1
    And a shop folder s2
    And the shop folder s2 holds the shop file s3
    And a product p3
    And a product file p2
    And the product file p2 holds the product p3
    And the shop folder s2 holds the product file p2
    And a job j1
    And the product p3 holds the job j1
    And a bounded context b1
    When the person assigns the job j1 to the bounded context b1
    Then the bounded context b1 holds the job j1
    And the product service keeps the job j1
    And the product service completes this request

  @g119 @r119
  Scenario: A slice the product does not hold is refused when marked
    Given a slice s1
    And this product does not hold the slice s1
    When the person marks the slice s1
    Then the product service refuses this request
    And the product service names the slice s1

  @g120 @r120
  Scenario: A marked slice the person unmarks is unmarked
    Given a slice s1
    And the mark of the slice s1 is `marked`
    When the person unmarks the slice s1
    Then the product service sets the mark of the slice s1 to `unmarked`
    And the product service completes this request

  @g121 @r121
  Scenario: A slice the product does not hold is refused when unmarked
    Given a slice s1
    And this product does not hold the slice s1
    When the person unmarks the slice s1
    Then the product service refuses this request
    And the product service names the slice s1

  @g123 @r123
  Scenario: A slice declared under a job the product does not hold is refused
    Given a job j1
    And this product does not hold the job j1
    And a slice s1
    When the person declares the slice s1 with the job j1
    Then the product service refuses this request
    And the product service names the job j1

  @g126 @r126
  Scenario: A transaction opened has its state read
    Given a transaction t1
    And the product service opens the transaction t1
    When the transactions service completes the request to open the transaction t1
    Then the product service reads the state of the transaction t1

  @g127 @r127
  Scenario: An open transaction has its state read again
    Given a transaction t1
    And the status of the transaction t1 is `open`
    And the context service reads the state of the transaction t1
    When the transactions service completes the request to read the state of the transaction t1
    Then the product service reads the state of the transaction t1

  @g128 @r128
  Scenario: An accepted transaction has its state read again
    Given a transaction t1
    And the status of the transaction t1 is `accepted`
    And the context service reads the state of the transaction t1
    When the transactions service completes the request to read the state of the transaction t1
    Then the product service reads the state of the transaction t1

  @g130 @r130
  Scenario: A slice closed ends its run
    Given a slice s1
    And the product service closes the slice s1
    And the product service runs the slice s1
    When the product service completes the request to close the slice s1
    Then the product service completes the request to run the slice s1

  @g131 @r131
  Scenario: A slice closed with a transaction is closed and keeps the transaction's resolution
    Given a slice s1
    And a transaction t1
    When the product service closes the slice s1 with the transaction t1
    Then the product service sets the status of the slice s1 to `closed`
    And the product service keeps the resolution r1
    And the transaction t1 has the resolution r1
    And the product service completes this request

  @g132 @r132
  Scenario: A slice whose transaction is countered ends its run open, named
    Given a transaction t1
    And a slice s1
    And the transaction t1 is for the slice s1
    And the status of the transaction t1 is `countered`
    And the context service reads the state of the transaction t1
    And the product service runs the slice s1
    When the transactions service completes the request to read the state of the transaction t1
    Then the product service refuses the request to run the slice s1
    And the product service names the slice s1
    And the product service names the status of the transaction t1

  @g133 @r133
  Scenario: A slice whose transaction is withdrawn ends its run open, named
    Given a transaction t1
    And a slice s1
    And the transaction t1 is for the slice s1
    And the status of the transaction t1 is `withdrawn`
    And the context service reads the state of the transaction t1
    And the product service runs the slice s1
    When the transactions service completes the request to read the state of the transaction t1
    Then the product service refuses the request to run the slice s1
    And the product service names the slice s1
    And the product service names the status of the transaction t1

  @g134 @r134
  Scenario: A slice is declared under a job with its id, the name of its entry use case and the bounded context that holds it, unmarked and open
    Given a slice s1
    And an id i1
    And a job j1
    And a use case name u1
    And a bounded context b1
    When the person declares the slice s1 with the id i1 and the job j1 and the use case name u1 and the bounded context b1
    Then this product holds the slice s1
    And the product service keeps the slice s1
    And the product service keeps the slice s2
    And the job j1 has the slice s2
    And the product service sets the mark of the slice s2 to `unmarked`
    And the product service sets the status of the slice s2 to `open`
    And the product service completes this request

  @g136 @r136
  Scenario: A slice whose transaction is delivered is checked end to end through its entry use case
    Given a transaction t1
    And a slice s1
    And the transaction t1 is for the slice s1
    And the status of the transaction t1 is `delivered`
    And the context service reads the state of the transaction t1
    When the transactions service completes the request to read the state of the transaction t1
    Then the product service checks the slice s1 with the transaction t1

  @g137 @r137
  Scenario: A slice that passes its check is closed with its transaction
    Given a transaction t1
    And a slice s1
    And the transaction t1 is for the slice s1
    And the status of the transaction t1 is `delivered`
    And the product service checks the slice s1
    When the product service completes the request to check the slice s1
    Then the product service closes the slice s1 with the transaction t1

  @g138 @r138
  Scenario: A slice whose check fails naming an item of its bounded context has a defect reported in the item
    Given a slice s1
    And the product service checks the slice s1
    When the product service refuses the request to check the slice s1 with an item i1
    Then the product service reports the defect d1 in the item i1

  @g139 @r139
  Scenario: An item with a defect reported by a slice's check is remedied by a new item that serves the same transaction
    Given a defect d1
    And an item i1
    And the context service reports the defect d1 in the item i1
    When the measurement service completes the request to report the defect d1 in the item i1
    Then the product service remedies the item i1

  @g140 @r140
  Scenario: A slice whose failed check is remedied ends its run open, naming the slice and the item
    Given an item i1
    And the context service remedies the item i1
    And a transaction t1
    And a slice s1
    And the transaction t1 is for the slice s1
    And the item i1 serves the transaction t1
    And the product service runs the slice s1
    When the shapers service completes the request to remedy the item i1
    Then the product service refuses the request to run the slice s1
    And the product service names the slice s1
    And the product service names the item i1

  @g141 @r141
  Scenario: A slice whose failed check cannot be remedied ends its run open, naming the slice and the item
    Given an item i1
    And the context service remedies the item i1
    And a transaction t1
    And a slice s1
    And the transaction t1 is for the slice s1
    And the item i1 serves the transaction t1
    And the product service runs the slice s1
    When the shapers service fails the request to remedy the item i1
    Then the product service refuses the request to run the slice s1
    And the product service names the slice s1
    And the product service names the item i1

  @g142 @r142
  Scenario: A slice ordered after an earlier slice keeps the earlier slice
    Given a slice s1
    And an earlier slice e1
    When the person orders the slice s1 after the earlier slice e1
    Then the product service keeps the earlier slice e2
    And the earlier slice e1 has the earlier slice e2
    And the product service completes this request

  @g144 @r144
  Scenario: A slice closed in a goal run has each open slice it precedes run once no open earlier slice precedes that slice
    Given an earlier slice e1
    And a later slice l1
    And the later slice l1 has the earlier slice e1
    And the status of the later slice l1 is `open`
    And the later slice l1 waits for no earlier slice
    And the product service runs the earlier slice e1
    When the product service completes the request to run the earlier slice e1
    Then the product service runs the later slice l1

  @g145 @r145
  Scenario: A goal run ends once every slice of its job is closed
    Given a job j1
    And no slice of the job j1 whose status is `open` exists
    And a slice s1
    And the product service runs the slice s1
    And the job j1 has the slice s1
    And the person pursues the job j1
    When the product service completes the request to run the slice s1
    Then the product service completes the request to pursue the job j1

  @g146 @r146
  Scenario: A goal run whose slice run ends open ends open, naming the slice
    Given a slice s1
    And the product service runs the slice s1
    And a job j1
    And the job j1 has the slice s1
    And the person pursues the job j1
    When the product service refuses the request to run the slice s1
    Then the product service refuses the request to pursue the job j1
    And the product service names the slice s1

  @g147 @r147
  Scenario: A goal run of a job with no open slice ends at once
    Given a job j1
    And no slice of the job j1 whose status is `open` exists
    When the person pursues the job j1
    Then the product service completes this request

  @g148 @r148
  Scenario: A design-decision superseded has each requirement, item, use case and design-decision that cites it named
    Given a design-decision d1
    And a design-decision d2
    And a requirement r1
    And the requirement r1 cites the design-decision d2
    And a requirement r2
    And the requirement r2 cites the design-decision d2
    And a requirement r3
    And the requirement r3 does not cite the design-decision d2
    And an item i1
    And the item i1 cites the design-decision d2
    And an item i2
    And the item i2 cites the design-decision d2
    And an item i3
    And the item i3 does not cite the design-decision d2
    And a use case u1
    And the use case u1 cites the design-decision d2
    And a use case u2
    And the use case u2 cites the design-decision d2
    And a use case u3
    And the use case u3 does not cite the design-decision d2
    And a design-decision d3
    And the design-decision d3 cites the design-decision d2
    And a design-decision d4
    And the design-decision d4 cites the design-decision d2
    And a design-decision d5
    And the design-decision d5 does not cite the design-decision d2
    When the person enters the design-decision d1 over the design-decision d2
    Then the product service names the requirement r1
    And the product service names the requirement r2
    And the product service does not name the requirement r3
    And the product service names the item i1
    And the product service names the item i2
    And the product service does not name the item i3
    And the product service names the use case u1
    And the product service names the use case u2
    And the product service does not name the use case u3
    And the product service names the design-decision d3
    And the product service names the design-decision d4
    And the product service does not name the design-decision d5

  @g149 @r149
  Scenario: A use case that cites a superseded design-decision has a rework slice declared under each job it serves, unmarked and open
    Given a use case u1
    And a job j1
    And the use case u1 serves the job j1
    And a design-decision d2
    And the use case u1 cites the design-decision d2
    And a design-decision d1
    When the person enters the design-decision d1 over the design-decision d2
    Then the use case u1 has the use case name u2
    And the bounded context b1 holds the use case u1
    And the product service sets the mark of the slice s1 to `unmarked`
    And the slice s1 reworks the design-decision d2
    And the slice s1 has the bounded context b1
    And the product service declares the slice s1 with the job j1 and the use case name u2 and the bounded context b1
    And the product service sets the status of the slice s1 to `open`

  @g150 @r150
  Scenario: A superseded design-decision that no use case cites has no slice declared, named
    Given a design-decision d2
    And no use case cites the design-decision d2
    And a design-decision d1
    When the person enters the design-decision d1 over the design-decision d2
    Then the product service does not keep a slice
    And the product service names the design-decision d2

  @g152 @r152
  Scenario: A slice the person marks involved is marked, involved and run
    Given a slice s1
    When the person marks the slice s1 with the mode `involved`
    Then the product service sets the mark of the slice s1 to `marked`
    And the product service sets the mode of the slice s1 to `involved`
    And the product service runs the slice s1
    And the product service completes this request

  @g154 @r154
  Scenario: A goal run chosen involved runs involved, every open slice of its job with no open earlier slice run at once
    Given a job j1
    And a slice s1
    And the job j1 has the slice s1
    And the status of the slice s1 is `open`
    And a slice s2
    And the job j1 has the slice s2
    And the status of the slice s2 is `open`
    And a slice s3
    And the job j1 has the slice s3
    And the status of the slice s3 is `closed`
    And a slice s4
    And the job j1 has the slice s4
    And the status of the slice s4 is `open`
    And the slice s4 waits for no earlier slice
    And a slice s5
    And the job j1 has the slice s5
    And the status of the slice s5 is `open`
    And the slice s5 waits for no earlier slice
    And a slice s6
    And the job j1 has the slice s6
    And the slice s6 waits for no earlier slice
    And the status of the slice s6 is `closed`
    When the person pursues the job j1 with the mode `involved`
    Then the product service sets the mode of the job j1 to `involved`
    And the product service sets the mode of the slice s1 to `involved`
    And the product service sets the mode of the slice s2 to `involved`
    And the product service does not set the mode of the slice s3 to `involved`
    And the product service runs the slice s4
    And the product service runs the slice s5
    And the product service does not run the slice s6

  @g155 @r155
  Scenario: A goal run changed to involved has its job and every open slice of it involved
    Given a job j1
    And a slice s1
    And the job j1 has the slice s1
    And the status of the slice s1 is `open`
    And a slice s2
    And the job j1 has the slice s2
    And the status of the slice s2 is `open`
    And a slice s3
    And the job j1 has the slice s3
    And the status of the slice s3 is `closed`
    When the person changes the mode of the job j1 with the mode `involved`
    Then the product service sets the mode of the job j1 to `involved`
    And the product service sets the mode of the slice s1 to `involved`
    And the product service sets the mode of the slice s2 to `involved`
    And the product service does not set the mode of the slice s3 to `involved`
    And the product service completes this request

  @g156 @r156
  Scenario: A goal run changed to delegated has its job and every open slice of it delegated
    Given a job j1
    And a slice s1
    And the job j1 has the slice s1
    And the status of the slice s1 is `open`
    And a slice s2
    And the job j1 has the slice s2
    And the status of the slice s2 is `open`
    And a slice s3
    And the job j1 has the slice s3
    And the status of the slice s3 is `closed`
    When the person changes the mode of the job j1 with the mode `delegated`
    Then the product service sets the mode of the job j1 to `delegated`
    And the product service sets the mode of the slice s1 to `delegated`
    And the product service sets the mode of the slice s2 to `delegated`
    And the product service does not set the mode of the slice s3 to `delegated`
    And the product service completes this request

  @g157 @r157
  Scenario: A slice run changed to involved has its slice involved
    Given a slice s1
    When the person changes the mode of the slice s1 with the mode `involved`
    Then the product service sets the mode of the slice s1 to `involved`
    And the product service completes this request

  @g158 @r158
  Scenario: A slice run changed to delegated has its slice delegated
    Given a slice s1
    When the person changes the mode of the slice s1 with the mode `delegated`
    Then the product service sets the mode of the slice s1 to `delegated`
    And the product service completes this request

  @g159 @r159
  Scenario: A delegated slice run has the behaviour of its entry use case designed and kept as a design-decision
    Given a slice s1
    And the mode of the slice s1 is `delegated`
    When the product service runs the slice s1
    Then the product service designs the slice s1

  @g160 @r160
  Scenario: A slice whose entry use case is designed opens a transaction for its use case name to the bounded context that holds it
    Given a slice s1
    And the product service designs the slice s1
    When the designers service completes the request to design the slice s1
    Then the transaction t1 is for the slice s1
    And the slice s1 has the use case name u1
    And the slice s1 has the bounded context b1
    And the product service opens the transaction t1 with the use case name u1 and the bounded context b1

  @g161 @r161
  Scenario: A slice whose entry use case's design fails ends its run open, named
    Given a slice s1
    And the product service designs the slice s1
    And the product service runs the slice s1
    When the designers service fails the request to design the slice s1
    Then the product service refuses the request to run the slice s1
    And the product service names the slice s1

  @g162 @r162
  Scenario: An involved slice run puts the behaviour of its entry use case to the person in a conversation
    Given a slice s1
    And the mode of the slice s1 is `involved`
    When the product service runs the slice s1
    Then the product service asks the person about the slice s1

  @g163 @r163
  Scenario: A slice whose entry use case the person has answered opens a transaction for its use case name to the bounded context that holds it
    Given a slice s1
    And the product service asks the person about the slice s1
    When the questions service completes the request to ask the person about the slice s1
    Then the transaction t1 is for the slice s1
    And the slice s1 has the use case name u1
    And the slice s1 has the bounded context b1
    And the product service opens the transaction t1 with the use case name u1 and the bounded context b1

  @g164 @r164
  Scenario: A goal run with no mode runs involved, every open slice of its job with no open earlier slice run at once
    Given a job j1
    And a slice s1
    And the job j1 has the slice s1
    And the status of the slice s1 is `open`
    And a slice s2
    And the job j1 has the slice s2
    And the status of the slice s2 is `open`
    And a slice s3
    And the job j1 has the slice s3
    And the status of the slice s3 is `closed`
    And a slice s4
    And the job j1 has the slice s4
    And the status of the slice s4 is `open`
    And the slice s4 waits for no earlier slice
    And a slice s5
    And the job j1 has the slice s5
    And the status of the slice s5 is `open`
    And the slice s5 waits for no earlier slice
    And a slice s6
    And the job j1 has the slice s6
    And the slice s6 waits for no earlier slice
    And the status of the slice s6 is `closed`
    When the person pursues the job j1 without a mode
    Then the product service sets the mode of the job j1 to `involved`
    And the product service sets the mode of the slice s1 to `involved`
    And the product service sets the mode of the slice s2 to `involved`
    And the product service does not set the mode of the slice s3 to `involved`
    And the product service runs the slice s4
    And the product service runs the slice s5
    And the product service does not run the slice s6

  @g165 @r165
  Scenario: A goal run chosen delegated runs delegated, every open slice of its job with no open earlier slice run at once
    Given a job j1
    And a slice s1
    And the job j1 has the slice s1
    And the status of the slice s1 is `open`
    And a slice s2
    And the job j1 has the slice s2
    And the status of the slice s2 is `open`
    And a slice s3
    And the job j1 has the slice s3
    And the status of the slice s3 is `closed`
    And a slice s4
    And the job j1 has the slice s4
    And the status of the slice s4 is `open`
    And the slice s4 waits for no earlier slice
    And a slice s5
    And the job j1 has the slice s5
    And the status of the slice s5 is `open`
    And the slice s5 waits for no earlier slice
    And a slice s6
    And the job j1 has the slice s6
    And the slice s6 waits for no earlier slice
    And the status of the slice s6 is `closed`
    When the person pursues the job j1 with the mode `delegated`
    Then the product service sets the mode of the job j1 to `delegated`
    And the product service sets the mode of the slice s1 to `delegated`
    And the product service sets the mode of the slice s2 to `delegated`
    And the product service does not set the mode of the slice s3 to `delegated`
    And the product service runs the slice s4
    And the product service runs the slice s5
    And the product service does not run the slice s6

  @g166 @r166
  Scenario: A slice the person marks with no mode is marked, involved and run
    Given a slice s1
    When the person marks the slice s1 without a mode
    Then the product service sets the mark of the slice s1 to `marked`
    And the product service sets the mode of the slice s1 to `involved`
    And the product service runs the slice s1
    And the product service completes this request

  @product/form/product.declare-actor/product-actor
  Scenario: Refused when the person declares a product actor that does not conform to the product actor form
    Given a product actor p1
    And the product actor p1 does not conform to the product actor form
    When the person declares the product actor p1
    Then the product service refuses this request
    And the product service names the product actor p1

  @product/cardinality/product.declare-job/id
  Scenario: Refused when the person declares a job without an id
    Given a job j1
    When the person declares the job j1 without an id
    Then the product service refuses this request

  @product/cardinality/product.declare-job/job-statement
  Scenario: Refused when the person declares a job without a job statement
    Given a job j1
    When the person declares the job j1 without a job statement
    Then the product service refuses this request

  @product/form/product.declare-job/job-statement
  Scenario: Refused when the person declares a job with a job statement that does not conform to the job statement form
    Given a job statement j2
    And the job statement j2 does not conform to the job statement form
    And a job j1
    When the person declares the job j1 with the job statement j2
    Then the product service refuses this request
    And the product service names the job statement j2

  @product/reference/product.declare-job/product-actor
  Scenario: Refused when the person declares a job with a product actor that is not in the product
    Given a product actor p1
    And this product does not hold the product actor p1
    And a job j1
    When the person declares the job j1 with the product actor p1
    Then the product service refuses this request
    And the product service names the product actor p1

  @product/cardinality/product.declare-job/product-actor
  Scenario: Refused when the person declares a job without a product actor
    Given a job j1
    When the person declares the job j1 without a product actor
    Then the product service refuses this request

  @product/reference/product.declare-job/job
  Scenario: Refused when the person declares a job with a need that is not in the product
    Given a need n1
    And this product does not hold the need n1
    And a job j1
    When the person declares the job j1 with the need n1
    Then the product service refuses this request
    And the product service names the need n1

  @product/dependent/product.drop-actor/job-has
  Scenario: Refused while a job has a product actor, if the person drops the product actor
    Given a product actor p1
    And a job j1
    And the job j1 has the product actor p1
    When the person drops the product actor p1
    Then the product service refuses this request
    And the product service names the job j1

  @product/dependent/product.drop-actor/bounded-context-holds
  Scenario: Refused while a bounded context holds a product actor, if the person drops the product actor
    Given a product actor p1
    And a bounded context b1
    And the bounded context b1 holds the product actor p1
    When the person drops the product actor p1
    Then the product service refuses this request
    And the product service names the bounded context b1

  @product/presence/product.drop-actor
  Scenario: Refused when the person drops a product actor that is not in the product
    Given a product actor p1
    And this product does not hold the product actor p1
    When the person drops the product actor p1
    Then the product service refuses this request
    And the product service names the product actor p1

  @product/dependent/product.drop-job/job-needs
  Scenario: Refused when the person drops a need that a job needs
    Given a job j1
    And a need n1
    And the job j1 needs the need n1
    When the person drops the need n1
    Then the product service refuses this request
    And the product service names the job j1

  @product/dependent/product.drop-job/subdomain-serves
  Scenario: Refused while a subdomain serves a job, if the person drops the job
    Given a subdomain s1
    And a job j1
    And the subdomain s1 serves the job j1
    When the person drops the job j1
    Then the product service refuses this request
    And the product service names the subdomain s1

  @product/dependent/product.drop-job/bounded-context-holds
  Scenario: Refused while a bounded context holds a job, if the person drops the job
    Given a job j1
    And a bounded context b1
    And the bounded context b1 holds the job j1
    When the person drops the job j1
    Then the product service refuses this request
    And the product service names the bounded context b1

  @product/presence/product.drop-job
  Scenario: Refused when the person drops a job that is not in the product
    Given a job j1
    And this product does not hold the job j1
    When the person drops the job j1
    Then the product service refuses this request
    And the product service names the job j1

  @product/cardinality/product.declare-subdomain/id
  Scenario: Refused when the person declares a subdomain without an id
    Given a subdomain s1
    When the person declares the subdomain s1 without an id
    Then the product service refuses this request

  @product/cardinality/product.declare-subdomain/subdomain-type
  Scenario: Refused when the person declares a subdomain without a subdomain type
    Given a subdomain s1
    When the person declares the subdomain s1 without a subdomain type
    Then the product service refuses this request

  @product/form/product.declare-subdomain/subdomain-type
  Scenario: Refused when the person declares a subdomain with a subdomain type that does not conform to the subdomain type form
    Given a subdomain type s2
    And the subdomain type s2 does not conform to the subdomain type form
    And a subdomain s1
    When the person declares the subdomain s1 with the subdomain type s2
    Then the product service refuses this request
    And the product service names the subdomain type s2

  @product/reference/product.declare-subdomain/job
  Scenario: Refused when the person declares a subdomain with a job that is not in the product
    Given a job j1
    And this product does not hold the job j1
    And a subdomain s1
    When the person declares the subdomain s1 with the job j1
    Then the product service refuses this request
    And the product service names the job j1

  @product/cardinality/product.declare-context/id
  Scenario: Refused when the person declares a bounded context without an id
    Given a bounded context b1
    When the person declares the bounded context b1 without an id
    Then the product service refuses this request

  @product/reference/product.declare-context/subdomain
  Scenario: Refused when the person declares a bounded context with a subdomain that is not in the product
    Given a subdomain s1
    And this product does not hold the subdomain s1
    And a bounded context b1
    When the person declares the bounded context b1 with the subdomain s1
    Then the product service refuses this request
    And the product service names the subdomain s1

  @product/cardinality/product.declare-context/subdomain
  Scenario: Refused when the person declares a bounded context without a subdomain
    Given a bounded context b1
    When the person declares the bounded context b1 without a subdomain
    Then the product service refuses this request

  @product/dependent/product.drop-subdomain/bounded-context-addresses
  Scenario: Refused while a bounded context addresses a subdomain, if the person drops the subdomain
    Given a bounded context b1
    And a subdomain s1
    And the bounded context b1 addresses the subdomain s1
    When the person drops the subdomain s1
    Then the product service refuses this request
    And the product service names the bounded context b1

  @product/presence/product.drop-subdomain
  Scenario: Refused when the person drops a subdomain that is not in the product
    Given a subdomain s1
    And this product does not hold the subdomain s1
    When the person drops the subdomain s1
    Then the product service refuses this request
    And the product service names the subdomain s1

  @product/dependent/product.drop-context/slice-has
  Scenario: Refused while a slice has a bounded context, if the person drops the bounded context
    Given a bounded context b1
    And a slice s1
    And the slice s1 has the bounded context b1
    When the person drops the bounded context b1
    Then the product service refuses this request
    And the product service names the slice s1

  @product/presence/product.drop-context
  Scenario: Refused when the person drops a bounded context that is not in the product
    Given a bounded context b1
    And this product does not hold the bounded context b1
    When the person drops the bounded context b1
    Then the product service refuses this request
    And the product service names the bounded context b1

  @product/cardinality/product.declare-slice/id
  Scenario: Refused when the person declares a slice without an id
    Given a slice s1
    When the person declares the slice s1 without an id
    Then the product service refuses this request

  @product/cardinality/product.declare-slice/use-case-name
  Scenario: Refused when the person declares a slice without a use case name
    Given a slice s1
    When the person declares the slice s1 without a use case name
    Then the product service refuses this request

  @product/reference/product.declare-slice/bounded-context
  Scenario: Refused when the person declares a slice with a bounded context that is not in the product
    Given a bounded context b1
    And this product does not hold the bounded context b1
    And a slice s1
    When the person declares the slice s1 with the bounded context b1
    Then the product service refuses this request
    And the product service names the bounded context b1

  @product/cardinality/product.declare-slice/bounded-context
  Scenario: Refused when the person declares a slice without a bounded context
    Given a slice s1
    When the person declares the slice s1 without a bounded context
    Then the product service refuses this request
