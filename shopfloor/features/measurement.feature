# generated from spec/capabilities/measurement.md by features generate; do not edit
Feature: Measurement
  Narrator: the person

  @r2
  Scenario: A batch measured keeps its review findings by grade
    Given a proposed change p1
    And a batch b1
    And the batch b1 has the proposed change p1
    And a review finding r1
    And the review finding r1 is on the proposed change p1
    And the grade of the review finding r1 is `Critical`
    And a review finding r2
    And the review finding r2 is on the proposed change p1
    And the grade of the review finding r2 is `Critical`
    And a review finding r3
    And the review finding r3 is on the proposed change p1
    And the grade of the review finding r3 is `Important`
    And a review finding r4
    And the review finding r4 is on the proposed change p1
    And the grade of the review finding r4 is `Important`
    And a review finding r5
    And the review finding r5 is on the proposed change p1
    And the grade of the review finding r5 is `Minor`
    And a review finding r6
    And the review finding r6 is on the proposed change p1
    And the grade of the review finding r6 is `Minor`
    When the person measures the batch b1
    Then the measurement service keeps the measurement m1
    And the batch b1 has the measurement m1
    And the measurement service returns the number of review findings on the proposed change p1 whose grade is `Critical`
    And the measurement service returns the number of review findings on the proposed change p1 whose grade is `Important`
    And the measurement service returns the number of review findings on the proposed change p1 whose grade is `Minor`

  @r3
  Scenario: A defect reported in a delivered item is kept for its batch
    Given an item i1
    And a batch b1
    And the batch b1 holds the item i1
    And the status of the item i1 is `delivered`
    And a defect d1
    When the person reports the defect d1 in the item i1
    Then the measurement service keeps the defect d2
    And the defect d2 is for the batch b1
    And the item i1 has the defect d2

  @r5
  Scenario: A measurement viewed gives the round trips of a stage row
    Given the measurement `m1` holds:
      """
      {"stages": [{"work-item": "cart-1", "stage": "research", "agent": "researcher", "session": "s-1", "turns": 14, "round_trips": 7}], "work_items": [], "totals": {"stages": 1, "sessions": 1, "turns": 14, "round_trips": 7}}
      """
    And a round trip r1
    And a stage row s1
    And the stage row s1 has the round trip r1
    And a measurement m1
    And the measurement m1 has the stage row s1
    And a total row t1
    And the measurement m1 has the total row t1
    And a round trip r2
    And the stage row s1 has the round trip r2
    And a round trip r3
    And the stage row s1 has the round trip r3
    And a stage row s2
    And the measurement m1 has the stage row s2
    And a stage row s3
    And the measurement m1 has the stage row s3
    And a stage row s4
    And the measurement m1 does not have the stage row s4
    When the person views the measurement m1
    Then the measurement service returns the number of round trips of the stage row s1
    And the measurement service returns the stage row s2
    And the measurement service returns the stage row s3
    And the measurement service does not return the stage row s4
    And the measurement service returns the total row t1

  @r6
  Scenario: A measurement viewed gives no round trip of a stage row that has none
    Given the measurement `m2` holds:
      """
      {"stages": [{"work-item": "cart-1", "stage": "research", "agent": "researcher", "session": "s-1", "turns": 14}], "work_items": [], "totals": {"stages": 1, "sessions": 1, "turns": 14}}
      """
    And a stage row s1
    And the stage row s1 has no round trip
    And a measurement m1
    And the measurement m1 has the stage row s1
    And a stage row s2
    And the measurement m1 has the stage row s2
    And a stage row s3
    And the measurement m1 has the stage row s3
    And a stage row s4
    And the measurement m1 does not have the stage row s4
    When the person views the measurement m1
    Then the measurement service returns the stage row s2
    And the measurement service returns the stage row s3
    And the measurement service does not return the stage row s4
    And the measurement service does not return a round trip

  @r7
  Scenario: A measurement viewed gives the tool uses, dispatches and compactions of a session row
    Given the measurement `m3` holds:
      """
      {"stages": [], "work_items": [], "totals": {"stages": 0, "sessions": 0}, "sessions": [{"session": "s-9", "started": null, "dispatched_by": null, "output_tokens": 9000, "new_input_tokens": 4000, "cache_read_tokens": 80000, "round_trips": 6, "tool_uses": {"Bash": 2}, "dispatched": ["s-11"], "compactions": 1}]}
      """
    And a session row s1
    And a measurement m1
    And the measurement m1 has the session row s1
    And a tool use t1
    And the session row s1 has the tool use t1
    And a tool use t2
    And the session row s1 has the tool use t2
    And a dispatch d1
    And the session row s1 has the dispatch d1
    And a dispatch d2
    And the session row s1 has the dispatch d2
    And a dispatch d3
    And the session row s1 does not have the dispatch d3
    And a compaction c1
    And the session row s1 has the compaction c1
    And a compaction c2
    And the session row s1 has the compaction c2
    When the person views the measurement m1
    Then the measurement service returns the number of tool uses of the session row s1
    And the measurement service returns the dispatch d1
    And the measurement service returns the dispatch d2
    And the measurement service does not return the dispatch d3
    And the measurement service returns the number of compactions of the session row s1

  @r9
  Scenario: A measurement compared gives its tool uses and compactions
    Given the measurement `m3` holds:
      """
      {"stages": [], "work_items": [], "totals": {"stages": 0, "sessions": 0}, "sessions": [{"session": "s-9", "started": null, "dispatched_by": null, "output_tokens": 9000, "new_input_tokens": 4000, "cache_read_tokens": 80000, "round_trips": 6, "tool_uses": {"Bash": 2}, "dispatched": ["s-11"], "compactions": 1}]}
      """
    And a session row s1
    And a measurement m1
    And the measurement m1 has the session row s1
    And a tool use t1
    And the measurement m1 holds the tool use t1
    And a tool use t2
    And the measurement m1 holds the tool use t2
    And a compaction c1
    And the measurement m1 holds the compaction c1
    And a compaction c2
    And the measurement m1 holds the compaction c2
    When the person compares the measurement m1
    Then the measurement service returns the number of tool uses in the measurement m1
    And the measurement service returns the number of compactions in the measurement m1

  @r10
  Scenario: A batch compared with another batch gives their measurements and a ratio
    Given a batch b1
    And a batch b2
    And a measurement m1
    And a measurement m2
    And a ratio r1
    When the person compares the batch b1 with the batch b2
    Then the measurement service returns the measurement m1
    And the measurement service returns the measurement m2
    And the measurement service returns the ratio r1

  @r11
  Scenario: A measurement compared with another measurement gives their total rows and a ratio
    Given the measurement `m1` holds:
      """
      {"stages": [{"work-item": "cart-1", "stage": "research", "agent": "researcher", "session": "s-1", "turns": 14, "round_trips": 7}], "work_items": [], "totals": {"stages": 1, "sessions": 1, "turns": 14, "round_trips": 7}}
      """
    And the measurement `m3` holds:
      """
      {"stages": [], "work_items": [], "totals": {"stages": 0, "sessions": 0}, "sessions": [{"session": "s-9", "started": null, "dispatched_by": null, "output_tokens": 9000, "new_input_tokens": 4000, "cache_read_tokens": 80000, "round_trips": 6, "tool_uses": {"Bash": 2}, "dispatched": ["s-11"], "compactions": 1}]}
      """
    And a measurement m1
    And a measurement m2
    And a total row t1
    And a total row t2
    And a ratio r1
    When the person compares the measurement m1 with the measurement m2
    Then the measurement service returns the total row t1
    And the measurement service returns the total row t2
    And the measurement service returns the ratio r1

  @r13
  Scenario: A batch's opening time is kept by phase
    Given a batch b1
    And the status of the batch b1 is `merged`
    And a wall time w1
    And the batch b1 has the wall time w1
    And a session time s1
    And the batch b1 has the session time s1
    And a token t1
    And the batch b1 has the token t1
    And a role r1
    And the batch b1 has the role r1
    And a role r2
    And the batch b1 has the role r2
    And a test run t2
    And the measurement m1 has the test run t2
    And a test run t3
    And the measurement m1 has the test run t3
    And an opening phase o2
    And the measurement m1 has the opening phase o2
    And an opening phase o3
    And the measurement m1 has the opening phase o3
    When the person measures the batch b1
    Then the measurement service keeps the measurement m1
    And the batch b1 has the measurement m1
    And the measurement service returns the wall time w1
    And the measurement service returns the session time s1
    And the measurement service returns the token t1
    And the measurement service returns the cost c1
    And the role r1 has the cost c1
    And the measurement service returns the cost c2
    And the role r2 has the cost c2
    And the measurement service returns the duration d1
    And the test run t2 has the duration d1
    And the measurement service returns the duration d2
    And the test run t3 has the duration d2
    And the measurement service returns the opening time o1
    And the measurement m1 has the opening time o1
    And the measurement service returns the duration d3
    And the opening phase o2 has the duration d3
    And the measurement service returns the duration d4
    And the opening phase o3 has the duration d4

  @r14
  Scenario: A batch measured gives the cost of its start-up and of each digression, and the wait from each review's end to its record
    Given a batch b1
    And a digression d1
    And the batch b1 has the digression d1
    And a digression d2
    And the batch b1 has the digression d2
    And a review wait r1
    And the measurement m1 has the review wait r1
    And a review wait r2
    And the measurement m1 has the review wait r2
    When the person measures the batch b1
    Then the measurement service keeps the measurement m1
    And the batch b1 has the measurement m1
    And the batch b1 has the start-up s1
    And the measurement service returns the cost c1
    And the start-up s1 has the cost c1
    And the measurement service returns the cost c2
    And the digression d1 has the cost c2
    And the measurement service returns the cost c3
    And the digression d2 has the cost c3
    And the measurement service returns the duration d3
    And the review wait r1 has the duration d3
    And the measurement service returns the duration d4
    And the review wait r2 has the duration d4

  @r15
  Scenario: A batch measured counts each dispatch whose description does not name the batch as a digression
    Given a dispatch description d2
    And a batch b1
    And the dispatch description d2 does not mention the batch b1
    And a dispatch d1
    And the dispatch d1 has the dispatch description d2
    And the batch b1 has the dispatch d1
    And a digression d3
    And the dispatch d1 has the digression d3
    When the person measures the batch b1
    Then the measurement service keeps the measurement m1
    And the batch b1 has the measurement m1
    And the measurement service returns the digression d3

  @r16
  Scenario: An operational review of the batches since a batch gives the trend of each cost, time and signal and names its outliers
    Given a batch b1
    And a role r1
    And the operational review o1 has the role r1
    And a role r2
    And the operational review o1 has the role r2
    And a role r3
    And the operational review o1 has the role r3
    And a role r4
    And the operational review o1 has the role r4
    And an agent type a3
    And the operational review o1 has the agent type a3
    And an agent type a5
    And the operational review o1 has the agent type a5
    And a test run t9
    And the operational review o1 has the test run t9
    And a test run t11
    And the operational review o1 has the test run t11
    And an opening phase o3
    And the operational review o1 has the opening phase o3
    And an opening phase o4
    And the operational review o1 has the opening phase o4
    And a tool run t16
    And the operational review o1 has the tool run t16
    And a tool run t18
    And the operational review o1 has the tool run t18
    And a signal s2
    And the operational review o1 has the signal s2
    And a signal s3
    And the operational review o1 has the signal s3
    And an outlier o5
    And the operational review o1 has the outlier o5
    And an outlier o6
    And the operational review o1 has the outlier o6
    And an outlier o7
    And the operational review o1 does not have the outlier o7
    When the person reviews the batches since the batch b1
    Then the measurement service keeps the operational review o1
    And the role r1 has the cost c1
    And the measurement service returns the trend t1
    And the cost c1 has the trend t1
    And the role r2 has the cost c2
    And the measurement service returns the trend t2
    And the cost c2 has the trend t2
    And the operational review o1 has the wall time w1
    And the measurement service returns the trend t3
    And the wall time w1 has the trend t3
    And the operational review o1 has the session time s1
    And the measurement service returns the trend t4
    And the session time s1 has the trend t4
    And the role r3 has the agent time a1
    And the measurement service returns the trend t5
    And the agent time a1 has the trend t5
    And the role r4 has the agent time a2
    And the measurement service returns the trend t6
    And the agent time a2 has the trend t6
    And the agent type a3 has the agent time a4
    And the measurement service returns the trend t7
    And the agent time a4 has the trend t7
    And the agent type a5 has the agent time a6
    And the measurement service returns the trend t8
    And the agent time a6 has the trend t8
    And the test run t9 has the duration d1
    And the measurement service returns the trend t10
    And the duration d1 has the trend t10
    And the test run t11 has the duration d2
    And the measurement service returns the trend t12
    And the duration d2 has the trend t12
    And the operational review o1 has the opening time o2
    And the measurement service returns the trend t13
    And the opening time o2 has the trend t13
    And the opening phase o3 has the duration d3
    And the measurement service returns the trend t14
    And the duration d3 has the trend t14
    And the opening phase o4 has the duration d4
    And the measurement service returns the trend t15
    And the duration d4 has the trend t15
    And the tool run t16 has the duration d5
    And the measurement service returns the trend t17
    And the duration d5 has the trend t17
    And the tool run t18 has the duration d6
    And the measurement service returns the trend t19
    And the duration d6 has the trend t19
    And the measurement service returns the trend t20
    And the signal s2 has the trend t20
    And the measurement service returns the trend t21
    And the signal s3 has the trend t21
    And the measurement service returns the outlier o5
    And the measurement service returns the outlier o6
    And the measurement service does not return the outlier o7

  @r17
  Scenario: A batch measured gives the agent model of each agent role it ran with
    Given an agent model a2
    And an agent role a1
    And the agent role a1 has the agent model a2
    And a settings file s1
    And the settings file s1 holds the agent role a1
    And a batch b1
    And an agent model a3
    And the agent role a1 has the agent model a3
    When the person measures the batch b1
    Then the measurement service keeps the measurement m1
    And the batch b1 has the measurement m1
    And the measurement service returns the agent model a3

  @r18
  Scenario: A batch measured counts a build of its run log as implementing
    Given a node run n1
    And the agent operation of the node run n1 is `build`
    And a run log r1
    And the run log r1 holds the node run n1
    And a batch b1
    And the batch b1 has the run log r1
    When the person measures the batch b1
    Then the measurement service keeps the measurement m1
    And the batch b1 has the measurement m1
    And the activity of the role r2 is `implementing`
    And the role r2 holds the node run n1
    And the measurement service keeps the node run n1
    And the measurement service returns the cost c1
    And the role r2 has the cost c1

  @r19
  Scenario: A batch measured counts a repair of its run log as implementing
    Given a node run n1
    And the agent operation of the node run n1 is `repair`
    And a run log r1
    And the run log r1 holds the node run n1
    And a batch b1
    And the batch b1 has the run log r1
    When the person measures the batch b1
    Then the measurement service keeps the measurement m1
    And the batch b1 has the measurement m1
    And the activity of the role r2 is `implementing`
    And the role r2 holds the node run n1
    And the measurement service keeps the node run n1
    And the measurement service returns the cost c1
    And the role r2 has the cost c1

  @r20
  Scenario: A batch measured counts a look at a failure of its run log as implementing
    Given a node run n1
    And the agent operation of the node run n1 is `look at`
    And a run log r1
    And the run log r1 holds the node run n1
    And a batch b1
    And the batch b1 has the run log r1
    When the person measures the batch b1
    Then the measurement service keeps the measurement m1
    And the batch b1 has the measurement m1
    And the activity of the role r2 is `implementing`
    And the role r2 holds the node run n1
    And the measurement service keeps the node run n1
    And the measurement service returns the cost c1
    And the role r2 has the cost c1

  @r21
  Scenario: A batch measured counts a correction of its run log as fixing
    Given a node run n1
    And the agent operation of the node run n1 is `correct`
    And a run log r1
    And the run log r1 holds the node run n1
    And a batch b1
    And the batch b1 has the run log r1
    When the person measures the batch b1
    Then the measurement service keeps the measurement m1
    And the batch b1 has the measurement m1
    And the activity of the role r2 is `fixing`
    And the role r2 holds the node run n1
    And the measurement service keeps the node run n1
    And the measurement service returns the cost c1
    And the role r2 has the cost c1

  @r22
  Scenario: A batch measured counts a review of its run log as review
    Given a node run n1
    And the agent operation of the node run n1 is `review`
    And a run log r1
    And the run log r1 holds the node run n1
    And a batch b1
    And the batch b1 has the run log r1
    When the person measures the batch b1
    Then the measurement service keeps the measurement m1
    And the batch b1 has the measurement m1
    And the activity of the role r2 is `review`
    And the role r2 holds the node run n1
    And the measurement service keeps the node run n1
    And the measurement service returns the cost c1
    And the role r2 has the cost c1

  @r23
  Scenario: A batch measured counts no node run of its run log as a digression
    Given a node run n1
    And a run log r1
    And the run log r1 holds the node run n1
    And a batch b1
    And the batch b1 has the run log r1
    And a digression d1
    And the node run n1 has the digression d1
    When the person measures the batch b1
    Then the measurement service keeps the measurement m1
    And the batch b1 has the measurement m1
    And the measurement service does not return the digression d1

  @r25
  Scenario: A batch with no run log is measured as run by the workflow
    Given a batch b1
    And the batch b1 has no run log
    When the person measures the batch b1
    Then the measurement service keeps the measurement m1
    And the batch b1 has the measurement m1
    And the batch driver of the measurement m1 is `workflow`

  @r26
  Scenario: A batch with a run log is measured as run by the graph runner
    Given a run log r1
    And a batch b1
    And the batch b1 has the run log r1
    When the person measures the batch b1
    Then the measurement service keeps the measurement m1
    And the batch b1 has the measurement m1
    And the batch driver of the measurement m1 is `graph runner`

  @r27
  Scenario: The failed tests listed give each one's batch, test, first error line, operation and commit
    Given a test failure t1
    And a batch b1
    And the batch b1 has the test failure t1
    And a test t2
    And the test failure t1 has the test t2
    And an error line e1
    And the test failure t1 has the error line e1
    And a kept change k1
    And the test failure t1 has the kept change k1
    When the person lists the failures
    Then the measurement service returns the batch b1
    And the measurement service returns the test t2
    And the measurement service returns the error line e1
    And the measurement service returns the batch operation of the test failure t1
    And the measurement service returns the kept change k1

  @r28
  Scenario: A failed test that passed later on the same commit is listed as a failure that is no fault
    Given a test t2
    And a test failure t1
    And the test failure t1 has the test t2
    And a kept change k1
    And the test failure t1 has the kept change k1
    And the test t2 passes later on the kept change k1
    When the person lists the failures
    Then the later pass of the test failure t1 is `same commit`
    And the measurement service returns the test failure t1

  @r30
  Scenario: A failed test that has not passed since is listed so
    Given a test t2
    And a test failure t1
    And the test failure t1 has the test t2
    And the test t2 passes later on no kept change
    When the person lists the failures
    Then the later pass of the test failure t1 is `no commit`
    And the measurement service returns the test failure t1

  @r31
  Scenario: A failed test that passed later on another commit of the same content is listed as one that passed on the same commit
    Given a test t2
    And a test failure t1
    And the test failure t1 has the test t2
    And a kept change k1
    And the test failure t1 has the kept change k1
    And a kept change k2
    And the kept change k2 matches the kept change k1
    And the test t2 passes later on the kept change k2
    When the person lists the failures
    Then the later pass of the test failure t1 is `same commit`
    And the measurement service returns the test failure t1

  @r32
  Scenario: A failed test that passed later only on a commit of other content is listed so
    Given a test t2
    And a test failure t1
    And the test failure t1 has the test t2
    And a kept change k1
    And the test failure t1 has the kept change k1
    And the test t2 does not pass later on the kept change k1
    And no kept change matches the kept change k1
    And a kept change k2
    And the test t2 passes later on the kept change k2
    When the person lists the failures
    Then the later pass of the test failure t1 is `another commit`
    And the measurement service returns the test failure t1

  @r33
  Scenario: A failed test that a later run's report does not say passed, as one skipped, expected to fail or not listed, is listed as not passed since
    Given a test t2
    And a test failure t1
    And the test failure t1 has the test t2
    And the test t2 passes later on no kept change
    And a test run t3
    And the test run t3 selects the test t2
    And a test report t4
    And the test report t4 does not confirm the test t2
    And the test run t3 has the test report t4
    When the person lists the failures
    Then the later pass of the test failure t1 is `no commit`
    And the measurement service returns the test failure t1

  @r34
  Scenario: A failed test whose later run wrote no report is listed as not passed since
    Given a test t2
    And a test failure t1
    And the test failure t1 has the test t2
    And the test t2 passes later on no kept change
    And a test run t3
    And the test run t3 selects the test t2
    And the test run t3 has no test report
    When the person lists the failures
    Then the later pass of the test failure t1 is `no commit`
    And the measurement service returns the test failure t1

  @r35
  Scenario: A batch whose measured agent cost is within 5 percent of the cost its node runs give says no difference
    Given a cost difference c1
    And the cost difference c1 does not exceed `5`
    And a batch b1
    And the batch b1 has the cost difference c1
    When the person measures the batch b1
    Then the measurement service keeps the measurement m1
    And the batch b1 has the measurement m1
    And the measurement service does not return the cost difference c1

  @r36
  Scenario: A session of Claude Opus 5.6 is priced at the price of Claude Opus 5.6
    Given the model name `claude-opus-5-6` holds:
      """
      {"input": 4.0, "output": 20.0, "cache_read": 0.20}
      """
    And a price p1
    And a model name m1
    And the model name m1 has the price p1
    And a batch b1
    And the batch b1 has the model name m1
    When the person measures the batch b1
    Then the measurement service keeps the measurement m2
    And the batch b1 has the measurement m2
    And the measurement service returns the cost c1
    And the cost c1 is at the price p1

  @r37
  Scenario: A model name that is a priced one and a date after it is priced as that one
    Given the model name `claude-opus-5-6` holds:
      """
      {"input": 4.0, "output": 20.0, "cache_read": 0.20}
      """
    And the dated id `claude-opus-5-6-20261201` holds:
      """
      {}
      """
    And a dated id d1
    And a model name m1
    And the model name m1 has the dated id d1
    And a batch b1
    And the batch b1 has the dated id d1
    And the dated id d1 has no price
    And a price p1
    And the model name m1 has the price p1
    When the person measures the batch b1
    Then the measurement service keeps the measurement m2
    And the batch b1 has the measurement m2
    And the measurement service returns the cost c1
    And the cost c1 is at the price p1

  @r38
  Scenario: A further version of a priced model, with no price of its own, is said to be unpriced and not priced as that model
    Given the model name `claude-opus-5` holds:
      """
      {"input": 5.0, "output": 25.0, "cache_read": 0.50}
      """
    And the further version `claude-opus-5-9` holds:
      """
      {}
      """
    And a further version f1
    And a model name m1
    And the model name m1 has the further version f1
    And a batch b1
    And the batch b1 has the further version f1
    And the further version f1 has no price
    And a price p1
    And the model name m1 has the price p1
    When the person measures the batch b1
    Then the measurement service keeps the measurement m2
    And the batch b1 has the measurement m2
    And the pricing of the further version f1 is `unpriced`
    And the measurement service returns the further version f1

  @r39
  Scenario: A batch whose measured agent cost differs by over 5 percent from the cost its node runs give says both
    Given a cost difference c1
    And the cost difference c1 exceeds `5`
    And a batch b1
    And the batch b1 has the cost difference c1
    And an agent cost a1
    And the batch b1 has the agent cost a1
    And a node cost n1
    And the batch b1 has the node cost n1
    When the person measures the batch b1
    Then the measurement service keeps the measurement m1
    And the batch b1 has the measurement m1
    And the measurement service returns the cost difference c1
    And the measurement service returns the agent cost a1
    And the measurement service returns the node cost n1

  @r40
  Scenario: A batch measured gives no test run, opening time or opening phase of another bounded context's batch of the same number
    Given a test run t1
    And a batch b1
    And the batch b1 has the test run t1
    And an opening time o1
    And the batch b1 has the opening time o1
    And an opening phase o2
    And the batch b1 has the opening phase o2
    And a batch b2
    And the batch b1 shares a number with the batch b2
    And the status of the batch b2 is `merged`
    And a batch b3
    And an opening time o3
    And the batch b3 shares a number with the batch b2
    And the batch b3 has the opening time o3
    When the person measures the batch b2
    Then the measurement service keeps the measurement m1
    And the batch b2 has the measurement m1
    And the measurement service does not return the duration d1
    And the test run t1 has the duration d1
    And the measurement service does not return the duration d2
    And the opening phase o2 has the duration d2
    And the measurement service does not return the opening time o3
