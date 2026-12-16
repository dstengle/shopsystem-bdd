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
    And the evaluations service returns the verdict v2
    And the quality q1 has the verdict v2
    And the evaluation e1 has the cost c1
    And the evaluations service returns the verdict v3
    And the cost c1 has the verdict v3
    And the evaluation e1 has the duration d1
    And the evaluations service returns the verdict v4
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
    Then the evaluations service sets the standing of the verdict v2 to `inconclusive`
    And the evaluations service sets the standing of the verdict v3 to `inconclusive`
    And the evaluations service does not set the standing of the verdict v4 to `inconclusive`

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
    Then the evaluations service sets the result of the attempt a1 to `not passed`
    And the evaluations service names the attempt a1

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
    Then the evaluations service names the attempt a1

  @g5 @r5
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
    Then the evaluations service sets the result of the attempt a1 to `not passed`

  @g6 @r6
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
    Then the evaluations service sets the result of the attempt a1 to `passed`

  @g7 @r7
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
    Then the evaluations service sets the result of the attempt a1 to `not passed`

  @g8 @r8
  Scenario: An evaluation run runs the batch of every attempt through the shop program
    Given an attempt a1
    And an evaluation e1
    And the evaluation e1 has the attempt a1
    And the attempt a1 exceeds no spend limit
    When the person runs the evaluation e1
    Then the shop program runs the batch b1
    And the attempt a1 has the batch b1

  @g9 @r9
  Scenario: The cost, tokens, session and duration of an attempt come from the node runs of its run log
    Given an attempt a1
    And an evaluation e1
    And the evaluation e1 has the attempt a1
    And a batch b1
    And the attempt a1 has the batch b1
    And a run log r1
    And the batch b1 has the run log r1
    And a node run n1
    And the run log r1 holds the node run n1
    And a cost c1
    And the node run n1 has the cost c1
    And a session s1
    And the node run n1 has the session s1
    And a duration d1
    And the node run n1 has the duration d1
    And a token t1
    And the node run n1 has the token t1
    When the person runs the evaluation e1
    Then the attempt a1 holds the cost c1
    And the evaluations service keeps the cost c1
    And the attempt a1 holds the token t1
    And the evaluations service keeps the token t1
    And the attempt a1 holds the session s1
    And the evaluations service keeps the session s1
    And the attempt a1 holds the duration d1
    And the evaluations service keeps the duration d1

  @g11 @r11
  Scenario: A run is refused where the shop program misses its toolchain, naming it
    Given an attempt a1
    And an evaluation e1
    And the evaluation e1 has the attempt a1
    And a toolchain t1
    And the attempt a1 has the toolchain t1
    And the presence of the toolchain t1 is `missing`
    When the person runs the evaluation e1
    Then the evaluations service refuses this request
    And the evaluations service names the toolchain t1

  @g12 @r12
  Scenario: A killed agent is counted at its whole budget
    Given an attempt a1
    And an evaluation e1
    And the evaluation e1 has the attempt a1
    And an agent process a2
    And the ending of the agent process a2 is `killed`
    And the attempt a1 has the agent process a2
    And a budget b1
    And the agent process a2 has the budget b1
    When the person runs the evaluation e1
    Then the attempt a1 holds the budget b1
    And the evaluations service keeps the budget b1

  @g13 @r13
  Scenario: An attempt that would pass the spend limit is not started
    Given an attempt a1
    And an evaluation e1
    And the evaluation e1 has the attempt a1
    And the attempt a1 has no try
    And a spend limit s1
    And the evaluation e1 has the spend limit s1
    And the attempt a1 exceeds the spend limit s1
    When the person runs the evaluation e1
    Then the evaluations service sets the state of the attempt a1 to `not run`

  @g14 @r14
  Scenario: An attempt whose provider failed once is run again
    Given an attempt a1
    And an evaluation e1
    And the evaluation e1 has the attempt a1
    And a try t1
    And the attempt a1 has the try t1
    And the provider of the try t1 is `failed`
    When the person runs the evaluation e1
    Then the shop program runs the batch b1
    And the attempt a1 has the batch b1

  @g15 @r15
  Scenario: An attempt whose provider failed twice is not run
    Given an attempt a1
    And an evaluation e1
    And the evaluation e1 has the attempt a1
    And a try t1
    And the provider of the try t1 is `failed`
    And the attempt a1 has the try t1
    And a try t2
    And the provider of the try t2 is `failed`
    And the attempt a1 has the try t2
    And no try of the attempt a1 whose provider is `answered` exists
    When the person runs the evaluation e1
    Then the evaluations service sets the state of the attempt a1 to `not run`

  @g16 @r16
  Scenario: A run that differs from the plan it began with is refused, naming what differs
    Given a plan p1
    And an evaluation e1
    And the evaluation e1 has the plan p1
    And a difference d1
    And the plan p1 has the difference d1
    When the person runs the evaluation e1
    Then the evaluations service refuses this request
    And the evaluations service names the difference d1

  @g17 @r17
  Scenario: An attempt past its time limit is broken
    Given a standard task s1
    And an evaluation e1
    And the evaluation e1 has the standard task s1
    And a time limit t1
    And the standard task s1 has the time limit t1
    And an attempt a1
    And the standard task s1 has the attempt a1
    And a try t2
    And the provider of the try t2 is `answered`
    And the attempt a1 has the try t2
    And the attempt a1 exceeds the time limit t1
    When the person runs the evaluation e1
    Then the evaluations service sets the state of the attempt a1 to `broken`

  @g18 @r18
  Scenario: An attempt that asks where no question is due fails
    Given a standard task s1
    And an evaluation e1
    And the evaluation e1 has the standard task s1
    And the standard task s1 calls for no question
    And an attempt a1
    And the standard task s1 has the attempt a1
    And a question q1
    And the attempt a1 has the question q1
    When the person runs the evaluation e1
    Then the evaluations service sets the result of the attempt a1 to `not passed`

  @g19 @r19
  Scenario: An attempt whose transcript reaches outside its checkout is broken, naming the transcript
    Given an attempt a1
    And an evaluation e1
    And the evaluation e1 has the attempt a1
    And a try t1
    And the provider of the try t1 is `answered`
    And the attempt a1 has the try t1
    And a transcript t2
    And the attempt a1 has the transcript t2
    And a checkout c1
    And the attempt a1 has the checkout c1
    And the transcript t2 escapes the checkout c1
    When the person runs the evaluation e1
    Then the evaluations service sets the state of the attempt a1 to `broken`
    And the evaluations service names the transcript t2

  @g20 @r20
  Scenario: An attempt that asks nothing where no question is due passes when it meets the hidden check
    Given a standard task s1
    And an evaluation e1
    And the evaluation e1 has the standard task s1
    And the standard task s1 calls for no question
    And an attempt a1
    And the standard task s1 has the attempt a1
    And the attempt a1 has no question
    And a hidden check h1
    And the standard task s1 has the hidden check h1
    And the attempt a1 meets the hidden check h1
    When the person runs the evaluation e1
    Then the evaluations service sets the result of the attempt a1 to `passed`

  @g21 @r21
  Scenario: An attempt of a task that calls for a question passes when it meets the hidden check
    Given a standard task s1
    And an evaluation e1
    And the evaluation e1 has the standard task s1
    And a question q1
    And the standard task s1 calls for the question q1
    And an attempt a1
    And the standard task s1 has the attempt a1
    And a hidden check h1
    And the standard task s1 has the hidden check h1
    And the attempt a1 meets the hidden check h1
    When the person runs the evaluation e1
    Then the evaluations service sets the result of the attempt a1 to `passed`

  @g22 @r22
  Scenario: An attempt that meets no hidden check fails
    Given an attempt a1
    And an evaluation e1
    And the evaluation e1 has the attempt a1
    And the attempt a1 meets no hidden check
    When the person runs the evaluation e1
    Then the evaluations service sets the result of the attempt a1 to `not passed`

  @g23 @r23
  Scenario: An agent of an attempt is started with its budget, its session, its checkout and its time limit
    Given a standard task s1
    And an evaluation e1
    And the evaluation e1 has the standard task s1
    And a time limit t1
    And the standard task s1 has the time limit t1
    And an attempt a1
    And the standard task s1 has the attempt a1
    And a checkout c1
    And the attempt a1 has the checkout c1
    And a budget b1
    And the attempt a1 holds the budget b1
    And a session s2
    And the attempt a1 holds the session s2
    And an agent process a2
    And the attempt a1 has the agent process a2
    When the shop program starts the agent process a2
    Then the agent process a2 holds the budget b1
    And the evaluations service keeps the budget b1
    And the agent process a2 holds the session s2
    And the evaluations service keeps the session s2
    And the agent process a2 holds the checkout c1
    And the evaluations service keeps the checkout c1
    And the agent process a2 holds the time limit t1
    And the evaluations service keeps the time limit t1

  @g24 @r24
  Scenario: An agent past its time limit is killed
    Given a standard task s1
    And an evaluation e1
    And the evaluation e1 has the standard task s1
    And a time limit t1
    And the standard task s1 has the time limit t1
    And an attempt a1
    And the standard task s1 has the attempt a1
    And an agent process a2
    And the attempt a1 has the agent process a2
    And the agent process a2 exceeds the time limit t1
    When the person runs the evaluation e1
    Then the evaluations service sets the ending of the agent process a2 to `killed`

  @g25 @r25
  Scenario: An attempt of a task with a graph node runs that node alone for its batch through the shop program
    Given a standard task s1
    And an evaluation e1
    And the evaluation e1 has the standard task s1
    And a graph node g1
    And the standard task s1 has the graph node g1
    And an attempt a1
    And the standard task s1 has the attempt a1
    And the attempt a1 exceeds no spend limit
    When the person runs the evaluation e1
    Then the shop program runs the graph node g1 for the batch b1
    And the attempt a1 has the batch b1

  @g26 @r26
  Scenario: The agent model and the agent effort of an attempt come from the node runs of its run log
    Given an attempt a1
    And an evaluation e1
    And the evaluation e1 has the attempt a1
    And a batch b1
    And the attempt a1 has the batch b1
    And a run log r1
    And the batch b1 has the run log r1
    And a node run n1
    And the run log r1 holds the node run n1
    And an agent model a2
    And the node run n1 has the agent model a2
    And an agent effort a3
    And the node run n1 has the agent effort a3
    When the person runs the evaluation e1
    Then the attempt a1 holds the agent model a2
    And the evaluations service keeps the agent model a2
    And the attempt a1 holds the agent effort a3
    And the evaluations service keeps the agent effort a3

  @g27 @r27
  Scenario: An attempt whose reply is not done and asks no question is broken
    Given an attempt a1
    And an evaluation e1
    And the evaluation e1 has the attempt a1
    And a try t1
    And the provider of the try t1 is `answered`
    And the attempt a1 has the try t1
    And a reply r1
    And the outcome of the reply r1 is not `done`
    And the attempt a1 has the reply r1
    And the attempt a1 has no question
    When the person runs the evaluation e1
    Then the evaluations service sets the state of the attempt a1 to `broken`

  @g28 @r28
  Scenario: A node task built with no question is finished by the shop program, its acceptance kept
    Given a standard task s1
    And an evaluation e1
    And the evaluation e1 has the standard task s1
    And the unit of the standard task s1 is `node`
    And an attempt a1
    And the standard task s1 has the attempt a1
    And a reply r1
    And the outcome of the reply r1 is `done`
    And the attempt a1 has the reply r1
    And the attempt a1 has no question
    When the person runs the evaluation e1
    Then the shop program finishes the batch b1
    And the attempt a1 has the batch b1

  @g29 @r29
  Scenario: The acceptance of the batch of an attempt is kept in the attempt
    Given an attempt a1
    And an evaluation e1
    And the evaluation e1 has the attempt a1
    And a batch b1
    And the attempt a1 has the batch b1
    And an acceptance a2
    And the batch b1 has the acceptance a2
    When the person runs the evaluation e1
    Then the attempt a1 holds the acceptance a2
    And the evaluations service keeps the acceptance a2
