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

  @g105 @r105
  Scenario: A product feature declared with an id, a job and a use case name is kept in the product
    Given a product feature p1
    And an id i1
    And a job j1
    And a use case name u1
    When the person declares the product feature p1 with the id i1 and the job j1 and the use case name u1
    Then this product holds the product feature p1
    And the product service keeps the product feature p1
    And the product service completes this request

  @g106 @r106
  Scenario: A product feature declared with an id, a job and a query name is kept in the product
    Given a product feature p1
    And an id i1
    And a job j1
    And a query name q1
    When the person declares the product feature p1 with the id i1 and the job j1 and the query name q1
    Then this product holds the product feature p1
    And the product service keeps the product feature p1
    And the product service completes this request

  @g107 @r107
  Scenario: A product feature declared with neither a use case name nor a query name is refused
    Given a product feature p1
    And the product feature p1 has no use case name
    And the product feature p1 has no query name
    When the person declares the product feature p1
    Then the product service refuses this request
    And the product service names the product feature p1

  @g108 @r108
  Scenario: A product feature is dropped from the product
    Given a product feature p1
    When the person drops the product feature p1
    Then this product does not hold the product feature p1
    And the product service does not keep the product feature p1
    And the product service completes this request

  @g109 @r109
  Scenario: A product feature is shown with the items placed under it, each with its status, and its progress
    Given a product feature p1
    And an item i1
    And the item i1 moves forward the product feature p1
    And an item i2
    And the item i2 moves forward the product feature p1
    And an item i3
    And the item i3 does not move forward the product feature p1
    And an item i4
    And the item i4 moves forward the product feature p1
    And an item i5
    And the item i5 moves forward the product feature p1
    And an item i6
    And the item i6 moves forward the product feature p1
    And an item i7
    And the item i7 moves forward the product feature p1
    And an item i8
    And the item i8 moves forward the product feature p1
    And the status of the item i8 is `delivered`
    And an item i9
    And the item i9 moves forward the product feature p1
    And the status of the item i9 is `delivered`
    When the person shows the product feature p1
    Then the product service returns the product feature p1
    And the product service returns the item i1
    And the product service returns the item i2
    And the product service does not return the item i3
    And the product service returns the status of the item i4
    And the product service returns the status of the item i5
    And the product service returns the number of items that move forward the product feature p1
    And the product service returns the number of items that move forward the product feature p1 whose status is `delivered`

  @g110 @r110
  Scenario: A product feature the product does not hold is refused when shown
    Given a product feature p1
    And this product does not hold the product feature p1
    When the person shows the product feature p1
    Then the product service refuses this request
    And the product service names the product feature p1

  @g111 @r111
  Scenario: A product feature marked for implementation is marked
    Given a product feature p1
    When the person marks the product feature p1
    Then the product service sets the mark of the product feature p1 to `marked`
    And the product service completes this request

  @g112 @r112
  Scenario: A product feature the product does not hold is refused when marked
    Given a product feature p1
    And this product does not hold the product feature p1
    When the person marks the product feature p1
    Then the product service refuses this request
    And the product service names the product feature p1

  @g113 @r113
  Scenario: A marked product feature unmarked is unmarked
    Given a product feature p1
    And the mark of the product feature p1 is `marked`
    When the person unmarks the product feature p1
    Then the product service sets the mark of the product feature p1 to `unmarked`
    And the product service completes this request

  @g114 @r114
  Scenario: A product feature the product does not hold is refused when unmarked
    Given a product feature p1
    And this product does not hold the product feature p1
    When the person unmarks the product feature p1
    Then the product service refuses this request
    And the product service names the product feature p1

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

  @product/dependent/product.drop-job/product-feature-serves
  Scenario: Refused while a product feature serves a job, if the person drops the job
    Given a product feature p1
    And a job j1
    And the product feature p1 serves the job j1
    When the person drops the job j1
    Then the product service refuses this request
    And the product service names the product feature p1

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

  @product/presence/product.drop-context
  Scenario: Refused when the person drops a bounded context that is not in the product
    Given a bounded context b1
    And this product does not hold the bounded context b1
    When the person drops the bounded context b1
    Then the product service refuses this request
    And the product service names the bounded context b1

  @product/cardinality/product.declare-feature/id
  Scenario: Refused when the person declares a product feature without an id
    Given a product feature p1
    When the person declares the product feature p1 without an id
    Then the product service refuses this request

  @product/reference/product.declare-feature/job
  Scenario: Refused when the person declares a product feature with a job that is not in the product
    Given a job j1
    And this product does not hold the job j1
    And a product feature p1
    When the person declares the product feature p1 with the job j1
    Then the product service refuses this request
    And the product service names the job j1

  @product/cardinality/product.declare-feature/job
  Scenario: Refused when the person declares a product feature without a job
    Given a product feature p1
    When the person declares the product feature p1 without a job
    Then the product service refuses this request

  @product/presence/product.drop-feature
  Scenario: Refused when the person drops a product feature that is not in the product
    Given a product feature p1
    And this product does not hold the product feature p1
    When the person drops the product feature p1
    Then the product service refuses this request
    And the product service names the product feature p1
