# generated from spec/capabilities/evaluations.md by features generate; do not edit
Feature: Evaluations
  Narrator: the person

  @g1 @r1
  Scenario: A variation compared with its baseline gives a verdict of quality, cost and duration
    Given a variation v1
    And an evaluation e1
    And the evaluation e1 has the variation v1
    And a baseline b1
    And the evaluation e1 has the baseline b1
    When the person compares the variation v1 with the baseline b1
    Then the evaluation e1 has the quality q1
    And the measurement service returns the verdict v2
    And the quality q1 has the verdict v2
    And the evaluation e1 has the cost c1
    And the measurement service returns the verdict v3
    And the cost c1 has the verdict v3
    And the evaluation e1 has the duration d1
    And the measurement service returns the verdict v4
    And the duration d1 has the verdict v4

  @g2 @r2
  Scenario: Too few attempts of a standard task make every verdict inconclusive
    Given a standard task s1
    And an evaluation e1
    And the evaluation e1 has the standard task s1
    And an arm a1
    And the evaluation e1 holds the arm a1
    And an attempt a2
    And the standard task s1 has the attempt a2
    And the arm a1 has the attempt a2
    And an attempt a3
    And the standard task s1 has the attempt a3
    And the arm a1 has the attempt a3
    And an attempt a4
    And the standard task s1 has the attempt a4
    And the arm a1 has the attempt a4
    And an attempt a5
    And the standard task s1 has the attempt a5
    And the arm a1 has the attempt a5
    And a variation v1
    And the evaluation e1 has the variation v1
    And a baseline b1
    And the evaluation e1 has the baseline b1
    And a verdict v2
    And the evaluation e1 has the verdict v2
    And a verdict v3
    And the evaluation e1 has the verdict v3
    And a verdict v4
    And the evaluation e1 does not have the verdict v4
    When the person compares the variation v1 with the baseline b1
    Then the measurement service sets the standing of the verdict v2 to `inconclusive`
    And the measurement service sets the standing of the verdict v3 to `inconclusive`
    And the measurement service does not set the standing of the verdict v4 to `inconclusive`

  @g3 @r3
  Scenario: A broken attempt counts as not passed and is named
    Given an attempt a1
    And an evaluation e1
    And the evaluation e1 has the attempt a1
    And the state of the attempt a1 is `broken`
    And a variation v1
    And the evaluation e1 has the variation v1
    And a baseline b1
    And the evaluation e1 has the baseline b1
    When the person compares the variation v1 with the baseline b1
    Then the measurement service sets the result of the attempt a1 to `not passed`
    And the measurement service names the attempt a1

  @g4 @r4
  Scenario: An attempt not run is named
    Given an attempt a1
    And an evaluation e1
    And the evaluation e1 has the attempt a1
    And the state of the attempt a1 is `not run`
    And a variation v1
    And the evaluation e1 has the variation v1
    And a baseline b1
    And the evaluation e1 has the baseline b1
    When the person compares the variation v1 with the baseline b1
    Then the measurement service names the attempt a1

  @g6 @r6
  Scenario: A question asked where none is due is not a pass
    Given a standard task s1
    And an evaluation e1
    And the evaluation e1 has the standard task s1
    And the standard task s1 calls for no question
    And an attempt a1
    And the standard task s1 has the attempt a1
    And the state of the attempt a1 is `finished`
    And a question q1
    And the attempt a1 has the question q1
    And a variation v1
    And the evaluation e1 has the variation v1
    And a baseline b1
    And the evaluation e1 has the baseline b1
    When the person compares the variation v1 with the baseline b1
    Then the measurement service sets the result of the attempt a1 to `not passed`

  @g7 @r7
  Scenario: A question asked where one is due is a pass when the hidden check is met
    Given a standard task s1
    And an evaluation e1
    And the evaluation e1 has the standard task s1
    And a question q1
    And the standard task s1 calls for the question q1
    And an attempt a1
    And the standard task s1 has the attempt a1
    And the state of the attempt a1 is `finished`
    And a question q2
    And the attempt a1 has the question q2
    And a hidden check h1
    And the standard task s1 has the hidden check h1
    And the attempt a1 meets the hidden check h1
    And a variation v1
    And the evaluation e1 has the variation v1
    And a baseline b1
    And the evaluation e1 has the baseline b1
    When the person compares the variation v1 with the baseline b1
    Then the measurement service sets the result of the attempt a1 to `passed`

  @g8 @r8
  Scenario: A question asked where one is due is not a pass when the hidden check is not met
    Given a standard task s1
    And an evaluation e1
    And the evaluation e1 has the standard task s1
    And a question q1
    And the standard task s1 calls for the question q1
    And an attempt a1
    And the standard task s1 has the attempt a1
    And the state of the attempt a1 is `finished`
    And a question q2
    And the attempt a1 has the question q2
    And the attempt a1 meets no hidden check
    And a variation v1
    And the evaluation e1 has the variation v1
    And a baseline b1
    And the evaluation e1 has the baseline b1
    When the person compares the variation v1 with the baseline b1
    Then the measurement service sets the result of the attempt a1 to `not passed`
