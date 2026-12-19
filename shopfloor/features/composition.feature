# generated from spec/capabilities/composition.md by features generate; do not edit
Feature: Composition
  Narrator: the person

  @g1 @r1
  Scenario: A line form composed is returned as the language linearises its tree, with its logical form
    Given a line form l1
    When the person composes the line form l1
    Then the line form l1 has the tree t1
    And the specification service returns the requirement r1
    And the requirement r1 has the tree t1
    And the specification service returns the logical form l2
    And the requirement r1 has the logical form l2

  @g2 @r2
  Scenario: A line form with a condition slot is composed to a requirement with a precondition
    Given a condition slot c1
    And a line form l1
    And the line form l1 has the condition slot c1
    When the person composes the line form l1
    Then the specification service returns the requirement r1
    And the requirement r1 has the precondition p1

  @g3 @r3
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
