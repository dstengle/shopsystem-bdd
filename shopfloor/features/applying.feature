# generated from spec/capabilities/applying.md by features generate; do not edit
Feature: Applying
  Narrator: the batches service

  @g2 @r2
  Scenario: An item applied that holds a universal condition where none exists keeps universal in the new language
    Given `universal` does not exist
    And a universal condition u1
    And an item i1
    And the item i1 holds the universal condition u1
    And a specification s1
    When the batches service applies the item i1 to the specification s1
    Then the specification service keeps `universal`
    And the specification service sets the language of `universal` to `codified-2`

  @g3 @r3
  Scenario: An item applied that holds a capability keeps the capability of the capability form
    Given a capability c1
    And an item i1
    And the item i1 holds the capability c1
    And a specification s1
    When the batches service applies the item i1 to the specification s1
    Then the capability c1 conforms to the capability form
    And the specification service keeps the capability c1

  @g4 @r4
  Scenario: An item applied that holds a requirement group serving a job keeps the group serving the job
    Given a requirement group r1
    And a job j1
    And the requirement group r1 serves the job j1
    And an item i1
    And the item i1 holds the requirement group r1
    And a specification s1
    When the batches service applies the item i1 to the specification s1
    Then the requirement group r2 serves the job j1
    And the specification service keeps the capability c1
    And the capability c1 has the requirement group r2

  @g6 @r6
  Scenario: An item applied that holds a capability in a driven port keeps the capability in the driven port
    Given a capability c1
    And an item i1
    And the item i1 holds the capability c1
    And a driven port d1
    And the driven port d1 holds the capability c1
    And the item i1 holds the driven port d1
    And a specification s1
    When the batches service applies the item i1 to the specification s1
    Then the driven port d1 holds the capability c1
    And the specification service keeps the driven port d1

  @g7 @r7
  Scenario: An item applied that holds a term of a pack keeps the pack with the term and imports it
    Given a term t1
    And a pack p1
    And the pack p1 has the term t1
    And an item i1
    And the item i1 holds the term t1
    And a specification s1
    When the batches service applies the item i1 to the specification s1
    Then the pack p1 has the term t1
    And the specification service keeps the pack p1
    And this bounded context imports the pack p1

  @g8 @r8
  Scenario: An item applied that holds a term of a pack beside its requirements keeps the pack with the term
    Given a term t1
    And a pack p1
    And the pack p1 has the term t1
    And an item i1
    And the item i1 holds the term t1
    And a requirement id r1
    And the item i1 holds the requirement id r1
    And a capability c1
    And the capability c1 holds the requirement id r1
    And a specification s1
    When the batches service applies the item i1 to the specification s1
    Then the pack p1 has the term t1
    And the specification service keeps the pack p1

  @g9 @r9
  Scenario: An item applied that imports a pack keeps the pack imported
    Given an item i1
    And a pack p1
    And the item i1 imports the pack p1
    And a specification s1
    When the batches service applies the item i1 to the specification s1
    Then this bounded context imports the pack p1
    And the specification service keeps the pack p1

  @g10 @r10
  Scenario: An item applied that holds an operation table keeps it in the adapter contract
    Given an operation table o1
    And an item i1
    And the item i1 holds the operation table o1
    And a specification s1
    When the batches service applies the item i1 to the specification s1
    Then the specification service keeps the adapter contract a1
    And the adapter contract a1 holds the operation table o1

  @g11 @r11
  Scenario: An item applied that holds an operation keeps no operation table of it
    Given an operation o1
    And an item i1
    And the item i1 holds the operation o1
    And a specification s1
    And an operation table o2
    And the operation o1 has the operation table o2
    When the batches service applies the item i1 to the specification s1
    Then the specification service keeps the adapter contract a1
    And the specification service does not keep the operation table o2

  @g13 @r13
  Scenario: An item applied that holds an operation table beside its requirements keeps it in the adapter contract
    Given an operation table o1
    And an item i1
    And the item i1 holds the operation table o1
    And a requirement id r1
    And the item i1 holds the requirement id r1
    And a capability c1
    And the capability c1 holds the requirement id r1
    And a specification s1
    When the batches service applies the item i1 to the specification s1
    Then the specification service keeps the adapter contract a1
    And the adapter contract a1 holds the operation table o1

  @g14 @r14
  Scenario: An item applied whose model line restates an operation keeps the model line in place of the operation
    Given a model line m1
    And an operation o1
    And the model line m1 restates the operation o1
    And an item i1
    And the item i1 holds the model line m1
    And a specification s1
    When the batches service applies the item i1 to the specification s1
    Then this domain model holds the model line m1
    And the specification service keeps the model line m1
    And the specification service keeps the domain model d1
    And the domain model d1 does not hold the operation o1

  @g15 @r15
  Scenario: An item applied whose model line restates an element keeps the model line in place of the element
    Given a model line m1
    And an element e1
    And the model line m1 restates the element e1
    And an item i1
    And the item i1 holds the model line m1
    And a specification s1
    When the batches service applies the item i1 to the specification s1
    Then this domain model holds the model line m1
    And the specification service keeps the model line m1
    And the specification service keeps the domain model d1
    And the domain model d1 does not hold the element e1

  @g16 @r16
  Scenario: An item applied whose model line restates an event keeps the model line in place of the event
    Given a model line m1
    And an event e1
    And the model line m1 restates the event e1
    And an item i1
    And the item i1 holds the model line m1
    And a specification s1
    When the batches service applies the item i1 to the specification s1
    Then this domain model holds the model line m1
    And the specification service keeps the model line m1
    And the specification service keeps the domain model d1
    And the domain model d1 does not hold the event e1

  @g17 @r17
  Scenario: An item applied whose model line restates an actor keeps the model line in place of the actor
    Given a model line m1
    And an actor a1
    And the model line m1 restates the actor a1
    And an item i1
    And the item i1 holds the model line m1
    And a specification s1
    When the batches service applies the item i1 to the specification s1
    Then this domain model holds the model line m1
    And the specification service keeps the model line m1
    And the specification service keeps the domain model d1
    And the domain model d1 does not hold the actor a1

  @g37 @r37
  Scenario: Applying an item prepares the specification: scenarios, corpus, catalogues and index
    Given a requirement r1
    And an item i1
    And the item i1 holds the requirement r1
    And a specification s1
    When the batches service applies the item i1 to the specification s1
    Then the specification s1 holds the requirement r1
    And the specification service keeps the specification s1
    And the requirement r1 has the requirement id r2
    And the specification service keeps the scenario s2
    And the scenario s2 refers to the requirement id r2

  @g38 @r38
  Scenario: An item applied keeps the logical form of each of its requirements in the corpus
    Given a requirement r1
    And an item i1
    And the item i1 has the requirement r1
    And a logical form l1
    And the requirement r1 has the logical form l1
    And a specification s1
    When the batches service applies the item i1 to the specification s1
    Then this corpus holds the logical form l1
    And the specification service keeps the logical form l1

  @g39 @r39
  Scenario: An item applied keeps no corpus block of a requirement id it retires
    Given a requirement id r1
    And an item i1
    And the item i1 holds the requirement id r1
    And a requirement r2
    And this corpus holds the requirement r2
    And the requirement r2 has the requirement id r1
    And a specification s1
    When the batches service applies the item i1 to the specification s1
    Then the specification service keeps the corpus c1
    And the corpus c1 does not hold the requirement r2

  @g40 @r40
  Scenario: An item applied keeps the catalogue entry of a rule its requirements use
    Given a requirement r1
    And an item i1
    And the item i1 has the requirement r1
    And a rule r2
    And the requirement r1 uses the rule r2
    And a specification s1
    When the batches service applies the item i1 to the specification s1
    Then the specification service keeps the catalogue entry c1
    And the rule r2 has the catalogue entry c1

  @g41 @r41
  Scenario: An item applied keeps the construct catalogue when its requirements use a construct
    Given a requirement r1
    And a construct c1
    And the requirement r1 uses the construct c1
    And an item i1
    And the item i1 holds the requirement r1
    And a specification s1
    When the batches service applies the item i1 to the specification s1
    Then the specification service keeps this construct catalogue

  @g42 @r42
  Scenario: An item applied whose requirements use no construct keeps no construct catalogue
    Given an item i1
    And no requirement in the item i1 uses a construct
    And no construct catalogue exists
    And a specification s1
    When the batches service applies the item i1 to the specification s1
    Then the specification service does not keep a construct catalogue

  @g43 @r43
  Scenario: An item applied keeps an index file of the index form
    Given an item i1
    And a specification s1
    When the batches service applies the item i1 to the specification s1
    Then the specification service keeps the index file i2
    And the index file i2 conforms to the index form

  @g44 @r44
  Scenario: An item applied keeps a capability with no requirement out of the index file
    Given a capability c1
    And the capability c1 has no requirement
    And an item i1
    And a specification s1
    When the batches service applies the item i1 to the specification s1
    Then the specification service keeps the index file i2
    And the index file i2 does not hold the capability c1

  @g45 @r45
  Scenario: An item applied keeps a capability with a requirement in the index file
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And an item i1
    And a specification s1
    When the batches service applies the item i1 to the specification s1
    Then the specification service keeps the index file i2
    And the index file i2 holds the capability c1

  @g46 @r46
  Scenario: An item applied generates the feature of a capability whose operation its model lines specify
    Given a model line m1
    And an operation o1
    And the model line m1 specifies the operation o1
    And an item i1
    And the item i1 holds the model line m1
    And a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And the requirement r1 governs the operation o1
    And the item i1 holds no requirement id in the capability c1
    And a specification s1
    When the batches service applies the item i1 to the specification s1
    Then the specification service generates the feature f1
    And the capability c1 has the feature f1
    And this corpus holds the requirement r1
    And the specification service keeps the logical form l1
    And the requirement r1 has the logical form l1

  @g47 @r47
  Scenario: An item applied keeps in the corpus the logical form of a requirement that uses a verb it gives a sense
    Given a sense s1
    And a verb v1
    And the verb v1 has the sense s1
    And an item i1
    And the item i1 holds the verb v1
    And a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And the requirement r1 uses the verb v1
    And the item i1 holds no requirement id in the capability c1
    And a specification s2
    When the batches service applies the item i1 to the specification s2
    Then this corpus holds the requirement r1
    And the specification service keeps the logical form l1
    And the requirement r1 has the logical form l1

  @g52 @r52
  Scenario: An item applied that holds a capability in a module keeps the capability in the module
    Given a capability c1
    And an item i1
    And the item i1 holds the capability c1
    And a module m1
    And the module m1 holds the capability c1
    And the item i1 holds the module m1
    And a specification s1
    When the batches service applies the item i1 to the specification s1
    Then the module m1 holds the capability c1
    And the specification service keeps the capability c1

  @g53 @r53
  Scenario: An item applied whose model line moves to a module keeps the module holding the model line
    Given a model line m1
    And a module m2
    And the model line m1 moves to the module m2
    And an item i1
    And the item i1 holds the model line m1
    And a specification s1
    When the batches service applies the item i1 to the specification s1
    Then the module m2 holds the model line m1
    And the specification service keeps the module m2

  @g54 @r54
  Scenario: An item applied that moves a term keeps the term in the module of its element
    Given a term t1
    And an element e1
    And the term t1 means the element e1
    And an item i1
    And the item i1 moves the term t1
    And a module m1
    And the module m1 holds the element e1
    And a specification s1
    When the batches service applies the item i1 to the specification s1
    Then the module m1 holds the term t1
    And the specification service keeps the module m1

  @g55 @r55
  Scenario: An item applied that moves a term beside its requirements keeps the term in the module of its element
    Given a term t1
    And an element e1
    And the term t1 means the element e1
    And an item i1
    And the item i1 moves the term t1
    And a module m1
    And the module m1 holds the element e1
    And a requirement id r1
    And the item i1 holds the requirement id r1
    And a capability c1
    And the capability c1 holds the requirement id r1
    And a specification s1
    When the batches service applies the item i1 to the specification s1
    Then the module m1 holds the term t1
    And the specification service keeps the module m1

  @g56 @r56
  Scenario: An item applied that retires a model line keeps a module without it
    Given an item i1
    And a model line m1
    And the item i1 retires the model line m1
    And a specification s1
    When the batches service applies the item i1 to the specification s1
    Then the specification service keeps the module m2
    And the module m2 does not hold the model line m1

  @g57 @r57
  Scenario: An item applied that retires a term keeps a module without it
    Given an item i1
    And a term t1
    And the item i1 retires the term t1
    And a specification s1
    When the batches service applies the item i1 to the specification s1
    Then the specification service keeps the module m1
    And the module m1 does not hold the term t1

  @g58 @r58
  Scenario: An item applied that retires an element and a term meaning it keeps a module without the term
    Given a model line m1
    And an element e1
    And the model line m1 restates the element e1
    And an item i1
    And the item i1 retires the model line m1
    And a term t1
    And the term t1 means the element e1
    And the item i1 retires the term t1
    And a specification s1
    When the batches service applies the item i1 to the specification s1
    Then the specification service keeps the module m2
    And the module m2 does not hold the term t1

  @g59 @r59
  Scenario: An item applied that makes two modules imports into one the other whose term its requirement uses
    Given an item i1
    And the item i1 holds `watering`
    And the item i1 holds `plots`
    And a term t1
    And the `plots` module holds the term t1
    And a capability c1
    And the `watering` module holds the capability c1
    And a requirement r1
    And the capability c1 has the requirement r1
    And the requirement r1 uses the term t1
    And a specification s1
    When the batches service applies the item i1 to the specification s1
    Then the specification service keeps `watering`
    And the specification service keeps the module m1
    And the module m1 imports `plots`

  @g60 @r60
  Scenario: An item applied that holds a capability keeps the capability specifying the service its module holds
    Given a capability c1
    And an item i1
    And the item i1 holds the capability c1
    And a module m1
    And the module m1 holds the capability c1
    And a specification s1
    When the batches service applies the item i1 to the specification s1
    Then the module m1 has the service s2
    And the capability c1 specifies the service s2
    And the specification service keeps the capability c1

  @g61 @r61
  Scenario: An item applied that retires a module keeps a domain model without it
    Given an item i1
    And a module m1
    And the item i1 retires the module m1
    And a specification s1
    When the batches service applies the item i1 to the specification s1
    Then the specification service keeps the domain model d1
    And the domain model d1 does not hold the module m1

  @g62 @r62
  Scenario: An item applied that retires a module keeps no module importing it
    Given a module m1
    And a module m2
    And the module m1 imports the module m2
    And an item i1
    And the item i1 retires the module m2
    And a specification s1
    And a module m3
    And the module m3 imports the module m2
    When the batches service applies the item i1 to the specification s1
    Then the specification service keeps the domain model d1
    And the domain model d1 does not hold the module m3

  @g63 @r63
  Scenario: An item applied that retires a module keeps its capabilities in no module
    Given an item i1
    And a module m1
    And the item i1 retires the module m1
    And a capability c1
    And the module m1 holds the capability c1
    And a specification s1
    And a capability c2
    And the module m1 holds the capability c2
    When the batches service applies the item i1 to the specification s1
    Then the specification s1 holds the capability c1
    And the specification service keeps the capability c1
    And the specification service does not keep the capability c2

  @g64 @r64
  Scenario: An item applied that retires a module keeps in no module a capability with the stem of the module
    Given an item i1
    And a module m1
    And the item i1 retires the module m1
    And a stem s1
    And the module m1 has the stem s1
    And a capability c1
    And the capability c1 has the stem s1
    And a specification s2
    And a capability c2
    And the module m1 holds the capability c2
    When the batches service applies the item i1 to the specification s2
    Then the specification s2 holds the capability c1
    And the specification service keeps the capability c1
    And the specification service does not keep the capability c2

  @g66 @r66
  Scenario: Applying an item writes the kind of a capability, a model file and a vocabulary file it brings
    Given a capability c1
    And an item i1
    And the item i1 holds the capability c1
    And a model line m1
    And the item i1 holds the model line m1
    And a specification s1
    When the batches service applies the item i1 to the specification s1
    Then the specification service keeps the capability c2
    And the capability c2 conforms to the kind form
    And the specification service keeps the model file m2
    And the model file m2 conforms to the kind form
    And the specification service keeps the vocabulary file v1
    And the vocabulary file v1 conforms to the kind form

  @g68 @r68
  Scenario: An item applied keeps its model file in the modules folder and its model file and vocabulary file in their forms
    Given a model line m1
    And an item i1
    And the item i1 holds the model line m1
    And a specification s1
    And a model file m2
    And a modules folder m3
    When the batches service applies the item i1 to the specification s1
    Then the specification service keeps the modules folder m3
    And the modules folder m3 holds the model file m2
    And the specification service keeps the model file m4
    And the model file m4 conforms to the model form
    And the specification service keeps the vocabulary file v1
    And the vocabulary file v1 conforms to the vocabulary form

  @g69 @r69
  Scenario: An item applied that imports a module keeps the module of its capability importing it
    Given a capability c1
    And a module m1
    And the module m1 holds the capability c1
    And a requirement r1
    And the capability c1 has the requirement r1
    And an item i1
    And the item i1 holds the requirement r1
    And the item i1 imports the `plots` module
    And a specification s1
    When the batches service applies the item i1 to the specification s1
    Then the module m2 imports `plots`
    And the module m2 holds the capability c1
    And the specification service keeps the capability c1

  @g70 @r70
  Scenario: An item applied that holds a term of the shared vocabulary keeps the term in the shared vocabulary
    Given a term t1
    And this shared vocabulary has the term t1
    And an item i1
    And the item i1 holds the term t1
    And a specification s1
    When the batches service applies the item i1 to the specification s1
    Then this shared vocabulary has the term t1
    And the specification service keeps this shared vocabulary

  @g71 @r71
  Scenario: An item applied that retires a capability keeps it with the status retired
    Given an item i1
    And a capability c1
    And the item i1 retires the capability c1
    And a specification s1
    When the batches service applies the item i1 to the specification s1
    Then the specification s1 holds the capability c1
    And the specification service keeps the capability c1
    And the specification service sets the status of the capability c1 to `retired`

  @g72 @r72
  Scenario: An item applied that retires a term meaning no element keeps a module without it
    Given a term t1
    And the term t1 means no element
    And an item i1
    And the item i1 retires the term t1
    And a specification s1
    When the batches service applies the item i1 to the specification s1
    Then the specification service keeps the module m1
    And the module m1 does not hold the term t1

  @g73 @r73
  Scenario: A requirement group's graph line on an item is applied with the group
    Given a requirement group r1
    And an operation o1
    And the requirement group r1 joins the operation o1
    And an item i1
    And the item i1 holds the requirement group r1
    And a specification s1
    When the batches service applies the item i1 to the specification s1
    Then the requirement group r2 joins the operation o1
    And the specification service keeps the capability c1
    And the capability c1 has the requirement group r2

  @g74 @r74
  Scenario: An item applied that retires one operation keeps neither the operation nor its operation table
    Given a model line m1
    And an operation o1
    And the model line m1 specifies the operation o1
    And an item i1
    And the item i1 retires the model line m1
    And a specification s1
    When the batches service applies the item i1 to the specification s1
    Then the specification service keeps the domain model d1
    And the domain model d1 does not hold the operation o1
    And the specification service keeps the adapter contract a1
    And the adapter contract a1 does not hold the operation o1

  @g75 @r75
  Scenario: An item applied keeps its upstream entry in this bounded context
    Given an upstream entry u1
    And an item i1
    And the item i1 holds the upstream entry u1
    And a specification s1
    When the batches service applies the item i1 to the specification s1
    Then this bounded context holds the upstream entry u1
    And the specification service keeps the upstream entry u1

  @g76 @r76
  Scenario: An item applied that retires every requirement of a capability keeps no feature of the capability
    Given a requirement id r1
    And a capability c1
    And the capability c1 holds the requirement id r1
    And an item i1
    And the item i1 holds the requirement id r1
    And a specification s1
    And a feature f1
    And the capability c1 has the feature f1
    When the batches service applies the item i1 to the specification s1
    Then the specification service does not keep the feature f1

  @g77 @r77
  Scenario: An item applied in a bounded context with a command line keeps a table of each operation it adds in the adapter contract
    Given the cli of this bounded context is `present`
    And a model line m1
    And an item i1
    And the item i1 holds the model line m1
    And an operation o1
    And the model line m1 specifies the operation o1
    And this domain model does not hold the operation o1
    And the item i1 holds no operation table of the operation o1
    And a specification s1
    And an operation table o2
    And an adapter contract a1
    When the batches service applies the item i1 to the specification s1
    Then the operation o1 has the operation table o2
    And the specification service keeps the adapter contract a1
    And the adapter contract a1 holds the operation table o2

  @g78 @r78
  Scenario: An item applied in a bounded context with no command line writes no table of its operations into an adapter contract
    Given the cli of this bounded context is `absent`
    And a model line m1
    And an item i1
    And the item i1 holds the model line m1
    And an operation o1
    And the model line m1 specifies the operation o1
    And this domain model does not hold the operation o1
    And a specification s1
    And an adapter contract a1
    And an operation table o2
    And the operation o1 has the operation table o2
    And the adapter contract a1 holds the operation table o2
    When the batches service applies the item i1 to the specification s1
    Then the specification service does not keep the adapter contract a1

  @g79 @r79
  Scenario: An item applied that retires an element keeps no aggregate holding it
    Given a model line m1
    And an element e1
    And the model line m1 restates the element e1
    And an item i1
    And the item i1 retires the model line m1
    And an aggregate a1
    And the aggregate a1 holds the element e1
    And a specification s1
    When the batches service applies the item i1 to the specification s1
    Then the specification service keeps the aggregate a2
    And the aggregate a2 does not hold the element e1

  @g80 @r80
  Scenario: An item applied whose model line adds a value to a model attribute keeps one member line of the attribute with every value
    Given a model attribute m1
    And this domain model holds the model attribute m1
    And a member line m3
    And the member line m3 has the model attribute m1
    And a model line m2
    And the model line m2 holds the member line m3
    And an item i1
    And the item i1 holds the model line m2
    And a model value m4
    And the member line m3 holds the model value m4
    And a specification s1
    And a member line m5
    And the member line m5 does not have the model attribute m1
    And a model value m6
    And the model attribute m1 has the model value m6
    And a model value m7
    And the model attribute m1 has the model value m7
    And a model value m8
    And the model attribute m1 does not have the model value m8
    When the batches service applies the item i1 to the specification s1
    Then the specification service does not keep the member line m5
    And the specification service keeps the model value m6
    And the specification service keeps the model value m7
    And the specification service does not keep the model value m8
    And the model attribute m1 has the model value m4
    And the specification service keeps the model attribute m1
