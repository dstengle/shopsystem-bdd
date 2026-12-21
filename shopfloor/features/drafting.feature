# generated from spec/capabilities/drafting.md by features generate; do not edit
Feature: Drafting
  Narrator: the person

  @r1
  Scenario: A relation row drafted into an item is kept
    Given an item i1
    And a relation row r1
    When the person drafts the item i1 with the relation row r1
    Then the item i1 holds the relation row r1
    And the drafting service keeps the relation row r1

  @r2
  Scenario: A relation row that does not conform to its form is refused
    Given a relation row r1
    And the relation row r1 does not conform to the relation-row form
    And an item i1
    When the person drafts the item i1 with the relation row r1
    Then the drafting service refuses this request
    And the drafting service names the relation row r1

  @r3
  Scenario: A universal condition drafted into an item is kept
    Given an item i1
    And a universal condition u1
    When the person drafts the item i1 with the universal condition u1
    Then the item i1 holds the universal condition u1
    And the drafting service keeps the universal condition u1

  @r4
  Scenario: An upstream entry drafted into an item is kept
    Given an item i1
    And an upstream entry u1
    When the person drafts the item i1 with the upstream entry u1
    Then the item i1 holds the upstream entry u1
    And the drafting service keeps the upstream entry u1

  @r5
  Scenario: An upstream entry that does not conform to its form is refused
    Given an upstream entry u1
    And the upstream entry u1 does not conform to the upstream-entry form
    And an item i1
    When the person drafts the item i1 with the upstream entry u1
    Then the drafting service refuses this request
    And the drafting service names the upstream entry u1

  @r6
  Scenario: A given block drafted into an item is kept
    Given an item i1
    And a given block g1
    When the person drafts the item i1 with the given block g1
    Then the item i1 holds the given block g1
    And the drafting service keeps the given block g1

  @r7
  Scenario: A given block that does not conform to the example-data form is refused
    Given a given block g1
    And the given block g1 does not conform to the example-data form
    And an item i1
    When the person drafts the item i1 with the given block g1
    Then the drafting service refuses this request
    And the drafting service names the given block g1

  @r8
  Scenario: A line that retires a requirement is kept in the item
    Given an item i1
    And a requirement id r1
    When the person drafts the item i1 with the requirement id r1
    Then the drafting service keeps the requirement r2
    And the item i1 holds the requirement r2

  @r9
  Scenario: Retiring a requirement id that no requirement has is refused
    Given a requirement id r1
    And no requirement has the requirement id r1
    And an item i1
    When the person drafts the item i1 with the requirement id r1
    Then the drafting service refuses this request
    And the drafting service names the requirement id r1

  @r10
  Scenario: Recodifying a capability in an item sets its language
    Given a capability c1
    And an item i1
    When the person recodifies the capability c1 in the item i1
    Then the item i1 holds the capability c1
    And the drafting service sets the language of the capability c1 to `codified-2`
    And the drafting service keeps the item i1

  @r11
  Scenario: Recodifying the universal conditions in an item sets their language
    Given an item i1
    When the person recodifies `universal` in the item i1
    Then the item i1 holds `universal`
    And the drafting service sets the language of `universal` to `codified-2`
    And the drafting service keeps the item i1

  @r12
  Scenario: A universal condition that retires another is kept in the item
    Given an item i1
    And a universal condition id u1
    When the person drafts the item i1 with the universal condition id u1
    Then the drafting service keeps the universal condition u2
    And the item i1 holds the universal condition u2

  @r13
  Scenario: Retiring a universal condition id that no universal condition has is refused
    Given a universal condition id u1
    And no universal condition has the universal condition id u1
    And an item i1
    When the person drafts the item i1 with the universal condition id u1
    Then the drafting service refuses this request
    And the drafting service names the universal condition id u1

  @r15
  Scenario: Rewording a requirement of a capability is refused
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    When the person rewords the requirement r1
    Then the drafting service refuses this request
    And the drafting service names the requirement r1

  @r16
  Scenario: Removing a requirement of a capability is refused
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    When the person removes the requirement r1
    Then the drafting service refuses this request
    And the drafting service names the requirement r1

  @r17
  Scenario: Retiring a requirement with no line replacing it keeps only the requirement id
    Given an item i1
    And a requirement id r1
    And a requirement r2
    And the item i1 holds the requirement r2
    When the person drafts the item i1 with the requirement id r1 and without a requirement
    Then the item i1 holds the requirement id r1
    And the drafting service keeps the requirement id r1
    And the drafting service does not keep the requirement r2

  @r18
  Scenario: Retiring with no line a requirement id that no requirement has is refused
    Given a requirement id r1
    And no requirement has the requirement id r1
    And an item i1
    When the person drafts the item i1 with the requirement id r1 and without a requirement
    Then the drafting service refuses this request
    And the drafting service names the requirement id r1

  @r19
  Scenario: A chore assigned to an item is kept
    Given a chore c1
    And an item i1
    When the person assigns the chore c1 to the item i1
    Then the item i1 holds the chore c1
    And the drafting service keeps the chore c1

  @r20
  Scenario: A chore is not assigned to an item that holds a requirement
    Given a requirement r1
    And an item i1
    And the item i1 holds the requirement r1
    And a chore c1
    When the person assigns the chore c1 to the item i1
    Then the drafting service refuses this request
    And the drafting service names the requirement r1

  @r21
  Scenario: An item that holds a chore is not drafted
    Given a chore c1
    And an item i1
    And the item i1 holds the chore c1
    When the person drafts the item i1
    Then the drafting service refuses this request
    And the drafting service names the chore c1

  @r22
  Scenario: A new capability drafted into an item is kept
    Given an item i1
    And a capability c1
    When the person drafts the item i1 with the capability c1
    Then the item i1 holds the capability c1
    And the drafting service keeps the capability c1

  @r23
  Scenario: Drafting a capability that exists is refused
    Given a capability c1
    And the capability c1 exists
    And an item i1
    When the person drafts the item i1 with the capability c1
    Then the drafting service refuses this request
    And the drafting service names the capability c1

  @r24
  Scenario: Removing a requirement of an item keeps the requirement ids it does not retire
    Given a requirement r1
    And an item i1
    And the item i1 holds the requirement r1
    And a requirement id r2
    And the item i1 holds the requirement id r2
    And the requirement r1 does not retire the requirement id r2
    And a requirement id r3
    And the item i1 holds the requirement id r3
    And the requirement r1 does not retire the requirement id r3
    And a requirement id r4
    And the requirement r1 does not retire the requirement id r4
    And the item i1 does not hold the requirement id r4
    When the person removes the requirement r1
    Then the drafting service keeps the requirement id r2
    And the drafting service keeps the requirement id r3
    And the drafting service does not keep the requirement id r4

  @r25
  Scenario: A term written for a new capability of an item is kept
    Given a capability c1
    And the capability c1 does not exist
    And an item i1
    And the item i1 holds the capability c1
    And a term t1
    When the person writes the term t1 into the item i1
    Then the item i1 holds the term t1
    And the drafting service keeps the term t1

  @r26
  Scenario: A model line declared for a new capability of an item is kept
    Given a capability c1
    And the capability c1 does not exist
    And an item i1
    And the item i1 holds the capability c1
    And a model line m1
    When the person declares the model line m1 in the item i1
    Then the item i1 holds the model line m1
    And the drafting service keeps the model line m1

  @r27
  Scenario: Removing the last requirement of a new capability of an item keeps the capability
    Given a capability c1
    And the capability c1 does not exist
    And an item i1
    And the item i1 holds the capability c1
    And a requirement r1
    And the capability c1 has the requirement r1
    When the person removes the requirement r1
    Then the item i1 holds the capability c1
    And the drafting service keeps the capability c1

  @r28
  Scenario: `work line --retires` names the decisions the retired requirement enforces
    Given a requirement r2
    And a design-decision d1
    And the requirement r2 enforces the design-decision d1
    And a requirement id r1
    And the requirement r2 has the requirement id r1
    And an item i1
    When the person drafts the item i1 with the requirement id r1
    Then the drafting service keeps the requirement r3
    And the item i1 holds the requirement r3
    And the drafting service names the design-decision d1

  @r29
  Scenario: A retirement list applied to an item keeps every requirement it holds
    Given a retirement list r1
    And an item i1
    And a requirement r2
    And the retirement list r1 holds the requirement r2
    And a requirement r3
    And the retirement list r1 holds the requirement r3
    And a requirement r4
    And the retirement list r1 does not hold the requirement r4
    When the person applies the retirement list r1 to the item i1
    Then the drafting service keeps the item i1
    And the drafting service keeps the requirement r2
    And the drafting service keeps the requirement r3
    And the drafting service does not keep the requirement r4

  @r30
  Scenario: A retirement list that names a requirement id no requirement has is refused whole
    Given a requirement id r2
    And no requirement has the requirement id r2
    And a retirement list r1
    And the retirement list r1 holds the requirement id r2
    And an item i1
    When the person applies the retirement list r1 to the item i1
    Then the drafting service refuses this request
    And the drafting service names the requirement id r2
    And the drafting service does not keep the item i1

  @r31
  Scenario: An operation table exposed in an item is kept
    Given an operation table o1
    And an item i1
    When the person exposes the operation table o1 in the item i1
    Then the item i1 holds the operation table o1
    And the drafting service keeps the operation table o1

  @r32
  Scenario: An operation table of an operation that does not exist is refused
    Given an operation o1
    And the operation o1 does not exist
    And an operation table o2
    And the operation o1 has the operation table o2
    And an item i1
    When the person exposes the operation table o2 in the item i1
    Then the drafting service refuses this request
    And the drafting service names the operation table o2

  @r33
  Scenario: An operation exposed again keeps only its new operation table
    Given an operation table o1
    And an operation o2
    And the operation o2 has the operation table o1
    And an item i1
    And the item i1 holds the operation table o1
    And an operation table o3
    And the operation o2 has the operation table o3
    And an operation table o4
    And the item i1 holds the operation o2
    And the operation o2 does not have the operation table o4
    When the person exposes the operation table o3 in the item i1
    Then the drafting service does not keep the operation table o4

  @r34
  Scenario: An operation withheld in an item is kept
    Given an operation o1
    And an item i1
    When the person withholds the operation o1 in the item i1
    Then the item i1 holds the operation o1
    And the drafting service keeps the operation o1

  @r35
  Scenario: Removing a capability from an item takes it and its model lines out
    Given a capability c1
    And an item i1
    And the item i1 holds the capability c1
    And a model line m1
    And the item i1 holds the model line m1
    When the person removes the capability c1 from the item i1
    Then the item i1 does not hold the capability c1
    And the drafting service does not keep the capability c1
    And the item i1 does not hold the model line m1
    And the drafting service does not keep the model line m1

  @r36
  Scenario: Drafting a new capability that another item holds is refused naming that item
    Given a capability c1
    And the capability c1 does not exist
    And an item i1
    And the item i1 holds the capability c1
    And an item i2
    And an item i3
    When the person drafts the item i2 with the capability c1
    Then the drafting service refuses this request
    And the drafting service names the item i3
    And the item i3 holds the capability c1

  @r37
  Scenario: Drafting into a new capability an in-batch item holds is refused naming the item and its batch
    Given an item i1
    And a batch b1
    And the batch b1 holds the item i1
    And a capability c1
    And the capability c1 does not exist
    And the item i1 holds the capability c1
    And a requirement r1
    And the capability c1 has the requirement r1
    And an item i2
    And an item i3
    When the person drafts the item i2 with the requirement r1
    Then the drafting service refuses this request
    And the drafting service names the batch b1
    And the drafting service names the item i3
    And the item i3 holds the capability c1

  @r38
  Scenario: A requirement of an in-batch item is reworded
    Given an item i1
    And the status of the item i1 is `in-batch`
    And a requirement r1
    And the item i1 holds the requirement r1
    And a requirement r2
    When the person rewords the requirement r1
    Then the drafting service keeps the requirement r2
    And the item i1 holds the requirement r2

  @r39
  Scenario: A requirement drafted into an in-batch item is kept
    Given an item i1
    And the status of the item i1 is `in-batch`
    And a requirement r1
    When the person drafts the item i1 with the requirement r1
    Then the item i1 holds the requirement r1
    And the drafting service keeps the requirement r1

  @r40
  Scenario: A requirement removed from an in-batch item is not kept
    Given an item i1
    And the status of the item i1 is `in-batch`
    And a requirement r1
    And the item i1 holds the requirement r1
    When the person removes the requirement r1
    Then the item i1 does not hold the requirement r1
    And the drafting service does not keep the requirement r1

  @r41
  Scenario: A model line that restates an operation is kept in the item
    Given a model line m1
    And an operation o1
    And the model line m1 restates the operation o1
    And an item i1
    When the person declares the model line m1 in the item i1
    Then the item i1 holds the model line m1
    And the drafting service keeps the model line m1

  @r42
  Scenario: An operation exposed in an item without a table given gets its table from the domain model
    Given an operation table o2
    And an operation o1
    And the operation o1 has the operation table o2
    And an item i1
    When the person exposes the operation table o2 in the item i1
    Then the operation table o2 conforms to the operation-table form
    And the drafting service keeps the operation table o2
    And the item i1 holds the operation table o2

  @r43
  Scenario: A model line removed from an item leaves it
    Given a model line m1
    And an item i1
    When the person removes the model line m1 from the item i1
    Then the item i1 does not hold the model line m1
    And the drafting service does not keep the model line m1

  @r44
  Scenario: Removing a model line that an item does not hold is refused
    Given a model line m1
    And an item i1
    And the item i1 does not hold the model line m1
    When the person removes the model line m1 from the item i1
    Then the drafting service refuses this request
    And the drafting service names the model line m1

  @r45
  Scenario: Rewording a model line of an item keeps the new model line
    Given a model line m1
    And an item i1
    And a model line m2
    When the person rewords the model line m1 in the item i1
    Then the drafting service keeps the model line m2
    And the item i1 holds the model line m2

  @r46
  Scenario: Rewording a model line that an item does not hold is refused
    Given a model line m1
    And an item i1
    And the item i1 does not hold the model line m1
    When the person rewords the model line m1 in the item i1
    Then the drafting service refuses this request
    And the drafting service names the model line m1

  @r47
  Scenario: A term removed from an item leaves it
    Given a term t1
    And an item i1
    When the person removes the term t1 from the item i1
    Then the item i1 does not hold the term t1
    And the drafting service does not keep the term t1

  @r48
  Scenario: Removing a term that an item does not hold is refused
    Given a term t1
    And an item i1
    And the item i1 does not hold the term t1
    When the person removes the term t1 from the item i1
    Then the drafting service refuses this request
    And the drafting service names the term t1

  @r50
  Scenario: Rewording a term that an item does not hold is refused
    Given a term t1
    And an item i1
    And the item i1 does not hold the term t1
    When the person rewords the term t1 in the item i1
    Then the drafting service refuses this request
    And the drafting service names the term t1

  @r51
  Scenario: A term written into a pack for an item is kept
    Given a term t1
    And a pack p1
    And an item i1
    When the person writes the term t1 into the pack p1 with the item i1
    Then the item i1 holds the term t1
    And the drafting service keeps the term t1

  @r52
  Scenario: A term that its pack has already is refused
    Given a term t1
    And a pack p1
    And the pack p1 has the term t1
    And an item i1
    When the person writes the term t1 into the pack p1 with the item i1
    Then the drafting service refuses this request
    And the drafting service names the term t1

  @r53
  Scenario: A universal condition removed from an item is no longer kept
    Given a universal condition u1
    And an item i1
    When the person removes the universal condition u1 from the item i1
    Then the item i1 does not hold the universal condition u1
    And the drafting service does not keep the universal condition u1

  @r54
  Scenario: An upstream entry removed from an item is no longer kept
    Given an upstream entry u1
    And an item i1
    When the person removes the upstream entry u1 from the item i1
    Then the item i1 does not hold the upstream entry u1
    And the drafting service does not keep the upstream entry u1

  @r55
  Scenario: A given block removed from an item is no longer kept
    Given a given block g1
    And an item i1
    When the person removes the given block g1 from the item i1
    Then the item i1 does not hold the given block g1
    And the drafting service does not keep the given block g1

  @r56
  Scenario: Removing a universal condition that the item does not hold is refused
    Given a universal condition u1
    And an item i1
    And the item i1 does not hold the universal condition u1
    When the person removes the universal condition u1 from the item i1
    Then the drafting service refuses this request
    And the drafting service names the universal condition u1

  @r57
  Scenario: Removing an upstream entry that the item does not hold is refused
    Given an upstream entry u1
    And an item i1
    And the item i1 does not hold the upstream entry u1
    When the person removes the upstream entry u1 from the item i1
    Then the drafting service refuses this request
    And the drafting service names the upstream entry u1

  @r58
  Scenario: Removing a given block that the item does not hold is refused
    Given a given block g1
    And an item i1
    And the item i1 does not hold the given block g1
    When the person removes the given block g1 from the item i1
    Then the drafting service refuses this request
    And the drafting service names the given block g1

  @r59
  Scenario: A universal condition replaced in an item keeps the new one
    Given a universal condition u1
    And an item i1
    And a universal condition u2
    When the person replaces the universal condition u1 in the item i1
    Then the drafting service keeps the universal condition u2
    And the item i1 holds the universal condition u2

  @r60
  Scenario: An upstream entry replaced in an item keeps the new one
    Given an upstream entry u1
    And an item i1
    And an upstream entry u2
    When the person replaces the upstream entry u1 in the item i1
    Then the drafting service keeps the upstream entry u2
    And the item i1 holds the upstream entry u2

  @r61
  Scenario: A given block replaced in an item keeps the new one
    Given a given block g1
    And an item i1
    And a given block g2
    When the person replaces the given block g1 in the item i1
    Then the drafting service keeps the given block g2
    And the item i1 holds the given block g2

  @r62
  Scenario: Replacing a universal condition that the item does not hold is refused
    Given a universal condition u1
    And an item i1
    And the item i1 does not hold the universal condition u1
    When the person replaces the universal condition u1 in the item i1
    Then the drafting service refuses this request
    And the drafting service names the universal condition u1

  @r63
  Scenario: Replacing an upstream entry that the item does not hold is refused
    Given an upstream entry u1
    And an item i1
    And the item i1 does not hold the upstream entry u1
    When the person replaces the upstream entry u1 in the item i1
    Then the drafting service refuses this request
    And the drafting service names the upstream entry u1

  @r64
  Scenario: Replacing a given block that the item does not hold is refused
    Given a given block g1
    And an item i1
    And the item i1 does not hold the given block g1
    When the person replaces the given block g1 in the item i1
    Then the drafting service refuses this request
    And the drafting service names the given block g1

  @r65
  Scenario: A requirement drafted into an item joins its group of the same group title
    Given a requirement group r1
    And a capability c1
    And the capability c1 has the requirement group r1
    And an item i1
    And the item i1 holds the requirement group r1
    And a group title g1
    And the requirement group r1 has the group title g1
    And a requirement r2
    And the capability c1 has the requirement r2
    And a requirement group r3
    And the requirement group r3 does not have the group title g1
    When the person drafts the item i1 with the requirement r2
    Then the drafting service does not keep the requirement group r3

  @r66
  Scenario: A model line moved in an item is kept
    Given a model line m1
    And an item i1
    When the person moves the model line m1 in the item i1
    Then the item i1 holds the model line m1
    And the drafting service keeps the model line m1

  @r67
  Scenario: Moving a model line that the domain model does not hold is refused
    Given a model line m1
    And this domain model does not hold the model line m1
    And an item i1
    When the person moves the model line m1 in the item i1
    Then the drafting service refuses this request
    And the drafting service names the model line m1

  @r68
  Scenario: A term moved in an item is kept
    Given a term t1
    And an item i1
    When the person moves the term t1 in the item i1
    Then the item i1 holds the term t1
    And the drafting service keeps the term t1

  @r70
  Scenario: A restatement that leaves out a member line of its element names the member line
    Given a model line m1
    And an element e1
    And the model line m1 restates the element e1
    And a member line m2
    And the model line m1 does not hold the member line m2
    And the element e1 holds the member line m2
    And an item i1
    When the person declares the model line m1 in the item i1
    Then the item i1 holds the model line m1
    And the drafting service keeps the model line m1
    And the drafting service names the member line m2

  @r71
  Scenario: A requirement group dedicated to a job serves the job in the item
    Given a requirement group r1
    And a job j1
    And an item i1
    When the person dedicates the requirement group r1 to the job j1 with the item i1
    Then the requirement group r1 serves the job j1
    And the item i1 holds the requirement group r1
    And the drafting service keeps the item i1

  @r73
  Scenario: A plugin pack imported into an item is kept
    Given a pack p1
    And an item i1
    When the person imports the pack p1 into the item i1
    Then the item i1 imports the pack p1
    And the drafting service keeps the item i1

  @r74
  Scenario: Importing a pack that does not exist is refused
    Given a pack p1
    And the pack p1 does not exist
    And an item i1
    When the person imports the pack p1 into the item i1
    Then the drafting service refuses this request
    And the drafting service names the pack p1

  @r75
  Scenario: A model line retired in an item is kept
    Given a model line m1
    And an item i1
    When the person retires the model line m1 in the item i1
    Then the item i1 holds the model line m1
    And the drafting service keeps the model line m1

  @r76
  Scenario: Retiring a model line that the domain model does not hold is refused
    Given a model line m1
    And this domain model does not hold the model line m1
    And an item i1
    When the person retires the model line m1 in the item i1
    Then the drafting service refuses this request
    And the drafting service names the model line m1

  @r77
  Scenario: A term retired in an item is kept
    Given a term t1
    And an item i1
    When the person retires the term t1 in the item i1
    Then the item i1 holds the term t1
    And the drafting service keeps the term t1

  @r79
  Scenario: A model line reinstated in an item is no longer retired
    Given a model line m1
    And an item i1
    When the person reinstates the model line m1 in the item i1
    Then the drafting service keeps the item i2
    And the item i2 does not retire the model line m1

  @r80
  Scenario: Reinstating a model line that the item does not retire is refused
    Given an item i1
    And a model line m1
    And the item i1 does not retire the model line m1
    When the person reinstates the model line m1 in the item i1
    Then the drafting service refuses this request
    And the drafting service names the model line m1

  @r81
  Scenario: A term reinstated in an item is no longer retired
    Given a term t1
    And an item i1
    When the person reinstates the term t1 in the item i1
    Then the drafting service keeps the item i2
    And the item i2 does not retire the term t1

  @r82
  Scenario: Reinstating a term that the item does not retire is refused
    Given an item i1
    And a term t1
    And the item i1 does not retire the term t1
    When the person reinstates the term t1 in the item i1
    Then the drafting service refuses this request
    And the drafting service names the term t1

  @r83
  Scenario: A pack import removed from an item is no longer imported
    Given a pack p1
    And an item i1
    When the person removes the pack p1 from the item i1
    Then the drafting service keeps the item i2
    And the item i2 does not import the pack p1

  @r84
  Scenario: Removing a pack that the item does not import is refused
    Given an item i1
    And a pack p1
    And the item i1 does not import the pack p1
    When the person removes the pack p1 from the item i1
    Then the drafting service refuses this request
    And the drafting service names the pack p1

  @r85
  Scenario: A capability drafted with a driven port keeps the port in the item
    Given an item i1
    And a capability c1
    And a driven port d1
    When the person drafts the item i1 with the capability c1 and the driven port d1
    Then the item i1 holds the capability c1
    And the drafting service keeps the capability c1
    And the driven port d1 holds the capability c1
    And the drafting service keeps the driven port d1

  @r86
  Scenario: A port line drafted with the core lines it supports is kept in the item
    Given a requirement r1
    And a requirement id r2
    And the requirement r1 supports the requirement id r2
    And an item i1
    When the person drafts the item i1 with the requirement r1
    Then the item i1 holds the requirement r1
    And the drafting service keeps the requirement r1

  @r87
  Scenario: A port line drafted as supporting a requirement id no requirement has is refused
    Given a requirement id r2
    And no requirement has the requirement id r2
    And a requirement r1
    And the requirement r1 supports the requirement id r2
    And an item i1
    When the person drafts the item i1 with the requirement r1
    Then the drafting service refuses this request
    And the drafting service names the requirement id r2

  @r88
  Scenario: A port line drafted with the core lines it supports keeps the requirement id it retires
    Given a requirement r1
    And a requirement id r2
    And the requirement r1 supports the requirement id r2
    And an item i1
    And a requirement id r3
    When the person drafts the item i1 with the requirement r1 and the requirement id r3
    Then the item i1 holds the requirement r1
    And the drafting service keeps the requirement r1
    And the item i1 holds the requirement id r3
    And the drafting service keeps the requirement id r3

  @r89
  Scenario: Reinstating a requirement id that the item does not retire is refused
    Given a requirement id r1
    And an item i1
    And the item i1 does not hold the requirement id r1
    When the person reinstates the requirement id r1 in the item i1
    Then the drafting service refuses this request
    And the drafting service names the requirement id r1

  @r90
  Scenario: A requirement id reinstated in an item is no longer retired by it
    Given a requirement id r1
    And an item i1
    When the person reinstates the requirement id r1 in the item i1
    Then the drafting service keeps the item i2
    And the item i2 does not hold the requirement id r1

  @r91
  Scenario: Reinstating a requirement id takes the retirement of the item's own requirement out
    Given a requirement r2
    And a requirement id r1
    And the requirement r2 retires the requirement id r1
    And an item i1
    And the item i1 holds the requirement r2
    And a requirement r3
    And the requirement r3 retires the requirement id r1
    When the person reinstates the requirement id r1 in the item i1
    Then the drafting service keeps the item i2
    And the item i2 does not hold the requirement r3

  @r92
  Scenario: Dedicating a requirement group to a job the product does not hold is refused
    Given this product exists
    And a job j1
    And this product does not hold the job j1
    And a requirement group r1
    And an item i1
    When the person dedicates the requirement group r1 to the job j1 with the item i1
    Then the drafting service refuses this request
    And the drafting service names the job j1

  @r93
  Scenario: A requirement drafted for a job is named with the job
    Given a requirement group r1
    And a job j1
    And an item i1
    And a requirement r2
    When the person dedicates the requirement group r1 to the job j1 with the item i1 and the requirement r2
    Then the item i1 holds the requirement r2
    And the drafting service keeps the requirement r2
    And the drafting service names the requirement r2
    And the drafting service names the requirement group r1
    And the drafting service names the job j1

  @r94
  Scenario: A term that violates v_t6 is kept and the rule named
    Given a term t1
    And the term t1 violates `v_t6`
    And an item i1
    When the person writes the term t1 into the item i1
    Then the item i1 holds the term t1
    And the drafting service keeps the term t1
    And the drafting service names `v_t6`
    And the drafting service completes this request

  @r95
  Scenario: Rewording a term of an item in a capability keeps the new term
    Given a term t1
    And an item i1
    And a capability c1
    And a term t2
    When the person rewords the term t1 in the item i1 with the capability c1
    Then the drafting service keeps the term t2
    And the item i1 holds the term t2

  @r96
  Scenario: A requirement group dedicated to a job of a product not of the product form is kept and the product named
    Given this product does not conform to the product form
    And a requirement group r1
    And a job j1
    And an item i1
    When the person dedicates the requirement group r1 to the job j1 with the item i1
    Then the requirement group r1 serves the job j1
    And the item i1 holds the requirement group r1
    And the drafting service keeps the item i1
    And the drafting service names this product

  @r97
  Scenario: A requirement group dedicated to a job the product holds, given by the job's id, is kept
    Given a job j1
    And this product holds the job j1
    And an id i1
    And the job j1 has the id i1
    And a requirement group r1
    And an item i2
    When the person dedicates the requirement group r1 to the job j1 with the item i2
    Then the requirement group r1 serves the job j1
    And the item i2 holds the requirement group r1
    And the drafting service keeps the item i2

  @r98
  Scenario: A requirement drafted into an item is returned with its id
    Given an item i1
    And a requirement r1
    And a requirement id r2
    And the requirement r1 has the requirement id r2
    When the person drafts the item i1 with the requirement r1
    Then the drafting service returns the requirement id r2
    And the drafting service returns the requirement r1

  @r101
  Scenario: work line --term refuses a verb with no aspect, no Frame: or a Frame: that does not read (case 1)
    Given a term t1
    And the term t1 violates `v_t4`
    And an item i1
    And a rule r1
    And the term t1 violates the rule r1
    And a rule r2
    And the term t1 violates the rule r2
    And a rule r3
    And the term t1 does not violate the rule r3
    When the person writes the term t1 into the item i1
    Then the drafting service refuses this request
    And the drafting service names the term t1
    And the drafting service names the rule r1
    And the drafting service names the rule r2
    And the drafting service does not name the rule r3

  @r101
  Scenario: work line --term refuses a verb with no aspect, no Frame: or a Frame: that does not read (case 2)
    Given a term t1
    And the term t1 violates `v_t7`
    And an item i1
    And a rule r1
    And the term t1 violates the rule r1
    And a rule r2
    And the term t1 violates the rule r2
    And a rule r3
    And the term t1 does not violate the rule r3
    When the person writes the term t1 into the item i1
    Then the drafting service refuses this request
    And the drafting service names the term t1
    And the drafting service names the rule r1
    And the drafting service names the rule r2
    And the drafting service does not name the rule r3

  @r101
  Scenario: work line --term refuses a verb with no aspect, no Frame: or a Frame: that does not read (case 3)
    Given a term t1
    And the term t1 violates `v_t11`
    And an item i1
    And a rule r1
    And the term t1 violates the rule r1
    And a rule r2
    And the term t1 violates the rule r2
    And a rule r3
    And the term t1 does not violate the rule r3
    When the person writes the term t1 into the item i1
    Then the drafting service refuses this request
    And the drafting service names the term t1
    And the drafting service names the rule r1
    And the drafting service names the rule r2
    And the drafting service does not name the rule r3

  @r101
  Scenario: work line --term refuses a verb with no aspect, no Frame: or a Frame: that does not read (case 4)
    Given a term t1
    And the term t1 violates `v_t13`
    And an item i1
    And a rule r1
    And the term t1 violates the rule r1
    And a rule r2
    And the term t1 violates the rule r2
    And a rule r3
    And the term t1 does not violate the rule r3
    When the person writes the term t1 into the item i1
    Then the drafting service refuses this request
    And the drafting service names the term t1
    And the drafting service names the rule r1
    And the drafting service names the rule r2
    And the drafting service does not name the rule r3

  @r101
  Scenario: work line --term refuses a verb with no aspect, no Frame: or a Frame: that does not read (case 5)
    Given a term t1
    And the term t1 violates `v_t14`
    And an item i1
    And a rule r1
    And the term t1 violates the rule r1
    And a rule r2
    And the term t1 violates the rule r2
    And a rule r3
    And the term t1 does not violate the rule r3
    When the person writes the term t1 into the item i1
    Then the drafting service refuses this request
    And the drafting service names the term t1
    And the drafting service names the rule r1
    And the drafting service names the rule r2
    And the drafting service does not name the rule r3

  @r101
  Scenario: work line --term refuses a verb with no aspect, no Frame: or a Frame: that does not read (case 6)
    Given a term t1
    And the term t1 violates `v_t19`
    And an item i1
    And a rule r1
    And the term t1 violates the rule r1
    And a rule r2
    And the term t1 violates the rule r2
    And a rule r3
    And the term t1 does not violate the rule r3
    When the person writes the term t1 into the item i1
    Then the drafting service refuses this request
    And the drafting service names the term t1
    And the drafting service names the rule r1
    And the drafting service names the rule r2
    And the drafting service does not name the rule r3

  @r102
  Scenario: Rewording a term into one that breaks a lexicon rule is refused naming each rule (case 1)
    Given a term t1
    And the term t1 violates `v_t4`
    And an item i1
    And a rule r1
    And the term t1 violates the rule r1
    And a rule r2
    And the term t1 violates the rule r2
    And a rule r3
    And the term t1 does not violate the rule r3
    When the person rewords the term t1 in the item i1
    Then the drafting service refuses this request
    And the drafting service names the term t1
    And the drafting service names the rule r1
    And the drafting service names the rule r2
    And the drafting service does not name the rule r3

  @r102
  Scenario: Rewording a term into one that breaks a lexicon rule is refused naming each rule (case 2)
    Given a term t1
    And the term t1 violates `v_t7`
    And an item i1
    And a rule r1
    And the term t1 violates the rule r1
    And a rule r2
    And the term t1 violates the rule r2
    And a rule r3
    And the term t1 does not violate the rule r3
    When the person rewords the term t1 in the item i1
    Then the drafting service refuses this request
    And the drafting service names the term t1
    And the drafting service names the rule r1
    And the drafting service names the rule r2
    And the drafting service does not name the rule r3

  @r102
  Scenario: Rewording a term into one that breaks a lexicon rule is refused naming each rule (case 3)
    Given a term t1
    And the term t1 violates `v_t11`
    And an item i1
    And a rule r1
    And the term t1 violates the rule r1
    And a rule r2
    And the term t1 violates the rule r2
    And a rule r3
    And the term t1 does not violate the rule r3
    When the person rewords the term t1 in the item i1
    Then the drafting service refuses this request
    And the drafting service names the term t1
    And the drafting service names the rule r1
    And the drafting service names the rule r2
    And the drafting service does not name the rule r3

  @r102
  Scenario: Rewording a term into one that breaks a lexicon rule is refused naming each rule (case 4)
    Given a term t1
    And the term t1 violates `v_t13`
    And an item i1
    And a rule r1
    And the term t1 violates the rule r1
    And a rule r2
    And the term t1 violates the rule r2
    And a rule r3
    And the term t1 does not violate the rule r3
    When the person rewords the term t1 in the item i1
    Then the drafting service refuses this request
    And the drafting service names the term t1
    And the drafting service names the rule r1
    And the drafting service names the rule r2
    And the drafting service does not name the rule r3

  @r102
  Scenario: Rewording a term into one that breaks a lexicon rule is refused naming each rule (case 5)
    Given a term t1
    And the term t1 violates `v_t14`
    And an item i1
    And a rule r1
    And the term t1 violates the rule r1
    And a rule r2
    And the term t1 violates the rule r2
    And a rule r3
    And the term t1 does not violate the rule r3
    When the person rewords the term t1 in the item i1
    Then the drafting service refuses this request
    And the drafting service names the term t1
    And the drafting service names the rule r1
    And the drafting service names the rule r2
    And the drafting service does not name the rule r3

  @r102
  Scenario: Rewording a term into one that breaks a lexicon rule is refused naming each rule (case 6)
    Given a term t1
    And the term t1 violates `v_t19`
    And an item i1
    And a rule r1
    And the term t1 violates the rule r1
    And a rule r2
    And the term t1 violates the rule r2
    And a rule r3
    And the term t1 does not violate the rule r3
    When the person rewords the term t1 in the item i1
    Then the drafting service refuses this request
    And the drafting service names the term t1
    And the drafting service names the rule r1
    And the drafting service names the rule r2
    And the drafting service does not name the rule r3

  @r103
  Scenario: A term written into an item is returned
    Given a term t1
    And an item i1
    When the person writes the term t1 into the item i1
    Then the drafting service returns the term t1

  @r105
  Scenario: A reworded term is kept, returned and the request completed
    Given a term t1
    And an item i1
    And a term t2
    When the person rewords the term t1 in the item i1
    Then the drafting service keeps the term t2
    And the item i1 holds the term t2
    And the drafting service returns the term t2
    And the drafting service completes this request

  @r106
  Scenario: A reworded requirement is kept and returned with its id
    Given a requirement r1
    And an item i1
    And the item i1 holds the requirement r1
    And a requirement r2
    And a requirement id r3
    When the person rewords the requirement r1
    Then the drafting service keeps the requirement r2
    And the item i1 holds the requirement r2
    And the drafting service returns the requirement id r3
    And the requirement r2 has the requirement id r3
    And the drafting service returns the requirement r2

  @r107
  Scenario: Rewording a requirement to the text the item holds changes nothing
    Given a requirement r1
    And an item i1
    And the item i1 holds the requirement r1
    When the person rewords the requirement r1 with the requirement r1
    Then the drafting service changes nothing
    And the drafting service names the requirement r1

  @r108
  Scenario: A term whose part of speech does not fit the element it means is refused
    Given a term t1
    And an element e1
    And the term t1 does not fit the element e1
    And the term t1 means the element e1
    And an item i1
    When the person writes the term t1 into the item i1
    Then the drafting service refuses this request
    And the drafting service names the term t1

  @r109
  Scenario: Rewording a term into one whose part of speech does not fit the element it means is refused
    Given a term t1
    And an element e1
    And the term t1 does not fit the element e1
    And the term t1 means the element e1
    And an item i1
    When the person rewords the term t1 in the item i1
    Then the drafting service refuses this request
    And the drafting service names the term t1

  @r110
  Scenario: work line --term refuses a frame that text other than a frame follows in its entry, naming the frame
    Given a frame f1
    And a term t1
    And the frame f1 does not end the term t1
    And the term t1 has the frame f1
    And an item i1
    When the person writes the term t1 into the item i1
    Then the drafting service refuses this request
    And the drafting service names the frame f1

  @r111
  Scenario: work line --term refuses a slot of a frame that names no kind, no actor and no parameter, naming the slot
    Given a frame f1
    And a term t1
    And the term t1 has the frame f1
    And a slot s1
    And the frame f1 has the slot s1
    And the slot s1 refers to no term
    And the slot s1 refers to no parameter
    And an item i1
    When the person writes the term t1 into the item i1
    Then the drafting service refuses this request
    And the drafting service names the slot s1

  @r112
  Scenario: spec check --item reports the item's lexicon problems as work ready does, and --reword-term warns as --term does
    Given a term t1
    And the term t1 violates `v_t6`
    And an item i1
    When the person rewords the term t1 in the item i1
    Then the item i1 holds the term t1
    And the drafting service keeps the term t1
    And the drafting service names `v_t6`
    And the drafting service completes this request

  @r113
  Scenario: A line drafted into one capability that retires a requirement of another is kept in the item
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And a requirement id r2
    And the requirement r1 has the requirement id r2
    And an item i1
    And a capability c2
    And a requirement r3
    And an item i2
    When the person drafts the item i1 with the requirement id r2 and the capability c2
    Then the capability c2 has the requirement r3
    And the requirement r3 retires the requirement id r2
    And the drafting service keeps the item i2
    And the item i2 holds the requirement r3

  @r119
  Scenario: Moving a term that no module holds is refused
    Given a term t1
    And no module holds the term t1
    And an item i1
    When the person moves the term t1 in the item i1
    Then the drafting service refuses this request
    And the drafting service names the term t1

  @r120
  Scenario: A new capability drafted with a module is kept in that module
    Given an item i1
    And a capability c1
    And a module m1
    When the person drafts the item i1 with the capability c1 and the module m1
    Then the item i1 holds the capability c1
    And the drafting service keeps the capability c1
    And the module m1 holds the capability c1
    And the drafting service keeps the module m1

  @r121
  Scenario: Retiring a term that no module holds is refused
    Given a term t1
    And no module holds the term t1
    And an item i1
    When the person retires the term t1 in the item i1
    Then the drafting service refuses this request
    And the drafting service names the term t1

  @r122
  Scenario: A module retired in an item is kept
    Given a module m1
    And an item i1
    When the person retires the module m1 in the item i1
    Then the drafting service keeps the item i2
    And the item i2 retires the module m1

  @r123
  Scenario: Retiring a module that the domain model does not hold is refused
    Given a module m1
    And this domain model does not hold the module m1
    And an item i1
    When the person retires the module m1 in the item i1
    Then the drafting service refuses this request
    And the drafting service names the module m1

  @r124
  Scenario: Retiring a module that holds a model line is refused
    Given a model line m2
    And a module m1
    And the module m1 holds the model line m2
    And an item i1
    When the person retires the module m1 in the item i1
    Then the drafting service refuses this request
    And the drafting service names the model line m2

  @r125
  Scenario: Retiring a module that holds a term is refused
    Given a term t1
    And a module m1
    And the module m1 holds the term t1
    And an item i1
    When the person retires the module m1 in the item i1
    Then the drafting service refuses this request
    And the drafting service names the term t1

  @r126
  Scenario: Retiring a module that holds a capability with a requirement is refused
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And a module m1
    And the module m1 holds the capability c1
    And an item i1
    When the person retires the module m1 in the item i1
    Then the drafting service refuses this request
    And the drafting service names the requirement r1

  @r127
  Scenario: A module imported into an item with a capability is kept
    Given a module m1
    And an item i1
    And a capability c1
    When the person imports the module m1 into the item i1 with the capability c1
    Then the item i1 imports the module m1
    And the drafting service keeps the item i1

  @r128
  Scenario: Importing a module that the domain model does not hold is refused
    Given a module m1
    And this domain model does not hold the module m1
    And an item i1
    When the person imports the module m1 into the item i1
    Then the drafting service refuses this request
    And the drafting service names the module m1

  @r129
  Scenario: Importing a module that the module of the capability imports already is refused
    Given a capability c1
    And the `watering` module holds the capability c1
    And the `watering` module imports `plots`
    And an item i1
    When the person imports `plots` into the item i1 with the capability c1
    Then the drafting service refuses this request
    And the drafting service names `plots`

  @r130
  Scenario: A chore assigned to an in-batch item that holds a chore is kept in place of it
    Given an item i1
    And the status of the item i1 is `in-batch`
    And a chore c1
    And the item i1 holds the chore c1
    And a chore c2
    When the person assigns the chore c2 to the item i1
    Then the item i1 holds the chore c2
    And the drafting service keeps the chore c2

  @r131
  Scenario: A term that the shared vocabulary has already is refused
    Given a term t1
    And this shared vocabulary has the term t1
    And an item i1
    When the person writes the term t1 into this shared vocabulary with the item i1
    Then the drafting service refuses this request
    And the drafting service names the term t1

  @r132
  Scenario: A term written into the shared vocabulary for an item is kept
    Given a term t1
    And an item i1
    When the person writes the term t1 into this shared vocabulary with the item i1
    Then the item i1 holds the term t1
    And the drafting service keeps the term t1

  @r133
  Scenario: work line retires a capability in an item
    Given a capability c1
    And an item i1
    And a design-decision d1
    When the person retires the capability c1 in the item i1 with the design-decision d1
    Then the drafting service keeps the item i2
    And the item i2 retires the capability c1

  @r134
  Scenario: work line refuses to retire a capability with a live requirement
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And an item i1
    When the person retires the capability c1 in the item i1
    Then the drafting service refuses this request
    And the drafting service names the requirement r1

  @r135
  Scenario: work line refuses to retire a capability without a design-decision
    Given a capability c1
    And an item i1
    When the person retires the capability c1 in the item i1 without a design-decision
    Then the drafting service refuses this request
    And the drafting service names the capability c1

  @r136
  Scenario: Rewording a term meaning no element of an item in a capability keeps the new term
    Given a term t1
    And the term t1 means no element
    And an item i1
    And a capability c1
    And a term t2
    When the person rewords the term t1 in the item i1 with the capability c1
    Then the drafting service keeps the term t2
    And the item i1 holds the term t2

  @r137
  Scenario: A term meaning no element retired in an item is kept
    Given a term t1
    And the term t1 means no element
    And an item i1
    When the person retires the term t1 in the item i1
    Then the item i1 holds the term t1
    And the drafting service keeps the term t1

  @r138
  Scenario: A requirement group joined to an operation's graph on an item is kept with its graph line
    Given a requirement group r1
    And an operation o1
    And an item i1
    When the person joins the requirement group r1 to the operation o1 with the item i1
    Then the requirement group r1 joins the operation o1
    And the item i1 holds the requirement group r1
    And the drafting service keeps the item i1

  @r139
  Scenario: A chore assigned to a ready item that holds a chore is kept in place of it
    Given an item i1
    And the status of the item i1 is `ready`
    And a chore c1
    And the item i1 holds the chore c1
    And a chore c2
    When the person assigns the chore c2 to the item i1
    Then the item i1 holds the chore c2
    And the drafting service keeps the chore c2

  @r140
  Scenario: A requirement group in no capability and not in the item is refused when joined to an operation's graph, naming the group
    Given a requirement group r1
    And no capability has the requirement group r1
    And an item i1
    And the item i1 does not hold the requirement group r1
    And an operation o1
    When the person joins the requirement group r1 to the operation o1 with the item i1
    Then the drafting service refuses this request
    And the drafting service names the requirement group r1

  @r141
  Scenario: Removing the last requirement of a group takes the group's graph line out of the item
    Given a requirement r1
    And a requirement group r2
    And the requirement group r2 has the requirement r1
    And an item i1
    And the item i1 holds the requirement r1
    And a graph line g1
    And the graph line g1 is for the requirement group r2
    And the item i1 holds the graph line g1
    When the person removes the requirement r1
    Then the item i1 does not hold the graph line g1
    And the drafting service does not keep the graph line g1

  @r142
  Scenario: A graph line removed from an item is no longer kept
    Given a graph line g1
    And an item i1
    When the person removes the graph line g1 from the item i1
    Then the item i1 does not hold the graph line g1
    And the drafting service does not keep the graph line g1

  @r143
  Scenario: Removing a graph line that the item does not hold is refused
    Given a graph line g1
    And an item i1
    And the item i1 does not hold the graph line g1
    When the person removes the graph line g1 from the item i1
    Then the drafting service refuses this request
    And the drafting service names the graph line g1

  @r144
  Scenario: A term meaning no element retired in an item is kept when another term has its word
    Given a word w1
    And a term t1
    And the term t1 has the word w1
    And a term t2
    And the term t2 means no element
    And the term t2 has the word w1
    And an item i1
    When the person retires the term t2 in the item i1
    Then the item i1 holds the term t2
    And the drafting service keeps the term t2

  @r145
  Scenario: A model line of one operation retired in an item is kept
    Given a model line m1
    And an operation o1
    And the model line m1 specifies the operation o1
    And an item i1
    When the person retires the model line m1 in the item i1
    Then the item i1 holds the model line m1
    And the drafting service keeps the model line m1

  @r146
  Scenario: Retiring a model line of an operation that the domain model does not hold is refused
    Given a model line m1
    And an operation o1
    And the model line m1 specifies the operation o1
    And this domain model does not hold the operation o1
    And an item i1
    When the person retires the model line m1 in the item i1
    Then the drafting service refuses this request
    And the drafting service names the model line m1

  @r147
  Scenario: Recodifying a capability with no language sets its language
    Given a capability c1
    And the capability c1 has no language
    And an item i1
    When the person recodifies the capability c1 in the item i1
    Then the item i1 holds the capability c1
    And the drafting service sets the language of the capability c1 to `codified-2`
    And the drafting service keeps the item i1

  @r148
  Scenario: A line drafted with a 0.29 id goes into the group that restates the id
    Given a requirement group r1
    And a capability c1
    And the capability c1 has the requirement group r1
    And a requirement id r2
    And the requirement group r1 restates the requirement id r2
    And the requirement group r1 has no requirement
    And an item i1
    And a requirement r3
    When the person drafts the item i1 with the requirement id r2 and the requirement r3
    Then the item i1 holds the requirement r3
    And the requirement group r1 has the requirement r3
    And the drafting service keeps the requirement group r1

  @r149
  Scenario: An operation exposed in an item and removed from it leaves no operation table in the item
    Given an operation table o1
    And an operation o2
    And the operation o2 has the operation table o1
    And an item i1
    And the item i1 holds the operation table o1
    When the person removes the operation o2 from the item i1
    Then the item i1 does not hold the operation table o1
    And the drafting service does not keep the operation table o1

  @r150
  Scenario: An operation withheld in an item and removed from it is no longer withheld in the item
    Given an operation o1
    And an item i1
    And the item i1 holds the operation o1
    When the person removes the operation o1 from the item i1
    Then the item i1 does not hold the operation o1
    And the drafting service does not keep the operation o1

  @r151
  Scenario: A line form drafted into an item is kept as the requirement it composes, never as the form
    Given an item i1
    And a line form l1
    When the person drafts the item i1 with the line form l1
    Then the line form l1 has the tree t1
    And the drafting service keeps the requirement r1
    And the item i1 holds the requirement r1
    And the requirement r1 has the tree t1
    And the drafting service does not keep the line form l1

  @r152
  Scenario: A requirement of an item reworded from a line form is kept as the requirement it composes, never as the form
    Given a requirement r1
    And an item i1
    And the item i1 holds the requirement r1
    And a line form l1
    And a requirement r2
    And a tree t1
    When the person rewords the requirement r1 with the line form l1
    Then the line form l1 has the tree t1
    And the drafting service keeps the requirement r2
    And the item i1 holds the requirement r2
    And the requirement r2 has the tree t1
    And the drafting service does not keep the line form l1

  @r153
  Scenario: A line form drafted into an item with a slot that holds nothing the slot accepts is refused as its composition is
    Given a form slot f1
    And a line form l1
    And the line form l1 has the form slot f1
    And the form slot f1 accepts no element in the form slot f1
    And an item i1
    And an element e1
    And the form slot f1 accepts the element e1
    And an element e2
    And the form slot f1 accepts the element e2
    And an element e3
    And the form slot f1 does not accept the element e3
    When the person drafts the item i1 with the line form l1
    Then the drafting service refuses this request
    And the drafting service names the form slot f1
    And the drafting service names the element e1
    And the drafting service names the element e2
    And the drafting service does not name the element e3

  @r154
  Scenario: A requirement reworded from a line form with a slot that holds nothing the slot accepts is refused as its composition is
    Given a form slot f1
    And a line form l1
    And the line form l1 has the form slot f1
    And the form slot f1 accepts no element in the form slot f1
    And a requirement r1
    And an item i1
    And the item i1 holds the requirement r1
    And an element e1
    And the form slot f1 accepts the element e1
    And an element e2
    And the form slot f1 accepts the element e2
    And an element e3
    And the form slot f1 does not accept the element e3
    When the person rewords the requirement r1 with the line form l1
    Then the drafting service refuses this request
    And the drafting service names the form slot f1
    And the drafting service names the element e1
    And the drafting service names the element e2
    And the drafting service does not name the element e3

  @r155
  Scenario: A line drafted into a capability whose requirements no group has is kept as a requirement with its own title, in no group
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And no requirement group has a requirement of the capability c1
    And a requirement r2
    And the capability c1 has the requirement r2
    And an item i1
    And a requirement group r5
    And the item i1 holds the requirement group r5
    When the person drafts the item i1 with the requirement r2
    Then the requirement r3 has the requirement title r4
    And the item i1 holds the requirement r3
    And the drafting service keeps the item i1
    And the drafting service does not keep the requirement group r5

  @r156
  Scenario: A line drafted into a new capability is kept as a requirement with its own title, in no group
    Given an item i1
    And a capability c1
    And a requirement r1
    And a requirement group r4
    And the item i1 holds the requirement group r4
    When the person drafts the item i1 with the capability c1 and the requirement r1
    Then the requirement r2 has the requirement title r3
    And the item i1 holds the requirement r2
    And the drafting service keeps the item i1
    And the drafting service does not keep the requirement group r4

  @r157
  Scenario: A line drafted into a capability whose requirements groups have is kept in a group, as before
    Given a requirement r2
    And a capability c1
    And the capability c1 has the requirement r2
    And a requirement group r1
    And the requirement group r1 has the requirement r2
    And a requirement r3
    And the capability c1 has the requirement r3
    And an item i1
    When the person drafts the item i1 with the requirement r3
    Then the item i1 holds the requirement r3
    And the drafting service keeps the requirement group r4
    And the requirement group r4 has the requirement r3

  @r158
  Scenario: A given block drafted for a requirement no group has, named by its id, is kept as the requirement's
    Given a requirement r1
    And no requirement group has the requirement r1
    And an item i1
    And the item i1 holds the requirement r1
    And a requirement id r2
    And the requirement r1 has the requirement id r2
    And a given block g1
    When the person drafts the item i1 with the given block g1 and the requirement id r2
    Then the requirement r1 has the given block g1
    And the item i1 holds the requirement r1
    And the drafting service keeps the item i1

  @r159
  Scenario: A requirement dedicated to a job serves the job in the item
    Given a requirement r1
    And a job j1
    And an item i1
    When the person dedicates the requirement r1 to the job j1 with the item i1
    Then the requirement r1 serves the job j1
    And the item i1 holds the requirement r1
    And the drafting service keeps the item i1

  @r160
  Scenario: A reworded requirement keeps the job it serves
    Given a requirement r1
    And a job j1
    And the requirement r1 serves the job j1
    And an item i1
    And the item i1 holds the requirement r1
    And a requirement r2
    When the person rewords the requirement r1
    Then the requirement r2 serves the job j1
    And the item i1 holds the requirement r2
    And the drafting service keeps the item i1

  @r161
  Scenario: A reworded requirement keeps its title
    Given a requirement title r2
    And a requirement r1
    And the requirement r1 has the requirement title r2
    And an item i1
    And the item i1 holds the requirement r1
    And a requirement r3
    When the person rewords the requirement r1
    Then the requirement r3 has the requirement title r2
    And the item i1 holds the requirement r3
    And the drafting service keeps the item i1

  @r162
  Scenario: A reworded requirement keeps its given block
    Given a given block g1
    And a requirement r1
    And the requirement r1 has the given block g1
    And an item i1
    And the item i1 holds the requirement r1
    And a requirement r2
    When the person rewords the requirement r1
    Then the requirement r2 has the given block g1
    And the item i1 holds the requirement r2
    And the drafting service keeps the item i1

  @r163
  Scenario: A removed requirement takes its given block out of the item
    Given a given block g1
    And a requirement r1
    And the requirement r1 has the given block g1
    And an item i1
    And the item i1 holds the requirement r1
    When the person removes the requirement r1
    Then the item i1 does not hold the given block g1
    And the drafting service does not keep the given block g1

  @r164
  Scenario: A line that retires a requirement no group has is kept as a requirement with its own title
    Given a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And no requirement group has the requirement r1
    And a requirement id r2
    And the requirement r1 has the requirement id r2
    And an item i1
    And a requirement r3
    When the person drafts the item i1 with the requirement id r2 and the requirement r3
    Then the requirement r4 retires the requirement id r2
    And the item i1 holds the requirement r4
    And the drafting service keeps the item i1
    And the requirement r5 has the requirement title r6
    And the item i1 holds the requirement r5
