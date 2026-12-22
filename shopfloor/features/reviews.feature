# generated from spec/capabilities/reviews.md by features generate; do not edit
Feature: Reviews
  Narrator: the person

  @r2
  Scenario: A batch's change holds no kept change of a parked item
    Given an item i1
    And a batch b1
    And the batch b1 holds the item i1
    And the status of the item i1 is `needs-input`
    And a kept change k1
    And the kept change k1 cites the item i1
    When the person submits the batch b1
    Then the batches service keeps the proposed change p1
    And the batch b1 has the proposed change p1
    And the proposed change p1 does not hold the kept change k1

  @r5
  Scenario: A batch whose tasks are done is submitted for review
    Given a batch b1
    And the status of the batch b1 is `building`
    And a task t1
    And the batch b1 has the task t1
    And the status of the task t1 is `done`
    When the person submits the batch b1
    Then the batches service keeps the proposed change p1
    And the batch b1 has the proposed change p1
    And the batches service sets the status of the batch b1 to `in-review`

  @r6
  Scenario: A batch is submitted with its tests run by the batch's virtual environment
    Given a batch b1
    And the status of the batch b1 is `building`
    And a task t1
    And the batch b1 has the task t1
    And the status of the task t1 is `done`
    And a workspace w1
    And the batch b1 has the workspace w1
    And a virtual environment v1
    And the workspace w1 holds the virtual environment v1
    When the person submits the batch b1
    Then the batches service keeps the proposed change p1
    And the batch b1 has the proposed change p1
    And the batches service sets the status of the batch b1 to `in-review`

  @r7
  Scenario: A batch whose task branches touch one file without a conflict is submitted, merged in task order
    Given a batch b1
    And the status of the batch b1 is `building`
    And a task t1
    And the batch b1 has the task t1
    And the status of the task t1 is `done`
    And an item i1
    And the batch b1 holds the item i1
    And the status of the item i1 is `in-batch`
    And a kept change k1
    And a file f1
    And the kept change k1 touches the file f1
    And the kept change k1 cites the item i1
    And a kept change k2
    And the kept change k2 touches the file f1
    And an item i2
    And the batch b1 holds the item i2
    And the status of the item i2 is `in-batch`
    And the kept change k2 cites the item i2
    And no kept change conflicts with a kept change
    When the person submits the batch b1
    Then the batches service keeps the proposed change p1
    And the batch b1 has the proposed change p1
    And the proposed change p1 holds the kept change k2
    And the batches service sets the status of the batch b1 to `in-review`

  @r9
  Scenario: A batch awaiting its merge whose branch merged its base is submitted for review again
    Given a batch b1
    And the status of the batch b1 is `awaiting-merge`
    And a workspace w1
    And the batch b1 has the workspace w1
    And a base merge b2
    And the workspace w1 holds the base merge b2
    When the person submits the batch b1
    Then the batches service keeps the proposed change p1
    And the batch b1 has the proposed change p1
    And the batches service sets the status of the batch b1 to `in-review`

  @r11
  Scenario: A person's finding on a batch awaiting its merge reopens the batch
    Given a batch b1
    And the status of the batch b1 is `awaiting-merge`
    And a review finding r1
    When the person reopens the batch b1 with the review finding r1
    Then the batches service keeps the review r2
    And the batch b1 has the review r2
    And the review r2 holds the review finding r1
    And the batches service sets the status of the batch b1 to `building`

  @r12
  Scenario: A batch not awaiting its merge is not reopened
    Given a batch b1
    And the status of the batch b1 is not `awaiting-merge`
    And a review finding r1
    When the person reopens the batch b1 with the review finding r1
    Then the batches service refuses this request
    And the batches service names the batch b1

  @r14
  Scenario: A fix after a review of a scenario its item's change broke is accepted on submit
    Given a batch b1
    And the status of the batch b1 is `building`
    And a task t2
    And the batch b1 has the task t2
    And the status of the task t2 is `done`
    And a review r1
    And the batch b1 has the review r1
    And the review r1 exists
    And an item i1
    And the batch b1 holds the item i1
    And the status of the item i1 is `in-batch`
    And a scenario s1
    And the item i1 has the scenario s1
    And a workspace w1
    And the batch b1 has the workspace w1
    And the scenario s1 succeeds in the workspace w1
    And a task t1
    And the item i1 has the task t1
    And a workspace w2
    And the task t1 has the workspace w2
    And a kept change k1
    And the kept change k1 cites the item i1
    And the workspace w2 holds the kept change k1
    When the person submits the batch b1
    Then the batches service keeps the proposed change p1
    And the batch b1 has the proposed change p1
    And the batches service sets the status of the batch b1 to `in-review`

  @r15
  Scenario: A batch whose amended line its task built is submitted with the line built in the batch's workspace
    Given an item i1
    And a batch b1
    And the batch b1 holds the item i1
    And the status of the item i1 is `in-batch`
    And a task t2
    And the batch b1 has the task t2
    And the status of the task t2 is `done`
    And a task t1
    And the item i1 has the task t1
    And a workspace w1
    And the task t1 has the workspace w1
    And an amendment a1
    And the amendment a1 cites the item i1
    And the workspace w1 holds the amendment a1
    And a scenario s1
    And the item i1 has the scenario s1
    And a workspace w2
    And the batch b1 has the workspace w2
    And the scenario s1 succeeds in the workspace w2
    When the person submits the batch b1
    Then the batches service keeps the proposed change p1
    And the batch b1 has the proposed change p1
    And the batches service sets the status of the batch b1 to `in-review`

  @r17
  Scenario: A batch submitted holds no requirement of a parked item
    Given an item i1
    And a batch b1
    And the batch b1 holds the item i1
    And the status of the item i1 is `needs-input`
    And a requirement r1
    And the item i1 holds the requirement r1
    When the person submits the batch b1
    Then the batches service keeps the workspace w1
    And the batch b1 has the workspace w1
    And the workspace w1 does not hold the requirement r1

  @r18
  Scenario: A parked item's superseding decision is left out of the batch submitted
    Given an item i1
    And a batch b1
    And the batch b1 holds the item i1
    And the status of the item i1 is `needs-input`
    And a requirement r1
    And the item i1 holds the requirement r1
    And a requirement r2
    And a design-decision d1
    And the requirement r2 enforces the design-decision d1
    And a requirement id r3
    And the requirement r2 has the requirement id r3
    And the requirement r1 retires the requirement id r3
    And a design-decision d2
    And the design-decision d2 supersedes the design-decision d1
    When the person submits the batch b1
    Then the batches service keeps the workspace w1
    And the batch b1 has the workspace w1
    And the workspace w1 does not hold the design-decision d2

  @r19
  Scenario: A batch submitted with a parked and an in-batch item retiring ids of one decision keeps the decision superseded
    Given an item i1
    And a batch b1
    And the batch b1 holds the item i1
    And the status of the item i1 is `needs-input`
    And a requirement r1
    And the item i1 holds the requirement r1
    And a requirement r2
    And a design-decision d1
    And the requirement r2 enforces the design-decision d1
    And a requirement id r3
    And the requirement r2 has the requirement id r3
    And the requirement r1 retires the requirement id r3
    And an item i2
    And the batch b1 holds the item i2
    And the status of the item i2 is `in-batch`
    And a requirement r4
    And the item i2 holds the requirement r4
    And the requirement r4 retires the requirement id r3
    And a design-decision d2
    And a workspace w1
    When the person submits the batch b1
    Then the design-decision d2 supersedes the design-decision d1
    And the batches service keeps the workspace w1
    And the batch b1 has the workspace w1
    And the workspace w1 holds the design-decision d2

  @r20
  Scenario: A batch submitted keeps a change that cites its items, its specification rebuilt from the base with each in-batch item applied
    Given an item i1
    And a batch b1
    And the batch b1 holds the item i1
    And the status of the item i1 is `in-batch`
    When the person submits the batch b1
    Then the batches service keeps the proposed change p1
    And the batch b1 has the proposed change p1
    And the proposed change p1 cites the item i1
    And the batch b1 has the workspace w1
    And the batches service applies the item i1 to the specification s1
    And the workspace w1 has the specification s1

  @r21
  Scenario: A batch submitted again keeps a kept change of a task to a file the rebuild writes, its branch merged already too
    Given a batch b1
    And the status of the batch b1 is `building`
    And a task t1
    And the batch b1 has the task t1
    And the status of the task t1 is `done`
    And an item i1
    And the batch b1 holds the item i1
    And the status of the item i1 is `in-batch`
    And a kept change k1
    And an adapter contract a1
    And the kept change k1 touches the adapter contract a1
    And the kept change k1 cites the item i1
    And a proposed change p1
    And the batch b1 has the proposed change p1
    And the proposed change p1 holds the kept change k1
    When the person submits the batch b1
    Then the batches service keeps the proposed change p2
    And the batch b1 has the proposed change p2
    And the proposed change p2 holds the kept change k1

  @r22
  Scenario: A fix submitted again that conflicts with another item's change already in the batch is merged by that item's branch, which settled it
    Given a batch b1
    And the status of the batch b1 is `building`
    And a task t2
    And the batch b1 has the task t2
    And the status of the task t2 is `done`
    And an item i1
    And the status of the item i1 is `in-batch`
    And an item i2
    And the status of the item i2 is `in-batch`
    And a review r1
    And the batch b1 has the review r1
    And the review r1 exists
    And the batch b1 holds the item i1
    And a fix f1
    And the fix f1 cites the item i1
    And a proposed change p1
    And the batch b1 has the proposed change p1
    And a kept change k1
    And the kept change k1 conflicts with the fix f1
    And the proposed change p1 holds the kept change k1
    And the batch b1 holds the item i2
    And a task t1
    And the item i2 has the task t1
    And a workspace w1
    And the task t1 has the workspace w1
    And the workspace w1 holds the fix f1
    When the person submits the batch b1
    Then the batches service keeps the proposed change p2
    And the batch b1 has the proposed change p2
    And the proposed change p2 holds the fix f1
    And the batches service sets the status of the batch b1 to `in-review`

  @r23
  Scenario: A batch whose broken scenarios succeed alone when run again is submitted for review, naming them
    Given a batch b1
    And the status of the batch b1 is `building`
    And a task t1
    And the batch b1 has the task t1
    And the status of the task t1 is `done`
    And a workspace w1
    And the batch b1 has the workspace w1
    And a scenario s1
    And the scenario s1 breaks in the workspace w1
    And the scenario s1 succeeds alone in the workspace w1
    And a scenario s2
    And the scenario s2 succeeds alone in the workspace w1
    And a scenario s3
    And the scenario s3 succeeds alone in the workspace w1
    And a scenario s4
    And the scenario s4 does not succeed alone in the workspace w1
    When the person submits the batch b1
    Then the batches service keeps the proposed change p1
    And the batch b1 has the proposed change p1
    And the batches service sets the status of the batch b1 to `in-review`
    And the batches service names the scenario s2
    And the batches service names the scenario s3
    And the batches service does not name the scenario s4

  @r24
  Scenario: A batch with a task not done is not submitted, naming the task not done reason
    Given a task t1
    And a batch b1
    And the batch b1 has the task t1
    And the status of the task t1 is not `done`
    When the person submits the batch b1
    Then the batches service refuses this request
    And the batches service names the task t1
    And the batches service names `task not done`

  @r26
  Scenario: A batch whose task branches conflict is not submitted, naming the file, both items and the conflicting kept change reason
    Given an item i1
    And a batch b1
    And the batch b1 holds the item i1
    And the status of the item i1 is `in-batch`
    And a kept change k1
    And the kept change k1 cites the item i1
    And an item i2
    And the batch b1 holds the item i2
    And the status of the item i2 is `in-batch`
    And a kept change k2
    And the kept change k2 cites the item i2
    And the kept change k1 conflicts with the kept change k2
    And a file f1
    And the kept change k2 touches the file f1
    And an item i3
    And a kept change k3
    And the batch b1 holds the item i3
    And the kept change k3 conflicts with the kept change k2
    And the kept change k3 cites the item i3
    And an item i4
    And a kept change k4
    And the batch b1 holds the item i4
    And the kept change k4 conflicts with the kept change k2
    And the kept change k4 cites the item i4
    And an item i5
    And a kept change k5
    And the batch b1 holds the item i5
    And the kept change k5 conflicts with the kept change k2
    And the kept change k5 does not cite the item i5
    When the person submits the batch b1
    Then the batches service refuses this request
    And the batches service names the file f1
    And the batches service names the item i2
    And the batches service names the item i3
    And the batches service names the item i4
    And the batches service does not name the item i5
    And the batches service names `conflicting kept change`

  @r27
  Scenario: A batch awaiting its merge with no base merge is not submitted, naming the batch with no base merge reason
    Given a batch b1
    And the status of the batch b1 is `awaiting-merge`
    And a workspace w1
    And the batch b1 has the workspace w1
    And the workspace w1 holds no base merge
    When the person submits the batch b1
    Then the batches service refuses this request
    And the batches service names the batch b1
    And the batches service names `batch with no base merge`

  @r28
  Scenario: A batch with a kept change that cites no item in the batch is not submitted, naming the kept change citing no item reason
    Given a task t1
    And a batch b1
    And the batch b1 has the task t1
    And a workspace w1
    And the task t1 has the workspace w1
    And a kept change k1
    And the kept change k1 cites no item in the batch b1
    And the workspace w1 holds the kept change k1
    When the person submits the batch b1
    Then the batches service refuses this request
    And the batches service names the kept change k1
    And the batches service names `kept change citing no item`

  @r30
  Scenario: A submit whose scenario breaks alone too is refused, naming the scenario, its failure, each scenario that succeeded alone and the breaking scenario reason
    Given a batch b1
    And the status of the batch b1 is `building`
    And a task t1
    And the batch b1 has the task t1
    And the status of the task t1 is `done`
    And a workspace w1
    And the batch b1 has the workspace w1
    And a scenario s1
    And the scenario s1 breaks in the workspace w1
    And the scenario s1 does not succeed alone in the workspace w1
    And a scenario s2
    And the scenario s2 succeeds alone in the workspace w1
    And a scenario s3
    And the scenario s3 succeeds alone in the workspace w1
    And a scenario s4
    And the scenario s4 does not succeed alone in the workspace w1
    When the person submits the batch b1
    Then the batches service refuses this request
    And the batches service names the scenario s1
    And the batches service names the failure f1
    And the scenario s1 has the failure f1
    And the batches service names the scenario s2
    And the batches service names the scenario s3
    And the batches service does not name the scenario s4
    And the batches service names `breaking scenario`

  @r31
  Scenario: A batch whose broken scenarios in a parallel test run succeed alone when run again is submitted for review, naming them
    Given a batch b1
    And the status of the batch b1 is `building`
    And a task t2
    And the batch b1 has the task t2
    And the status of the task t2 is `done`
    And a test run t1
    And the batch b1 has the test run t1
    And the parallelism of the test run t1 is `parallel`
    And a workspace w1
    And the batch b1 has the workspace w1
    And a scenario s1
    And the scenario s1 breaks in the workspace w1
    And the scenario s1 succeeds alone in the workspace w1
    And a scenario s2
    And the scenario s2 succeeds alone in the workspace w1
    And a scenario s3
    And the scenario s3 succeeds alone in the workspace w1
    And a scenario s4
    And the scenario s4 does not succeed alone in the workspace w1
    When the person submits the batch b1
    Then the batches service keeps the proposed change p1
    And the batch b1 has the proposed change p1
    And the batches service sets the status of the batch b1 to `in-review`
    And the batches service names the scenario s2
    And the batches service names the scenario s3
    And the batches service does not name the scenario s4

  @r32
  Scenario: A submit whose scenario breaks alone too in a parallel test run is refused, naming the scenario, its failure alone, each scenario that succeeded alone and the breaking scenario reason
    Given a batch b1
    And the status of the batch b1 is `building`
    And a task t2
    And the batch b1 has the task t2
    And the status of the task t2 is `done`
    And a test run t1
    And the batch b1 has the test run t1
    And the parallelism of the test run t1 is `parallel`
    And a workspace w1
    And the batch b1 has the workspace w1
    And a scenario s1
    And the scenario s1 breaks in the workspace w1
    And the scenario s1 breaks alone in the workspace w1
    And a scenario s2
    And the scenario s2 succeeds alone in the workspace w1
    And a scenario s3
    And the scenario s3 succeeds alone in the workspace w1
    And a scenario s4
    And the scenario s4 does not succeed alone in the workspace w1
    When the person submits the batch b1
    Then the batches service refuses this request
    And the batches service names the scenario s1
    And the batches service names the failure f1
    And the scenario s1 has the failure f1
    And the batches service names the scenario s2
    And the batches service names the scenario s3
    And the batches service does not name the scenario s4
    And the batches service names `breaking scenario`

  @r33
  Scenario: A submit whose broken scenario neither succeeds nor breaks alone is refused, naming the scenario, its failure in the whole run and the breaking scenario reason
    Given a batch b1
    And the status of the batch b1 is `building`
    And a task t1
    And the batch b1 has the task t1
    And the status of the task t1 is `done`
    And a workspace w1
    And the batch b1 has the workspace w1
    And a scenario s1
    And the scenario s1 breaks in the workspace w1
    And the scenario s1 does not succeed alone in the workspace w1
    And the scenario s1 does not break alone in the workspace w1
    When the person submits the batch b1
    Then the batches service refuses this request
    And the batches service names the scenario s1
    And the batches service names the failure f1
    And the scenario s1 has the failure f1
    And the batches service names `breaking scenario`

  @r34
  Scenario: A batch submitted while its workspace holds an uncommitted change is put up for review with no uncommitted change in its proposed change
    Given a batch b1
    And the status of the batch b1 is `building`
    And a task t1
    And the batch b1 has the task t1
    And the status of the task t1 is `done`
    And a workspace w1
    And the batch b1 has the workspace w1
    And an uncommitted change u1
    And the workspace w1 holds the uncommitted change u1
    When the person submits the batch b1
    Then the batches service keeps the proposed change p1
    And the batch b1 has the proposed change p1
    And the proposed change p1 does not hold the uncommitted change u1
    And the batches service sets the status of the batch b1 to `in-review`

  @r37
  Scenario: A submit whose merged specification holds a violation is refused, naming the rule and the violation detail
    Given a batch b1
    And the status of the batch b1 is `building`
    And a task t1
    And the batch b1 has the task t1
    And the status of the task t1 is `done`
    And a workspace w1
    And the batch b1 has the workspace w1
    And a specification s1
    And the workspace w1 has the specification s1
    And a violation v1
    And a rule r1
    And the rule r1 has the violation v1
    And the specification s1 holds the violation v1
    When the person submits the batch b1
    Then the batches service refuses this request
    And the batches service names the rule r1
    And the batches service names the violation detail v2
    And the violation v1 has the violation detail v2

  @r38
  Scenario: A batch awaiting its merge is not reopened while another batch is being built
    Given a batch b1
    And the status of the batch b1 is `building`
    And a batch b2
    And the status of the batch b2 is `awaiting-merge`
    And a review finding r1
    When the person reopens the batch b2 with the review finding r1
    Then the batches service refuses this request
    And the batches service names the batch b3
    And the status of the batch b3 is `building`
    And the batches service names `batch being built`

  @r39
  Scenario: A submit whose merged specification has a requirement with no scenario is refused, naming the requirement and v_s3
    Given a batch b1
    And the status of the batch b1 is `building`
    And a task t1
    And the batch b1 has the task t1
    And the status of the task t1 is `done`
    And a workspace w1
    And the batch b1 has the workspace w1
    And a capability c1
    And the workspace w1 holds the capability c1
    And a requirement r1
    And the capability c1 has the requirement r1
    And the requirement r1 violates `v_s3`
    When the person submits the batch b1
    Then the batches service refuses this request
    And the batches service names the requirement r1
    And the batches service names `v_s3`

  @r40
  Scenario: A submit refused for a failed test run keeps each failed test with the first line of its error, the batch, the submit and the commit it ran on
    Given a test run t1
    And a batch b1
    And the batch b1 has the test run t1
    And a test t2
    And the test run t1 selects the test t2
    And the test t2 breaks
    And the driver submits the batch b1
    When the batches service refuses the request to submit the batch b1 with the `breaking scenario` reason
    Then the batches service keeps the test failure t3
    And the batch b1 has the test failure t3
    And the test failure t3 has the test t2
    And the batches service sets the batch operation of the test failure t3 to `submit`
    And the batches service keeps the error line e1
    And the test failure t3 has the error line e1
    And the batches service keeps the kept change k1
    And the test failure t3 has the kept change k1

  @r41
  Scenario: A submit done though a test of its test run failed, the test passing when run again alone, keeps the failed test the same way
    Given a test run t1
    And a batch b1
    And the batch b1 has the test run t1
    And a test t2
    And the test run t1 selects the test t2
    And the test t2 breaks
    And the driver submits the batch b1
    When the batches service completes the request to submit the batch b1
    Then the batches service keeps the test failure t3
    And the batch b1 has the test failure t3
    And the test failure t3 has the test t2
    And the batches service sets the batch operation of the test failure t3 to `submit`
    And the batches service keeps the error line e1
    And the test failure t3 has the error line e1
    And the batches service keeps the kept change k1
    And the test failure t3 has the kept change k1

  @r42
  Scenario: A later submit that passes keeps the failed tests of its batch
    Given a test failure t1
    And a batch b1
    And the batch b1 has the test failure t1
    And the driver submits the batch b1
    When the batches service completes the request to submit the batch b1
    Then the batches service keeps the test failure t1

  @r43
  Scenario: A batch submitted keeps, for its head, each test that passed in its test run
    Given a batch b1
    And the status of the batch b1 is `building`
    And a task t3
    And the batch b1 has the task t3
    And the status of the task t3 is `done`
    And a test run t1
    And the batch b1 has the test run t1
    And a test t2
    And the verdict of the test t2 is `passed`
    And the test run t1 selects the test t2
    When the person submits the batch b1
    Then the batch b1 has the head h1
    And the batches service keeps the check result c1
    And the check result c1 is for the head h1
    And the test t2 has the check result c1

  @r44
  Scenario: A batch submitted again holds no kept change of an item parked after an earlier submit merged it, the item's own branch kept
    Given an item i1
    And a batch b1
    And the batch b1 holds the item i1
    And the status of the item i1 is `needs-input`
    And a kept change k1
    And the kept change k1 cites the item i1
    And a task t1
    And the item i1 has the task t1
    And a workspace w1
    And the task t1 has the workspace w1
    And the workspace w1 holds the kept change k1
    And a workspace w2
    And the batch b1 has the workspace w2
    And the workspace w2 holds the kept change k1
    When the person submits the batch b1
    Then the batches service keeps the workspace w3
    And the batch b1 has the workspace w3
    And the workspace w3 does not hold the kept change k1
    And the batches service keeps the branch b2
    And the workspace w1 has the branch b2

  @r45
  Scenario: A batch submitted again keeps a changelog without the changelog entry of an item parked after an earlier submit
    Given an item i1
    And a batch b1
    And the batch b1 holds the item i1
    And the status of the item i1 is `needs-input`
    And a task t1
    And the item i1 has the task t1
    And a changelog entry c1
    And the task t1 has the changelog entry c1
    And a workspace w1
    And the batch b1 has the workspace w1
    And a changelog c2
    And the changelog c2 holds the changelog entry c1
    And the workspace w1 holds the changelog c2
    When the person submits the batch b1
    Then the batches service keeps the changelog c3
    And the changelog c3 does not hold the changelog entry c1

  @r46
  Scenario: A batch submitted again still holds the kept change of an in-batch item merged beside a parked one
    Given an item i1
    And a batch b1
    And the batch b1 holds the item i1
    And the status of the item i1 is `needs-input`
    And a kept change k1
    And the kept change k1 cites the item i1
    And a workspace w1
    And the batch b1 has the workspace w1
    And the workspace w1 holds the kept change k1
    And an item i2
    And the batch b1 holds the item i2
    And the status of the item i2 is `in-batch`
    And a kept change k2
    And the kept change k2 cites the item i2
    And the workspace w1 holds the kept change k2
    And no kept change conflicts with a kept change
    When the person submits the batch b1
    Then the batches service keeps the workspace w2
    And the batch b1 has the workspace w2
    And the workspace w2 holds the kept change k2

  @r47
  Scenario: A batch whose in-batch item's kept change needs a parked item's is not submitted, naming both items and the conflicting kept change reason
    Given an item i1
    And a batch b1
    And the batch b1 holds the item i1
    And the status of the item i1 is `in-batch`
    And a kept change k1
    And the kept change k1 cites the item i1
    And a workspace w1
    And the batch b1 has the workspace w1
    And the workspace w1 holds the kept change k1
    And a kept change k2
    And the workspace w1 holds the kept change k2
    And the kept change k1 conflicts with the kept change k2
    And an item i2
    And the batch b1 holds the item i2
    And the kept change k2 cites the item i2
    And the status of the item i2 is `needs-input`
    And an item i3
    And a kept change k3
    And the batch b1 holds the item i3
    And the kept change k3 conflicts with the kept change k2
    And the kept change k3 cites the item i3
    And an item i4
    And a kept change k4
    And the batch b1 holds the item i4
    And the kept change k4 conflicts with the kept change k2
    And the kept change k4 cites the item i4
    And an item i5
    And a kept change k5
    And the batch b1 holds the item i5
    And the kept change k5 conflicts with the kept change k2
    And the kept change k5 does not cite the item i5
    When the person submits the batch b1
    Then the batches service refuses this request
    And the batches service names the item i2
    And the batches service names the item i3
    And the batches service names the item i4
    And the batches service does not name the item i5
    And the batches service names `conflicting kept change`

  @r48
  Scenario: A batch whose change touches a file a context check of its shop watches is submitted with the tests of that context check run beside its own
    Given a batch b1
    And the status of the batch b1 is `building`
    And a task t1
    And the batch b1 has the task t1
    And the status of the task t1 is `done`
    And a settings file s2
    And a context folder c1
    And the context folder c1 holds the settings file s2
    And a shop file s1
    And the shop file s1 holds the context folder c1
    And a context check c2
    And the settings file s2 holds the context check c2
    And a workspace w1
    And the batch b1 has the workspace w1
    And a kept change k1
    And the workspace w1 holds the kept change k1
    And a file f1
    And the kept change k1 touches the file f1
    And the context check c2 watches the file f1
    And no test of the context check c2 breaks
    And a test t3
    And the context check c2 has the test t3
    And a test t4
    And the context check c2 has the test t4
    And a test t5
    And the context check c2 does not have the test t5
    When the person submits the batch b1
    Then the batches service keeps the test run t2
    And the batch b1 has the test run t2
    And the test run t2 selects the test t3
    And the test run t2 selects the test t4
    And the test run t2 does not select the test t5
    And the batches service keeps the proposed change p1
    And the batch b1 has the proposed change p1
    And the batches service sets the status of the batch b1 to `in-review`

  @r49
  Scenario: A batch whose change touches no file a context check watches is submitted with no test of the context check run
    Given a batch b1
    And the status of the batch b1 is `building`
    And a task t1
    And the batch b1 has the task t1
    And the status of the task t1 is `done`
    And a settings file s2
    And a context folder c1
    And the context folder c1 holds the settings file s2
    And a shop file s1
    And the shop file s1 holds the context folder c1
    And a context check c2
    And the settings file s2 holds the context check c2
    And the batch b1 has no workspace
    And a test run t2
    And a test t3
    And the batch b1 has the test run t2
    And the context check c2 has the test t3
    And the test run t2 selects the test t3
    When the person submits the batch b1
    Then the batches service does not keep the test run t2

  @r51
  Scenario: A batch whose broken tests of a context check succeed alone when run again is submitted for review, each kept as a test failure
    Given a batch b1
    And the status of the batch b1 is `building`
    And a task t2
    And the batch b1 has the task t2
    And the status of the task t2 is `done`
    And a settings file s2
    And a context folder c1
    And the context folder c1 holds the settings file s2
    And a shop file s1
    And the shop file s1 holds the context folder c1
    And a context check c2
    And the settings file s2 holds the context check c2
    And a workspace w1
    And the batch b1 has the workspace w1
    And a kept change k1
    And the workspace w1 holds the kept change k1
    And a file f1
    And the kept change k1 touches the file f1
    And the context check c2 watches the file f1
    And a test t1
    And the context check c2 has the test t1
    And the test t1 breaks
    And the test t1 succeeds alone in the workspace w1
    And no test of the context check c2 breaks alone in the workspace w1
    When the person submits the batch b1
    Then the batches service keeps the test failure t3
    And the batch b1 has the test failure t3
    And the test failure t3 has the test t1
    And the batches service keeps the proposed change p1
    And the batch b1 has the proposed change p1
    And the batches service sets the status of the batch b1 to `in-review`

  @r52
  Scenario: A submit whose change breaks a test of a context check that does not succeed alone either is refused, naming the context, the test and the breaking scenario reason
    Given a batch b1
    And the status of the batch b1 is `building`
    And a task t2
    And the batch b1 has the task t2
    And the status of the task t2 is `done`
    And a settings file s2
    And a context folder c1
    And the context folder c1 holds the settings file s2
    And a shop file s1
    And the shop file s1 holds the context folder c1
    And a context name c2
    And the context folder c1 has the context name c2
    And a context check c3
    And the settings file s2 holds the context check c3
    And a workspace w1
    And the batch b1 has the workspace w1
    And a kept change k1
    And the workspace w1 holds the kept change k1
    And a file f1
    And the kept change k1 touches the file f1
    And the context check c3 watches the file f1
    And a test t1
    And the context check c3 has the test t1
    And the test t1 breaks
    And the test t1 does not succeed alone in the workspace w1
    When the person submits the batch b1
    Then the batches service refuses this request
    And the batches service names the context name c2
    And the batches service names the test t1
    And the batches service names `breaking scenario`

  @r53
  Scenario: A batch submitted again after its base was merged into it has the tests of each context check that watches a file its change touches run
    Given a batch b1
    And the status of the batch b1 is `awaiting-merge`
    And a workspace w1
    And the batch b1 has the workspace w1
    And a base merge b2
    And the workspace w1 holds the base merge b2
    And a settings file s2
    And a context folder c1
    And the context folder c1 holds the settings file s2
    And a shop file s1
    And the shop file s1 holds the context folder c1
    And a context check c2
    And the settings file s2 holds the context check c2
    And a kept change k1
    And the workspace w1 holds the kept change k1
    And a file f1
    And the kept change k1 touches the file f1
    And the context check c2 watches the file f1
    And no test of the context check c2 breaks
    And a test t2
    And the context check c2 has the test t2
    And a test t3
    And the context check c2 has the test t3
    And a test t4
    And the context check c2 does not have the test t4
    When the person submits the batch b1
    Then the batches service keeps the test run t1
    And the batch b1 has the test run t1
    And the test run t1 selects the test t2
    And the test run t1 selects the test t3
    And the test run t1 does not select the test t4
    And the batches service keeps the proposed change p1
    And the batch b1 has the proposed change p1
    And the batches service sets the status of the batch b1 to `in-review`

  @r54
  Scenario: A batch submitted again after its base was merged into it is refused when a test of a context check breaks and does not succeed alone, naming the context, the test and the breaking scenario reason
    Given a batch b1
    And the status of the batch b1 is `awaiting-merge`
    And a workspace w1
    And the batch b1 has the workspace w1
    And a base merge b2
    And the workspace w1 holds the base merge b2
    And a settings file s2
    And a context folder c1
    And the context folder c1 holds the settings file s2
    And a shop file s1
    And the shop file s1 holds the context folder c1
    And a context name c2
    And the context folder c1 has the context name c2
    And a context check c3
    And the settings file s2 holds the context check c3
    And a kept change k1
    And the workspace w1 holds the kept change k1
    And a file f1
    And the kept change k1 touches the file f1
    And the context check c3 watches the file f1
    And a test t1
    And the context check c3 has the test t1
    And the test t1 breaks
    And the test t1 does not succeed alone in the workspace w1
    When the person submits the batch b1
    Then the batches service refuses this request
    And the batches service names the context name c2
    And the batches service names the test t1
    And the batches service names `breaking scenario`
