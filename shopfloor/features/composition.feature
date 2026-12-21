# generated from spec/capabilities/composition.md by features generate; do not edit
Feature: Composition
  Narrator: the person

  @r1
  Scenario: A line form composed is returned as the language linearises its tree, with its logical form
    Given a line form l1
    When the person composes the line form l1
    Then the line form l1 has the tree t1
    And the specification service returns the requirement r1
    And the requirement r1 has the tree t1
    And the specification service returns the logical form l2
    And the requirement r1 has the logical form l2

  @r2
  Scenario: A line form with a condition slot is composed to a requirement with a precondition
    Given a condition slot c1
    And a line form l1
    And the line form l1 has the condition slot c1
    When the person composes the line form l1
    Then the specification service returns the requirement r1
    And the requirement r1 has the precondition p1

  @r3
  Scenario: A line form with a slot that holds nothing the slot accepts is refused, naming the slot and what it accepts
    Given a form slot f1
    And a line form l1
    And the line form l1 has the form slot f1
    And the form slot f1 accepts no element in the form slot f1
    And an element e1
    And the form slot f1 accepts the element e1
    And an element e2
    And the form slot f1 accepts the element e2
    And an element e3
    And the form slot f1 does not accept the element e3
    When the person composes the line form l1
    Then the specification service refuses this request
    And the specification service names the form slot f1
    And the specification service names the element e1
    And the specification service names the element e2
    And the specification service does not name the element e3

  @r4
  Scenario: The form slots of a line form are returned, each with whether it is optional and every element it accepts
    Given a line form l1
    And a form slot f1
    And the line form l1 has the form slot f1
    And a form slot f2
    And the line form l1 has the form slot f2
    And a form slot f3
    And the line form l1 does not have the form slot f3
    And a form slot f4
    And the line form l1 has the form slot f4
    And a form slot f5
    And the line form l1 has the form slot f5
    And an element e1
    And a form slot f6
    And the line form l1 has the form slot f6
    And the form slot f6 accepts the element e1
    And an element e2
    And a form slot f7
    And the line form l1 has the form slot f7
    And the form slot f7 accepts the element e2
    And an element e3
    And a form slot f8
    And the line form l1 has the form slot f8
    And the form slot f8 does not accept the element e3
    When the person lists the form slots of the line form l1
    Then the specification service returns the form slot f1
    And the specification service returns the form slot f2
    And the specification service does not return the form slot f3
    And the specification service returns the necessity of the form slot f4
    And the specification service returns the necessity of the form slot f5
    And the specification service returns the element e1
    And the specification service returns the element e2
    And the specification service does not return the element e3

  @r5
  Scenario: A form slot that a line form already fills narrows what the other form slots are returned to accept
    Given a form slot f1
    And a line form l1
    And the line form l1 has the form slot f1
    And an element e1
    And the form slot f1 holds the element e1
    And an element e2
    And the element e1 admits the element e2
    And an element e3
    And the element e1 admits the element e3
    And an element e4
    And the element e1 does not admit the element e4
    When the person lists the form slots of the line form l1
    Then the specification service returns the element e2
    And the specification service returns the element e3
    And the specification service does not return the element e4

  @r6
  Scenario: A line form with a negation slot is composed to a requirement whose act is negated
    Given a negation slot n1
    And a line form l1
    And the line form l1 has the negation slot n1
    When the person composes the line form l1
    Then the specification service returns the requirement r1
    And the requirement r1 uses `not-response`

  @r7
  Scenario: A line form with a second act slot is composed to a requirement of two acts joined by and
    Given a second act slot s1
    And a line form l1
    And the line form l1 has the second act slot s1
    When the person composes the line form l1
    Then the specification service returns the requirement r1
    And the requirement r1 uses `and-response`

  @r8
  Scenario: A line form with an owner slot is composed to a requirement that names the thing of a thing
    Given an owner slot o1
    And a line form l1
    And the line form l1 has the owner slot o1
    When the person composes the line form l1
    Then the specification service returns the requirement r1
    And the requirement r1 uses `of-relation`

  @r9
  Scenario: A line form with a parameter slot is composed to a requirement whose request has the parameter
    Given a parameter slot p1
    And a line form l1
    And the line form l1 has the parameter slot p1
    When the person composes the line form l1
    Then the specification service returns the requirement r1
    And the requirement r1 uses `request-params`

  @r10
  Scenario: A requirement composed parses back to the tree of its line form
    Given a tree t1
    And a line form l1
    And the line form l1 has the tree t1
    And a requirement r1
    And the requirement r1 has the tree t1
    When the person parses the requirement r1
    Then the language service returns the tree t1

  @r11
  Scenario: A line form with a refusal slot is composed to a requirement whose service refuses the request
    Given a refusal slot r1
    And a line form l1
    And the line form l1 has the refusal slot r1
    When the person composes the line form l1
    Then the specification service returns the requirement r2
    And the requirement r2 has the refusal r3

  @r12
  Scenario: A line form with a setting slot is composed to a requirement that sets an attribute to a value
    Given a setting slot s1
    And a line form l1
    And the line form l1 has the setting slot s1
    When the person composes the line form l1
    Then the specification service returns the requirement r1
    And the requirement r1 uses `set-attribute`

  @r14
  Scenario: A thing a setting slot holds narrows the setting's attribute and value to that thing's
    Given a setting slot s1
    And a line form l1
    And the line form l1 has the setting slot s1
    And a model object m1
    And the setting slot s1 holds the model object m1
    And an element e1
    And the model object m1 admits the element e1
    And an element e2
    And the model object m1 admits the element e2
    And an element e3
    And the model object m1 does not admit the element e3
    When the person lists the form slots of the line form l1
    Then the specification service returns the element e1
    And the specification service returns the element e2
    And the specification service does not return the element e3

  @r15
  Scenario: A service a response slot holds narrows the response verb to the verbs of that service's operations
    Given a response slot r1
    And a line form l1
    And the line form l1 has the response slot r1
    And a model service m1
    And the response slot r1 holds the model service m1
    And a model operation m2
    And the model service m1 admits the model operation m2
    And a model operation m3
    And the model service m1 admits the model operation m3
    And a model operation m4
    And the model service m1 does not admit the model operation m4
    When the person lists the form slots of the line form l1
    Then the specification service returns the model operation m2
    And the specification service returns the model operation m3
    And the specification service does not return the model operation m4

  @r16
  Scenario: A verb a response slot holds narrows the response object to the objects its frames take
    Given a response slot r1
    And a line form l1
    And the line form l1 has the response slot r1
    And a model operation m1
    And the response slot r1 holds the model operation m1
    And a model object m2
    And the model operation m1 admits the model object m2
    And a model object m3
    And the model operation m1 admits the model object m3
    And a model object m4
    And the model operation m1 does not admit the model object m4
    When the person lists the form slots of the line form l1
    Then the specification service returns the model object m2
    And the specification service returns the model object m3
    And the specification service does not return the model object m4

  @r17
  Scenario: A line form whose response slot holds several things is composed to a requirement that names them joined by and
    Given a response slot r1
    And a line form l1
    And the line form l1 has the response slot r1
    And an element e1
    And the response slot r1 holds the element e1
    And an element e2
    And the response slot r1 holds the element e2
    When the person composes the line form l1
    Then the specification service returns the requirement r2
    And the requirement r2 uses `and-list`

  @r18
  Scenario: A line form with several parameter slots is composed to a requirement whose request has each parameter
    Given a parameter slot p1
    And a line form l1
    And the line form l1 has the parameter slot p1
    And a parameter slot p2
    And the line form l1 has the parameter slot p2
    When the person composes the line form l1
    Then the specification service returns the requirement r1
    And the requirement r1 uses `request-params`

  @r19
  Scenario: A line form with a missing parameter slot is composed to a requirement whose request is made without the parameter
    Given a missing parameter slot m1
    And a line form l1
    And the line form l1 has the missing parameter slot m1
    When the person composes the line form l1
    Then the specification service returns the requirement r1
    And the requirement r1 uses `request-params`

  @r20
  Scenario: A line form with a refusal slot and no refusal reason slot is composed to a requirement that refuses the request and names no reason
    Given a refusal slot r1
    And a line form l1
    And the line form l1 has the refusal slot r1
    And the line form l1 has no refusal reason slot
    When the person composes the line form l1
    Then the specification service returns the requirement r2
    And the requirement r2 has the refusal r3

  @r21
  Scenario: A trigger slot accepts every kind of agent by its noun, beside the actors
    Given an agent object a1
    And a domain model d1
    And the domain model d1 holds the agent object a1
    And a line form l1
    And a trigger slot t1
    And the line form l1 has the trigger slot t1
    When the person lists the form slots of the line form l1
    Then the specification service returns the trigger slot t1
    And the trigger slot t1 accepts the agent object a1

  @r22
  Scenario: A kind of agent a trigger slot holds is composed with a, as the actor of the trigger
    Given a trigger slot t1
    And a line form l1
    And the line form l1 has the trigger slot t1
    And an agent object a1
    And the trigger slot t1 holds the agent object a1
    When the person composes the line form l1
    Then the specification service returns the requirement r1
    And the requirement r1 uses `a-noun`

  @r23
  Scenario: A kind of agent a trigger slot holds narrows the trigger verb as an actor does
    Given a trigger slot t1
    And a line form l1
    And the line form l1 has the trigger slot t1
    And an agent object a1
    And the trigger slot t1 holds the agent object a1
    And a model operation m1
    And the agent object a1 admits the model operation m1
    And a model operation m2
    And the agent object a1 admits the model operation m2
    And a model operation m3
    And the agent object a1 does not admit the model operation m3
    When the person lists the form slots of the line form l1
    Then the specification service returns the model operation m1
    And the specification service returns the model operation m2
    And the specification service does not return the model operation m3

  @r24
  Scenario: A line form with a second object slot is composed to a requirement whose act takes a recipient after a fixed word
    Given a second object slot s1
    And a line form l1
    And the line form l1 has the second object slot s1
    When the person composes the line form l1
    Then the specification service returns the requirement r1
    And the requirement r1 has the recipient r2

  @r25
  Scenario: A verb a form slot holds narrows the second object to the recipients its frames take after a fixed word
    Given a form slot f1
    And a line form l1
    And the line form l1 has the form slot f1
    And a model operation m1
    And the form slot f1 holds the model operation m1
    And a recipient r1
    And the model operation m1 admits the recipient r1
    And a recipient r2
    And the model operation m1 admits the recipient r2
    And a recipient r3
    And the model operation m1 does not admit the recipient r3
    When the person lists the form slots of the line form l1
    Then the specification service returns the recipient r1
    And the specification service returns the recipient r2
    And the specification service does not return the recipient r3

  @r26
  Scenario: A line form with a second condition slot is composed to a requirement whose conditions are joined by and
    Given a second condition slot s1
    And a line form l1
    And the line form l1 has the second condition slot s1
    When the person composes the line form l1
    Then the specification service returns the requirement r1
    And the requirement r1 uses `and-condition`

  @r27
  Scenario: A line form with a condition negation slot is composed to a requirement whose condition is negated
    Given a condition negation slot c1
    And a line form l1
    And the line form l1 has the condition negation slot c1
    When the person composes the line form l1
    Then the specification service returns the requirement r1
    And the requirement r1 uses `not-condition`

  @r28
  Scenario: A line form with a condition member slot is composed to a requirement whose condition's thing holds another
    Given a condition member slot c1
    And a line form l1
    And the line form l1 has the condition member slot c1
    When the person composes the line form l1
    Then the specification service returns the requirement r1
    And the requirement r1 uses `holds-relation`

  @r29
  Scenario: A line form with a condition container slot is composed to a requirement whose condition's thing is in another
    Given a condition container slot c1
    And a line form l1
    And the line form l1 has the condition container slot c1
    When the person composes the line form l1
    Then the specification service returns the requirement r1
    And the requirement r1 uses `is-in`

  @r30
  Scenario: A thing a second condition slot holds narrows the second condition's attribute, value and state to that thing's
    Given a second condition slot s1
    And a line form l1
    And the line form l1 has the second condition slot s1
    And a model object m1
    And the second condition slot s1 holds the model object m1
    And an element e1
    And the model object m1 admits the element e1
    And an element e2
    And the model object m1 admits the element e2
    And an element e3
    And the model object m1 does not admit the element e3
    When the person lists the form slots of the line form l1
    Then the specification service returns the element e1
    And the specification service returns the element e2
    And the specification service does not return the element e3

  @r31
  Scenario: A line form with a determiner slot is composed to a requirement that says its thing with the determiner
    Given a determiner slot d1
    And a line form l1
    And the line form l1 has the determiner slot d1
    When the person composes the line form l1
    Then the determiner slot d1 has the construct c1
    And the specification service returns the requirement r1
    And the requirement r1 uses the construct c1

  @r32
  Scenario: A line form with a relative clause slot is composed to a requirement that says a relative clause on its thing
    Given a relative clause slot r1
    And a line form l1
    And the line form l1 has the relative clause slot r1
    When the person composes the line form l1
    Then the relative clause slot r1 has the construct c1
    And the specification service returns the requirement r2
    And the requirement r2 uses the construct c1

  @r33
  Scenario: A thing slot is listed with its determiner slot and its relative clause slot, narrowed to what its thing admits
    Given a thing slot t1
    And a line form l1
    And the line form l1 has the thing slot t1
    And a model object m1
    And the thing slot t1 holds the model object m1
    And a determiner slot d1
    And the thing slot t1 has the determiner slot d1
    And a relative clause slot r1
    And the thing slot t1 has the relative clause slot r1
    And an element e1
    And the model object m1 admits the element e1
    And an element e2
    And the model object m1 admits the element e2
    And an element e3
    And the model object m1 does not admit the element e3
    When the person lists the form slots of the line form l1
    Then the specification service returns the determiner slot d1
    And the specification service returns the relative clause slot r1
    And the specification service returns the element e1
    And the specification service returns the element e2
    And the specification service does not return the element e3

  @r34
  Scenario: A line form with a comparison slot is composed to a requirement that compares a value or a count
    Given a comparison slot c1
    And a line form l1
    And the line form l1 has the comparison slot c1
    When the person composes the line form l1
    Then the comparison slot c1 has the construct c2
    And the specification service returns the requirement r1
    And the requirement r1 uses the construct c2

  @r35
  Scenario: A line form with an order slot is composed to a requirement that orders the thing of its response
    Given an order slot o1
    And a line form l1
    And the line form l1 has the order slot o1
    When the person composes the line form l1
    Then the order slot o1 has the construct c1
    And the specification service returns the requirement r1
    And the requirement r1 uses the construct c1

  @r36
  Scenario: A second condition with a condition member slot and no value slot is composed to a condition whose thing holds another
    Given a second condition slot s1
    And a line form l1
    And the line form l1 has the second condition slot s1
    And a condition member slot c1
    And the second condition slot s1 has the condition member slot c1
    And the second condition slot s1 has no value slot
    When the person composes the line form l1
    Then the specification service returns the requirement r1
    And the requirement r1 uses `holds-relation`

  @r37
  Scenario: A response slot that names a thing is listed with its order slot, narrowed to what its thing admits
    Given a response slot r1
    And a line form l1
    And the line form l1 has the response slot r1
    And a model object m1
    And the response slot r1 holds the model object m1
    And an order slot o1
    And the response slot r1 has the order slot o1
    And an element e1
    And the model object m1 admits the element e1
    And an element e2
    And the model object m1 admits the element e2
    And an element e3
    And the model object m1 does not admit the element e3
    When the person lists the form slots of the line form l1
    Then the specification service returns the order slot o1
    And the specification service returns the element e1
    And the specification service returns the element e2
    And the specification service does not return the element e3

  @r38
  Scenario: A condition slot is listed with its comparison slot, narrowed to what its thing admits
    Given a condition slot c1
    And a line form l1
    And the line form l1 has the condition slot c1
    And a model object m1
    And the condition slot c1 holds the model object m1
    And a comparison slot c2
    And the condition slot c1 has the comparison slot c2
    And an element e1
    And the model object m1 admits the element e1
    And an element e2
    And the model object m1 admits the element e2
    And an element e3
    And the model object m1 does not admit the element e3
    When the person lists the form slots of the line form l1
    Then the specification service returns the comparison slot c2
    And the specification service returns the element e1
    And the specification service returns the element e2
    And the specification service does not return the element e3

  @r39
  Scenario: A condition container slot that holds a model object is listed with its determiner slot
    Given a condition container slot c1
    And a line form l1
    And the line form l1 has the condition container slot c1
    And a model object m1
    And the condition container slot c1 holds the model object m1
    And a determiner slot d1
    And the condition container slot c1 has the determiner slot d1
    When the person lists the form slots of the line form l1
    Then the specification service returns the determiner slot d1

  @r40
  Scenario: A line form with a condition member slot and no value slot is composed to a requirement whose condition's thing holds another
    Given a condition member slot c1
    And a line form l1
    And the line form l1 has the condition member slot c1
    And the line form l1 has no value slot
    When the person composes the line form l1
    Then the specification service returns the requirement r1
    And the requirement r1 uses `holds-relation`

  @r41
  Scenario: A line form with a condition container slot and no value slot is composed to a requirement whose condition's thing is in another
    Given a condition container slot c1
    And a line form l1
    And the line form l1 has the condition container slot c1
    And the line form l1 has no value slot
    When the person composes the line form l1
    Then the specification service returns the requirement r1
    And the requirement r1 uses `is-in`

  @r42
  Scenario: A second condition with a condition container slot and no value slot is composed to a condition whose thing is in another
    Given a second condition slot s1
    And a line form l1
    And the line form l1 has the second condition slot s1
    And a condition container slot c1
    And the second condition slot s1 has the condition container slot c1
    And the second condition slot s1 has no value slot
    When the person composes the line form l1
    Then the specification service returns the requirement r1
    And the requirement r1 uses `is-in`

  @r43
  Scenario: The determiner of a condition container slot is composed to the construct that says the container with it
    Given a condition container slot c1
    And a line form l1
    And the line form l1 has the condition container slot c1
    And a determiner slot d1
    And the condition container slot c1 has the determiner slot d1
    When the person composes the line form l1
    Then the determiner slot d1 has the construct c2
    And the specification service returns the requirement r1
    And the requirement r1 uses the construct c2

  @r44
  Scenario: A line form whose second object slot has a determiner slot is composed to a requirement that says the second object with the determiner
    Given a second object slot s1
    And a line form l1
    And the line form l1 has the second object slot s1
    And a determiner slot d1
    And the second object slot s1 has the determiner slot d1
    When the person composes the line form l1
    Then the determiner slot d1 has the construct c1
    And the specification service returns the requirement r1
    And the requirement r1 uses the construct c1

  @r45
  Scenario: A line form whose second object slot has a relative clause slot is composed to a requirement that says a relative clause on the second object
    Given a second object slot s1
    And a line form l1
    And the line form l1 has the second object slot s1
    And a relative clause slot r1
    And the second object slot s1 has the relative clause slot r1
    When the person composes the line form l1
    Then the relative clause slot r1 has the construct c1
    And the specification service returns the requirement r2
    And the requirement r2 uses the construct c1

  @r46
  Scenario: A second object slot is listed with its determiner slot and its relative clause slot, narrowed to what its thing admits
    Given a second object slot s1
    And a line form l1
    And the line form l1 has the second object slot s1
    And a model object m1
    And the second object slot s1 holds the model object m1
    And a determiner slot d1
    And the second object slot s1 has the determiner slot d1
    And a relative clause slot r1
    And the second object slot s1 has the relative clause slot r1
    And an element e1
    And the model object m1 admits the element e1
    And an element e2
    And the model object m1 admits the element e2
    And an element e3
    And the model object m1 does not admit the element e3
    When the person lists the form slots of the line form l1
    Then the specification service returns the determiner slot d1
    And the specification service returns the relative clause slot r1
    And the specification service returns the element e1
    And the specification service returns the element e2
    And the specification service does not return the element e3

  @r47
  Scenario: A line form whose trigger slot holds an intransitive verb is composed to a requirement whose actor acts with nothing after the verb
    Given a trigger slot t1
    And a line form l1
    And the line form l1 has the trigger slot t1
    And an intransitive verb i1
    And the trigger slot t1 holds the intransitive verb i1
    When the person composes the line form l1
    Then the specification service returns the requirement r1
    And the requirement r1 uses `intransitive`

  @r48
  Scenario: A thing a trigger slot holds narrows the trigger verb to the intransitive verbs it may act with, beside its operations
    Given a trigger slot t1
    And a line form l1
    And the line form l1 has the trigger slot t1
    And an element e1
    And the trigger slot t1 holds the element e1
    And an intransitive verb i1
    And the element e1 admits the intransitive verb i1
    And an intransitive verb i2
    And the element e1 admits the intransitive verb i2
    And an intransitive verb i3
    And the element e1 does not admit the intransitive verb i3
    When the person lists the form slots of the line form l1
    Then the specification service returns the intransitive verb i1
    And the specification service returns the intransitive verb i2
    And the specification service does not return the intransitive verb i3

  @r49
  Scenario: A line form whose response verb is refuse is refused, naming the refusal slot, so a refusal is composed through the refusal slot to an If line
    Given a response slot r1
    And a line form l1
    And the line form l1 has the response slot r1
    And a refusal verb r2
    And the response slot r1 holds the refusal verb r2
    When the person composes the line form l1
    Then the specification service refuses this request
    And the specification service names the refusal slot r3
    And the line form l1 has the refusal slot r3

  @r50
  Scenario: A line form with a setting and a response verb is refused, naming the second act slot as the way to add the act beside the setting
    Given a setting slot s1
    And a line form l1
    And the line form l1 has the setting slot s1
    And an element e1
    And the setting slot s1 holds the element e1
    And a response slot r1
    And the line form l1 has the response slot r1
    And a model operation m1
    And the response slot r1 holds the model operation m1
    When the person composes the line form l1
    Then the specification service refuses this request
    And the specification service names the second act slot s2
