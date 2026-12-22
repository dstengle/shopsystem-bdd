# generated from spec/capabilities/surfaces.md by features generate; do not edit
Feature: Surfaces
  Narrator: the person

  @r1
  Scenario: A surface with no fault passes its check
    Given a surface s1
    When the person checks the surface s1
    Then the surfaces service completes this request

  @r2
  Scenario: An object the domain model does not have is a fault
    Given a surface s1
    And the surface s1 exists
    And a domain model d1
    And the surface s1 has the domain model d1
    And the legibility of the domain model d1 is `readable`
    And a surface state s2
    And the surface s1 has the surface state s2
    And an object o1
    And the domain model d1 does not hold the object o1
    And the surface state s2 shows the object o1
    When the person checks the surface s1
    Then the surfaces service fails this check
    And the surfaces service names the object o1

  @r3
  Scenario: An attribute the domain model does not have is a fault
    Given a surface s1
    And the surface s1 exists
    And a domain model d1
    And the surface s1 has the domain model d1
    And the legibility of the domain model d1 is `readable`
    And a surface state s2
    And the surface s1 has the surface state s2
    And an attribute a1
    And the domain model d1 does not hold the attribute a1
    And the surface state s2 shows the attribute a1
    When the person checks the surface s1
    Then the surfaces service fails this check
    And the surfaces service names the attribute a1

  @r4
  Scenario: An operation the domain model does not have is a fault
    Given a surface s1
    And the surface s1 exists
    And a domain model d1
    And the surface s1 has the domain model d1
    And the legibility of the domain model d1 is `readable`
    And a surface state s2
    And the surface s1 has the surface state s2
    And an operation o1
    And the domain model d1 does not hold the operation o1
    And the surface state s2 offers the operation o1
    When the person checks the surface s1
    Then the surfaces service fails this check
    And the surfaces service names the operation o1

  @r5
  Scenario: A filled state left unsaid is a fault
    Given a surface s1
    And the surface s1 exists
    And a domain model d1
    And the surface s1 has the domain model d1
    And the legibility of the domain model d1 is `readable`
    And no surface state of the surface s1 whose kind is `filled` exists
    When the person checks the surface s1
    Then the surfaces service fails this check
    And the surfaces service names the surface state s2
    And the kind of the surface state s2 is `filled`

  @r6
  Scenario: An empty state left unsaid is a fault
    Given a surface s1
    And the surface s1 exists
    And a domain model d1
    And the surface s1 has the domain model d1
    And the legibility of the domain model d1 is `readable`
    And no surface state of the surface s1 whose kind is `empty` exists
    When the person checks the surface s1
    Then the surfaces service fails this check
    And the surfaces service names the surface state s2
    And the kind of the surface state s2 is `empty`

  @r8
  Scenario: A state said not to apply with no reason is a fault
    Given a surface s1
    And the surface s1 exists
    And a domain model d1
    And the surface s1 has the domain model d1
    And the legibility of the domain model d1 is `readable`
    And a surface state s2
    And the surface s1 has the surface state s2
    And the applicability of the surface state s2 is `not applicable`
    And the surface state s2 has no reason
    When the person checks the surface s1
    Then the surfaces service fails this check
    And the surfaces service names the surface state s2

  @r9
  Scenario: A surface that does not exist is not checked
    Given a surface s1
    And the surface s1 does not exist
    When the person checks the surface s1
    Then the surfaces service refuses this request
    And the surfaces service names the surface s1

  @r10
  Scenario: A surface whose domain model cannot be read is not checked
    Given a surface s1
    And the surface s1 exists
    And no domain model of the surface s1 whose legibility is `readable` exists
    When the person checks the surface s1
    Then the surfaces service refuses this request
    And the surfaces service names the bounded context b1
    And the surface s1 has the bounded context b1

  @r12
  Scenario: A refused state left unsaid for an operation that a state that applies offers is a fault
    Given a surface s1
    And the surface s1 exists
    And a domain model d1
    And the surface s1 has the domain model d1
    And the legibility of the domain model d1 is `readable`
    And a surface state s2
    And the surface s1 has the surface state s2
    And the applicability of the surface state s2 is `applicable`
    And an operation o1
    And the surface state s2 offers the operation o1
    And a refusal r1
    And the operation o1 has the refusal r1
    And no surface state concerns the operation o1
    When the person checks the surface s1
    Then the surfaces service fails this check
    And the surfaces service names the operation o1
    And the surfaces service names the surface state s3
    And the kind of the surface state s3 is `refused`

  @r13
  Scenario: A state said not to apply that offers an operation is a fault
    Given a surface s1
    And the surface s1 exists
    And a domain model d1
    And the surface s1 has the domain model d1
    And the legibility of the domain model d1 is `readable`
    And a surface state s2
    And the surface s1 has the surface state s2
    And the applicability of the surface state s2 is `not applicable`
    And an operation o1
    And the surface state s2 offers the operation o1
    When the person checks the surface s1
    Then the surfaces service fails this check
    And the surfaces service names the surface state s2
    And the surfaces service names the operation o1

  @r14
  Scenario: A state said not to apply that shows an object or an attribute is a fault (case 1)
    Given a surface s1
    And the surface s1 exists
    And a domain model d1
    And the surface s1 has the domain model d1
    And the legibility of the domain model d1 is `readable`
    And a surface state s2
    And the surface s1 has the surface state s2
    And the applicability of the surface state s2 is `not applicable`
    And an object o1
    And the surface state s2 shows the object o1
    And an object o2
    And the surface state s2 shows the object o2
    And an object o3
    And the surface state s2 shows the object o3
    And an object o4
    And the surface state s2 does not show the object o4
    And an attribute a1
    And the surface state s2 shows the attribute a1
    And an attribute a2
    And the surface state s2 shows the attribute a2
    And an attribute a3
    And the surface state s2 does not show the attribute a3
    When the person checks the surface s1
    Then the surfaces service fails this check
    And the surfaces service names the surface state s2
    And the surfaces service names the object o2
    And the surfaces service names the object o3
    And the surfaces service does not name the object o4
    And the surfaces service names the attribute a1
    And the surfaces service names the attribute a2
    And the surfaces service does not name the attribute a3

  @r14
  Scenario: A state said not to apply that shows an object or an attribute is a fault (case 2)
    Given a surface s1
    And the surface s1 exists
    And a domain model d1
    And the surface s1 has the domain model d1
    And the legibility of the domain model d1 is `readable`
    And a surface state s2
    And the surface s1 has the surface state s2
    And the applicability of the surface state s2 is `not applicable`
    And an attribute a1
    And the surface state s2 shows the attribute a1
    And an object o1
    And the surface state s2 shows the object o1
    And an object o2
    And the surface state s2 shows the object o2
    And an object o3
    And the surface state s2 does not show the object o3
    And an attribute a2
    And the surface state s2 shows the attribute a2
    And an attribute a3
    And the surface state s2 shows the attribute a3
    And an attribute a4
    And the surface state s2 does not show the attribute a4
    When the person checks the surface s1
    Then the surfaces service fails this check
    And the surfaces service names the surface state s2
    And the surfaces service names the object o1
    And the surfaces service names the object o2
    And the surfaces service does not name the object o3
    And the surfaces service names the attribute a2
    And the surfaces service names the attribute a3
    And the surfaces service does not name the attribute a4
