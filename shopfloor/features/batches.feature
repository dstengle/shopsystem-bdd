# generated from spec/capabilities/batches.md by features generate; do not edit
Feature: Batches
  Narrator: the person

  @g52 @r52
  Scenario: A batch abandoned keeps no review folder
    Given a batch b1
    And a review folder r1
    And the batch b1 has the review folder r1
    When the person abandons the batch b1
    Then the batches service does not keep the review folder r1

  @g56 @r56
  Scenario: A batch resumed gives its plan and asks nothing
    Given a batch b1
    And the status of the batch b1 is `building`
    And a session s1
    And a batch plan b2
    And the batch b1 has the batch plan b2
    When the session s1 resumes the batch b1
    Then the batches service returns the batch plan b2
    And the batches service does not ask a question

  @g61 @r61
  Scenario: A task finishes while a parked item's scenario breaks
    Given an item i1
    And a batch b1
    And the batch b1 holds the item i1
    And the status of the item i1 is `in-batch`
    And a task t1
    And the item i1 has the task t1
    And the status of the task t1 is `running`
    And an item i2
    And the batch b1 holds the item i2
    And the status of the item i2 is `needs-input`
    And a scenario s1
    And the item i2 has the scenario s1
    And a workspace w1
    And the task t1 has the workspace w1
    And the scenario s1 breaks in the workspace w1
    And a session s2
    When the session s2 finishes the task t1
    Then the batches service sets the status of the task t1 to `done`

  @g62 @r62
  Scenario: A task finishes while another item's scenario succeeds
    Given an item i1
    And a batch b1
    And the batch b1 holds the item i1
    And the status of the item i1 is `in-batch`
    And a task t1
    And the item i1 has the task t1
    And the status of the task t1 is `running`
    And an item i2
    And the batch b1 holds the item i2
    And the status of the item i2 is `in-batch`
    And a scenario s1
    And the item i2 has the scenario s1
    And a workspace w1
    And the task t1 has the workspace w1
    And the scenario s1 succeeds in the workspace w1
    And a session s2
    When the session s2 finishes the task t1
    Then the batches service sets the status of the task t1 to `done`

  @g63 @r63
  Scenario: A batch monitored gives its items, tasks and their status
    Given an item i1
    And a batch b1
    And the batch b1 holds the item i1
    And a task t1
    And the batch b1 has the task t1
    When the person monitors the batch b1
    Then the batches service returns the item i1
    And the batches service returns the task t1
    And the batches service returns the status of the task t1

  @g70 @r70
  Scenario: A task finishes while a parked item's line is out of the batch
    Given an item i1
    And a batch b1
    And the batch b1 holds the item i1
    And the status of the item i1 is `in-batch`
    And a task t1
    And the item i1 has the task t1
    And the status of the task t1 is `running`
    And an item i2
    And the batch b1 holds the item i2
    And the status of the item i2 is `needs-input`
    And a workspace w1
    And the batch b1 has the workspace w1
    And a requirement r1
    And the workspace w1 does not hold the requirement r1
    And the item i2 has the requirement r1
    And a scenario s1
    And the item i2 has the scenario s1
    And a workspace w2
    And the task t1 has the workspace w2
    And the scenario s1 breaks in the workspace w2
    And a session s2
    When the session s2 finishes the task t1
    Then the batches service sets the status of the task t1 to `done`

  @g77 @r77
  Scenario: A task finishes with its tests run by the workspace's virtual environment
    Given a task t1
    And an item i1
    And the item i1 has the task t1
    And the status of the task t1 is `running`
    And a workspace w1
    And the task t1 has the workspace w1
    And a virtual environment v1
    And the workspace w1 holds the virtual environment v1
    And a scenario s1
    And the item i1 has the scenario s1
    And the scenario s1 succeeds in the workspace w1
    And a session s2
    When the session s2 finishes the task t1
    Then the batches service sets the status of the task t1 to `done`

  @g78 @r78
  Scenario: A task finishes while a scenario its change does not reach breaks
    Given a task t1
    And an item i1
    And the item i1 has the task t1
    And the status of the task t1 is `running`
    And a workspace w1
    And the task t1 has the workspace w1
    And a scenario s1
    And the scenario s1 breaks in the workspace w1
    And a capability c1
    And the scenario s1 has the capability c1
    And the item i1 holds no requirement id in the capability c1
    And no kept change in the workspace w1 touches a feature of the capability c1
    And a session s2
    When the session s2 finishes the task t1
    Then the batches service sets the status of the task t1 to `done`

  @g83 @r83
  Scenario: Amending an item that is not in a batch is refused
    Given an item i1
    And the status of the item i1 is not `in-batch`
    When the person amends the item i1
    Then the batches service refuses this request
    And the batches service names the item i1

  @g84 @r84
  Scenario: `work settings set` writes a setting in its own table
    Given a setting s1
    And a setting value s2
    When the person configures the setting s1 with the setting value s2
    Then the batches service keeps the settings file s3
    And the settings file s3 holds the setting s1
    And the settings file s3 conforms to the delivery settings form
    And the batches service completes this request

  @g85 @r85
  Scenario: `work settings set` refuses a setting the plugin does not read
    Given a setting s1
    And the setting s1 does not conform to the delivery settings form
    When the person configures the setting s1
    Then the batches service refuses this request
    And the batches service names the setting s1

  @g86 @r86
  Scenario: `work settings set` refuses a value of the wrong type
    Given a setting value s2
    And the setting value s2 does not conform to the delivery settings form
    And a setting s1
    When the person configures the setting s1 with the setting value s2
    Then the batches service refuses this request
    And the batches service names the setting value s2

  @g96 @r96
  Scenario: An in-batch item amended that does not meet the readiness bar is refused and nothing changes
    Given an item i1
    And a batch b1
    And the batch b1 holds the item i1
    And the status of the item i1 is `in-batch`
    And the item i1 does not meet this readiness bar
    When the person amends the item i1
    Then the batches service refuses this request
    And the batches service names the item i1
    # entailed: U17

  @g98 @r98
  Scenario: A batch opened keeps a brief that holds each batch rule of the settings file
    Given a batch rule b1
    And a settings file s1
    And the settings file s1 holds the batch rule b1
    And a batch b2
    When the person opens the batch b2
    Then the batches service keeps the batch brief b3
    And the batch brief b3 holds the batch rule b1

  @g99 @r99
  Scenario: A batch opened with no batch rule keeps a brief that holds none
    Given no settings file holds a batch rule
    And a batch b1
    And a batch rule b3
    When the person opens the batch b1
    Then the batches service keeps the batch brief b2
    And the batch brief b2 holds no batch rule

  @g100 @r100
  Scenario: Merging a batch's change delivers its items
    Given an item i1
    And a batch b1
    And the batch b1 holds the item i1
    And the status of the item i1 is `in-batch`
    And a proposed change p1
    And the batch b1 has the proposed change p1
    When the person merges the proposed change p1
    Then the batches service delivers the item i1
    And the batches service sets the status of the batch b1 to `merged`

  @g102 @r102
  Scenario: Every batch summary states its cost and timing
    Given a proposed change p1
    And a batch b1
    And the batch b1 has the proposed change p1
    And a batch summary b2
    And the batch b1 has the batch summary b2
    And a review folder r1
    And the batch b1 has the review folder r1
    When the person merges the proposed change p1
    Then the batches service does not keep the review folder r1
    And the batches service returns the batch summary b2

  @g104 @r104
  Scenario: Every batch brief holds the batch summary form
    Given a batch b1
    And a batch summary form b2
    And a batch brief b3
    When the person opens the batch b1
    Then the batches service keeps the batch brief b3
    And the batch brief b3 holds the batch summary form b2
    And the batches service returns the batch brief b3

  @g105 @r105
  Scenario: Merging a batch's change resolves the accepted context request of its item
    Given an item i1
    And a batch b1
    And the batch b1 holds the item i1
    And the status of the item i1 is `in-batch`
    And a request line r1
    And a context request c1
    And the context request c1 has the request line r1
    And the item i1 has the request line r1
    And the status of the context request c1 is `accepted`
    And a proposed change p1
    And the batch b1 has the proposed change p1
    When the person merges the proposed change p1
    Then the batches service resolves the context request c1

  @g110 @r110
  Scenario: An item a ready item depends on and that is not ready is not allocated
    Given an item i1
    And the status of the item i1 is not `ready`
    And the status of the item i1 is not `delivered`
    And a dependency d1
    And the dependency d1 is on the item i1
    And the dependency d1 exists
    And an item i2
    And the status of the item i2 is `ready`
    And the item i2 has the dependency d1
    And a batch b1
    When the person opens the batch b1
    Then the batches service does not allocate the item i2

  @g111 @r111
  Scenario: An item parked is suspended and the batch goes on
    Given an item i1
    And a batch b1
    And the batch b1 holds the item i1
    And the status of the item i1 is `in-batch`
    And a session s1
    When the session s1 parks the item i1
    Then the batches service suspends the item i1 with the question q1
    And the batches service does not set the status of the batch b1 to `abandoned`

  @g112 @r112
  Scenario: A batch abandoned restores its items
    Given a batch b1
    And the status of the batch b1 is `building`
    And an item i1
    And the batch b1 holds the item i1
    And the status of the item i1 is `in-batch`
    And an item i2
    And the batch b1 holds the item i2
    And the status of the item i2 is `in-batch`
    And an item i3
    And the batch b1 holds the item i3
    And the status of the item i3 is `shaped`
    When the person abandons the batch b1
    Then the batches service sets the status of the batch b1 to `abandoned`
    And the batches service restores the item i1
    And the batches service restores the item i2
    And the batches service does not restore the item i3

  @g125 @r125
  Scenario: An item amended with a review finding keeps a change for the finding, which its review accepts
    Given an item i1
    And a batch b1
    And the batch b1 holds the item i1
    And the status of the item i1 is `in-batch`
    And a review r1
    And the batch b1 has the review r1
    And a review finding r2
    And the review r1 holds the review finding r2
    When the person amends the item i1 with the review finding r2
    Then the batches service keeps the kept change k1
    And the kept change k1 is for the review finding r2

  @g131 @r131
  Scenario: A ready item whose change would take the batch past the review limit is not allocated, whether or not it meets the bar
    Given an item i1
    And the status of the item i1 is `ready`
    And the item i1 exceeds the review limit
    And a batch b1
    When the person opens the batch b1
    Then the batches service does not allocate the item i1

  @g135 @r135
  Scenario: A batch awaiting its merge tells the driver to stop
    Given a batch b1
    And the status of the batch b1 is `awaiting-merge`
    When the driver polls the batch b1
    Then the batches service returns the batch step b2
    And the instruction of the batch step b2 is `stop`

  @g141 @r141
  Scenario: A batch whose every task is done asks the driver to submit it
    Given a batch b1
    And the status of the batch b1 is `building`
    And a task t1
    And the batch b1 has the task t1
    And the status of the task t1 is `done`
    When the driver polls the batch b1
    Then the batches service returns the batch step b2
    And the instruction of the batch step b2 is `submit batch`

  @g143 @r143
  Scenario: A batch with a failed task of an in-batch item asks the driver to park the task's item
    Given a batch b1
    And the status of the batch b1 is `building`
    And an item i1
    And the batch b1 holds the item i1
    And a task t1
    And the item i1 has the task t1
    And the status of the task t1 is `failed`
    And the status of the item i1 is `in-batch`
    When the driver polls the batch b1
    Then the batches service returns the batch step b2
    And the instruction of the batch step b2 is `park item`
    And the batches service returns the task t1

  @g144 @r144
  Scenario: A batch with a built running task and no failed task asks the driver to finish the task
    Given a batch b1
    And the status of the batch b1 is `building`
    And an item i1
    And the batch b1 holds the item i1
    And a task t1
    And the item i1 has the task t1
    And the status of the task t1 is `running`
    And the status of the item i1 is `in-batch`
    And a workspace w1
    And the task t1 has the workspace w1
    And a kept change k1
    And the kept change k1 cites the item i1
    And the workspace w1 holds the kept change k1
    And no task of the batch b1 whose status is `failed` exists
    When the driver polls the batch b1
    Then the batches service returns the batch step b2
    And the instruction of the batch step b2 is `finish task`
    And the batches service returns the task t1

  @g147 @r147
  Scenario: A batch in review asks the driver to review its change with the review folder and its findings file
    Given a batch b1
    And the status of the batch b1 is `in-review`
    And a review folder r1
    And the batch b1 has the review folder r1
    When the driver polls the batch b1
    Then the batches service returns the batch step b2
    And the instruction of the batch step b2 is `review change`
    And the batches service returns the review folder r1
    And the batches service returns the findings file f1
    And the review folder r1 holds the findings file f1

  @g148 @r148
  Scenario: A batch with a finding to fix now that no kept change is for asks the driver to fix the finding
    Given a batch b1
    And the status of the batch b1 is `building`
    And a review r1
    And the batch b1 has the review r1
    And a review finding r2
    And the triage of the review finding r2 is `fix now`
    And the review r1 holds the review finding r2
    And no kept change is for the review finding r2
    When the driver polls the batch b1
    Then the batches service returns the batch step b2
    And the instruction of the batch step b2 is `fix finding`
    And the batches service returns the review finding r2

  @g150 @r150
  Scenario: A running task whose only kept change citing its item is an amendment asks the driver to build it
    Given a batch b1
    And the status of the batch b1 is `building`
    And an item i1
    And the batch b1 holds the item i1
    And a task t1
    And the item i1 has the task t1
    And the status of the task t1 is `running`
    And the status of the item i1 is `in-batch`
    And a workspace w1
    And the task t1 has the workspace w1
    And an amendment a1
    And the amendment a1 cites the item i1
    And the workspace w1 holds the amendment a1
    And a kept change k1
    And the kept change k1 cites the item i1
    And the workspace w1 holds the kept change k1
    And no task of the batch b1 whose status is `failed` exists
    And a batch brief b2
    And the batch b1 has the batch brief b2
    When the driver polls the batch b1
    Then the batches service returns the batch step b3
    And the instruction of the batch step b3 is `build task`
    And the batches service returns the task t1
    And the batches service returns the batch brief b2

  @g153 @r153
  Scenario: A batch with pending tasks and no failed or running task asks the driver to prepare every pending task
    Given a batch b1
    And the status of the batch b1 is `building`
    And an item i1
    And the batch b1 holds the item i1
    And a task t1
    And the item i1 has the task t1
    And the status of the task t1 is `pending`
    And a task t2
    And the item i1 has the task t2
    And the status of the task t2 is `pending`
    And no task of the batch b1 whose status is `failed` exists
    And no task of the batch b1 whose status is `running` exists
    And a task t3
    And the batch b1 has the task t3
    And the status of the task t3 is `pending`
    And a task t4
    And the batch b1 has the task t4
    And the status of the task t4 is `pending`
    And a task t5
    And the batch b1 has the task t5
    And the status of the task t5 is `done`
    When the driver polls the batch b1
    Then the batches service returns the batch step b2
    And the instruction of the batch step b2 is `prepare task`
    And the batches service returns the task t3
    And the batches service returns the task t4
    And the batches service does not return the task t5

  @g158 @r158
  Scenario: A batch whose task branches conflict is polled for the later item's task and the file
    Given a batch b1
    And the status of the batch b1 is `building`
    And a task t1
    And the batch b1 has the task t1
    And the status of the task t1 is `done`
    And an item i1
    And the batch b1 holds the item i1
    And a kept change k1
    And the kept change k1 cites the item i1
    And a file f1
    And the kept change k1 touches the file f1
    And a kept change k2
    And the kept change k1 conflicts with the kept change k2
    And a task t2
    And the item i1 has the task t2
    When the driver polls the batch b1
    Then the batches service returns the batch step b2
    And the instruction of the batch step b2 is `fix task`
    And the batches service returns the task t2
    And the batches service returns the file f1

  @g159 @r159
  Scenario: A batch with running tasks none of which is built asks the driver to build every running task with its brief
    Given a batch b1
    And the status of the batch b1 is `building`
    And an item i1
    And the batch b1 holds the item i1
    And a task t1
    And the item i1 has the task t1
    And the status of the task t1 is `running`
    And a task t2
    And the item i1 has the task t2
    And the status of the task t2 is `running`
    And no task of the batch b1 whose status is `failed` exists
    And no workspace of a task of the batch b1 holds a kept change that cites an item in the batch b1
    And a batch brief b2
    And the batch b1 has the batch brief b2
    And a task t3
    And the batch b1 has the task t3
    And the status of the task t3 is `running`
    And a task t4
    And the batch b1 has the task t4
    And the status of the task t4 is `running`
    And a task t5
    And the batch b1 has the task t5
    And the status of the task t5 is `pending`
    When the driver polls the batch b1
    Then the batches service returns the batch step b3
    And the instruction of the batch step b3 is `build task`
    And the batches service returns the task t3
    And the batches service returns the task t4
    And the batches service does not return the task t5
    And the batches service returns the batch brief b2

  @g161 @r161
  Scenario: A batch whose item's scenario breaks with no fix is polled for the item's task
    Given a batch b1
    And the status of the batch b1 is `building`
    And an item i1
    And the batch b1 holds the item i1
    And a task t1
    And the item i1 has the task t1
    And the status of the task t1 is `done`
    And a task t2
    And the batch b1 has the task t2
    And the status of the task t2 is `done`
    And a scenario s1
    And the item i1 has the scenario s1
    And a workspace w1
    And the batch b1 has the workspace w1
    And the scenario s1 breaks in the workspace w1
    And no fix exists
    When the driver polls the batch b1
    Then the batches service returns the batch step b2
    And the instruction of the batch step b2 is `fix task`
    And the batches service returns the task t1

  @g162 @r162
  Scenario: A batch whose other scenario breaks with no fix is polled to look at the failure
    Given a batch b1
    And the status of the batch b1 is `building`
    And a task t1
    And the batch b1 has the task t1
    And the status of the task t1 is `done`
    And a workspace w1
    And the batch b1 has the workspace w1
    And a scenario s1
    And the scenario s1 breaks in the workspace w1
    And no scenario of an item in the batch b1 breaks in the workspace w1
    And no fix exists
    When the driver polls the batch b1
    Then the batches service returns the batch step b2
    And the instruction of the batch step b2 is `look at failure`
    And the batches service returns the scenario s1

  @g163 @r163
  Scenario: A batch whose failure has a fix is polled for its submit
    Given a batch b1
    And the status of the batch b1 is `building`
    And a task t1
    And the batch b1 has the task t1
    And the status of the task t1 is `done`
    And a workspace w1
    And the batch b1 has the workspace w1
    And a scenario s1
    And the scenario s1 breaks in the workspace w1
    And a fix f1
    And the fix f1 exists
    When the driver polls the batch b1
    Then the batches service returns the batch step b2
    And the instruction of the batch step b2 is `submit batch`

  @g165 @r165
  Scenario: A building batch whose every item is parked is polled for its abandonment
    Given a batch b1
    And the status of the batch b1 is `building`
    And an item i1
    And the batch b1 holds the item i1
    And the status of the item i1 is `needs-input`
    When the driver polls the batch b1
    Then the batches service returns the batch step b2
    And the instruction of the batch step b2 is `abandon batch`

  @g168 @r168
  Scenario: An item whose port outcomes were unhandled before it is allocated at the opening
    Given an item i1
    And the status of the item i1 is `ready`
    And the item i1 meets this readiness bar
    And the item i1 has no dependency
    And the item i1 does not exceed the review limit
    And a port line p1
    And an operation o1
    And the port line p1 governs the operation o1
    And the item i1 holds the port line p1
    And a port line p2
    And the port line p2 governs the operation o1
    And the item i1 does not hold the port line p2
    And an operation outcome o2
    And the operation o1 has the operation outcome o2
    And no core line handles the operation outcome o2
    And no port line excludes the operation outcome o2
    And a batch b1
    When the person opens the batch b1
    Then the batches service allocates the item i1

  @g171 @r171
  Scenario: An in-batch item amended with no review finding given keeps a change for the review finding its batch holds open
    Given an item i1
    And a batch b1
    And the batch b1 holds the item i1
    And the status of the item i1 is `in-batch`
    And a review r1
    And the batch b1 has the review r1
    And a review finding r2
    And the review r1 holds the review finding r2
    When the person amends the item i1
    Then the batches service keeps the kept change k1
    And the kept change k1 is for the review finding r2

  @g173 @r173
  Scenario: A batch opened supersedes each accepted decision a laid line's retirement leaves unenforced
    Given an item i1
    And the status of the item i1 is `ready`
    And the item i1 meets this readiness bar
    And a requirement r1
    And the item i1 holds the requirement r1
    And a design-decision d1
    And the status of the design-decision d1 is `accepted`
    And a requirement r2
    And the requirement r2 enforces the design-decision d1
    And a requirement id r3
    And the requirement r2 has the requirement id r3
    And the requirement r1 retires the requirement id r3
    And a batch b1
    When the person opens the batch b1
    Then the batches service sets the status of the design-decision d1 to `superseded`
    And the batches service keeps the design-decision d2
    And the design-decision d2 supersedes the design-decision d1
    And the batches service names the design-decision d2

  @g177 @r177
  Scenario: A batch opened with two items retiring ids of one decision supersedes it by one decision every retiring line enforces
    Given an item i1
    And the status of the item i1 is `ready`
    And the item i1 meets this readiness bar
    And a requirement r1
    And the item i1 holds the requirement r1
    And a design-decision d1
    And the status of the design-decision d1 is `accepted`
    And a requirement r2
    And the requirement r2 enforces the design-decision d1
    And a requirement id r3
    And the requirement r2 has the requirement id r3
    And the requirement r1 retires the requirement id r3
    And a requirement r4
    And the requirement r4 enforces the design-decision d1
    And a requirement id r5
    And the requirement r4 has the requirement id r5
    And an item i2
    And the item i2 meets this readiness bar
    And a requirement r6
    And the item i2 holds the requirement r6
    And the requirement r6 retires the requirement id r5
    And a batch b1
    When the person opens the batch b1
    Then the batches service keeps the design-decision d2
    And the requirement r6 enforces the design-decision d2

  @g187 @r187
  Scenario: A ready item that no longer meets the readiness bar at opening is reopened naming each bar check it does not meet
    Given an item i1
    And the status of the item i1 is `ready`
    And the item i1 does not meet this readiness bar
    And the item i1 does not exceed the review limit
    And a batch b1
    And a bar check b2
    And the item i1 does not meet the bar check b2
    And a bar check b3
    And the item i1 does not meet the bar check b3
    When the person opens the batch b1
    Then the batches service reopens the item i1
    And the batches service names the bar check b2
    And the batches service names the bar check b3

  @g190 @r190
  Scenario: An item picked whose requirement id a capability holds keeps its pack term once renumbered
    Given an item i1
    And the status of the item i1 is `ready`
    And the item i1 meets this readiness bar
    And a term t1
    And a pack p1
    And the pack p1 has the term t1
    And the item i1 holds the term t1
    And a requirement id r1
    And the item i1 holds the requirement id r1
    And a capability c1
    And the capability c1 holds the requirement id r1
    And a batch b1
    When the person opens the batch b1
    Then the pack p1 has the term t1
    And the batches service keeps the pack p1

  @g191 @r191
  Scenario: An item picked whose requirement id a capability holds keeps its operation table once renumbered
    Given an item i1
    And the status of the item i1 is `ready`
    And the item i1 meets this readiness bar
    And an operation table o1
    And the item i1 holds the operation table o1
    And a requirement id r1
    And the item i1 holds the requirement id r1
    And a capability c1
    And the capability c1 holds the requirement id r1
    And a batch b1
    When the person opens the batch b1
    Then the batches service keeps the adapter contract a1
    And the adapter contract a1 holds the operation table o1

  @g194 @r194
  Scenario: An item allocated to a batch is applied to the specification of its task's workspace
    Given an item i1
    And the status of the item i1 is `ready`
    And the item i1 meets this readiness bar
    And the item i1 has no dependency
    And the item i1 does not exceed the review limit
    And a batch b1
    When the person opens the batch b1
    Then the batches service allocates the item i1
    And the batches service keeps the batch b2
    And the batch b2 holds the item i1
    And the batches service keeps the batch plan b3
    And the batch b2 has the batch plan b3
    And the item i1 has the task t1
    And the task t1 has the workspace w1
    And the batches service applies the item i1 to the specification s1
    And the workspace w1 has the specification s1

  @g195 @r195
  Scenario: A specification the specification service has applied an item to is validated with the item
    Given an item i1
    And a specification s1
    And the batches service applies the item i1 to the specification s1
    When the specification service completes the request to apply the item i1 to the specification s1
    Then the batches service validates the specification s1 with the item i1

  @g196 @r196
  Scenario: An item whose task's specification fails validation is reopened naming the rules it violates
    Given a task t1
    And an item i1
    And the item i1 has the task t1
    And a workspace w1
    And the task t1 has the workspace w1
    And a specification s1
    And the workspace w1 has the specification s1
    And the batches service validates the specification s1
    And a rule r2
    And a requirement r3
    And the item i1 has the requirement r3
    And the requirement r3 violates the rule r2
    And a rule r4
    And a requirement r5
    And the item i1 has the requirement r5
    And the requirement r5 violates the rule r4
    And a rule r6
    And a requirement r7
    And the item i1 has the requirement r7
    And the requirement r7 does not violate the rule r6
    When the specification service fails the request to validate the specification s1
    Then the batches service reopens the item i1
    And the batches service names the rule r2
    And the batches service names the rule r4
    And the batches service does not name the rule r6

  @g197 @r197
  Scenario: An item whose task's specification is validated is kept in a change that cites it
    Given a task t1
    And an item i1
    And the item i1 has the task t1
    And a workspace w1
    And the task t1 has the workspace w1
    And a specification s1
    And the workspace w1 has the specification s1
    And the batches service validates the specification s1
    When the specification service completes the request to validate the specification s1
    Then the batches service keeps the kept change k1
    And the kept change k1 cites the item i1

  @g198 @r198
  Scenario: An amended item is applied again to the specification of its task's workspace
    Given an item i1
    And a batch b1
    And the batch b1 holds the item i1
    And the status of the item i1 is `in-batch`
    And a task t1
    And the item i1 has the task t1
    And the status of the task t1 is `running`
    When the person amends the item i1
    Then the task t1 has the workspace w1
    And the batches service applies the item i1 to the specification s1
    And the workspace w1 has the specification s1

  @g199 @r199
  Scenario: An in-batch item amended has its features written by the generator its task's workspace holds
    Given an item i1
    And a batch b1
    And the batch b1 holds the item i1
    And the status of the item i1 is `in-batch`
    And a task t1
    And the item i1 has the task t1
    And the status of the task t1 is `running`
    And a requirement r1
    And the item i1 holds the requirement r1
    And a workspace w1
    And the task t1 has the workspace w1
    And a feature generator f1
    And the workspace w1 has the feature generator f1
    And a feature f2
    And a workspace w2
    When the person amends the item i1
    Then the feature generator f1 has the feature f2
    And the batches service keeps the workspace w2
    And the task t1 has the workspace w2
    And the workspace w2 holds the feature f2

  @g200 @r200
  Scenario: An in-batch item amended keeps a corpus of the corpus form in its task's workspace
    Given an item i1
    And a batch b1
    And the batch b1 holds the item i1
    And the status of the item i1 is `in-batch`
    And a task t1
    And the item i1 has the task t1
    And the status of the task t1 is `running`
    And a requirement r1
    And the item i1 holds the requirement r1
    And this corpus holds the requirement r1
    When the person amends the item i1
    Then the batches service keeps the corpus c1
    And the corpus c1 conforms to the corpus form
    And the batches service keeps the workspace w1
    And the task t1 has the workspace w1
    And the workspace w1 holds the corpus c1

  @g201 @r201
  Scenario: An in-batch item amended while its task's feature generator is unresponsive is refused, naming the generator
    Given an item i1
    And a batch b1
    And the batch b1 holds the item i1
    And the status of the item i1 is `in-batch`
    And a task t1
    And the item i1 has the task t1
    And the status of the task t1 is `running`
    And a workspace w1
    And the task t1 has the workspace w1
    And a feature generator f1
    And the workspace w1 has the feature generator f1
    And the responsiveness of the feature generator f1 is `unresponsive`
    When the person amends the item i1
    Then the batches service refuses this request
    And the batches service names the feature generator f1
    # entailed: U17

  @g202 @r202
  Scenario: A dependent item's task workspace holds the lines of the item it depends on
    Given an item i1
    And a batch b1
    And the batch b1 holds the item i1
    And the status of the item i1 is `in-batch`
    And a task t1
    And the item i1 has the task t1
    And a workspace w1
    And the task t1 has the workspace w1
    And a requirement r1
    And an item i2
    And the item i2 holds the requirement r1
    And a dependency d1
    And the dependency d1 is on the item i2
    And the item i1 has the dependency d1
    When the person opens the batch b1
    Then the workspace w1 holds the requirement r1
    And the batches service keeps the workspace w1

  @g203 @r203
  Scenario: An item reopened at opening reopens each item of the batch that depends on it
    Given an item i1
    And a batch b1
    And the batch b1 holds the item i1
    And an item i2
    And a dependency d1
    And the batch b1 holds the item i2
    And the dependency d1 is on the item i1
    And the item i2 has the dependency d1
    And an item i3
    And a dependency d2
    And the batch b1 holds the item i3
    And the dependency d2 is on the item i1
    And the item i3 has the dependency d2
    And an item i4
    And a dependency d3
    And the batch b1 holds the item i4
    And the dependency d3 is on the item i1
    And the item i4 does not have the dependency d3
    When the batches service reopens the item i1
    Then the batches service reopens the item i2
    And the batches service reopens the item i3
    And the batches service does not reopen the item i4

  @g204 @r204
  Scenario: An amended item is applied again to the task workspace of each item that depends on it
    Given an item i1
    And a batch b1
    And the batch b1 holds the item i1
    And the status of the item i1 is `in-batch`
    And a task t1
    And the item i1 has the task t1
    And the status of the task t1 is `running`
    And an item i2
    And the batch b1 holds the item i2
    And a dependency d1
    And the dependency d1 is on the item i2
    And the item i1 has the dependency d1
    When the person amends the item i2
    Then the task t1 has the workspace w1
    And the batches service applies the item i2 to the specification s1
    And the workspace w1 has the specification s1

  @g206 @r206
  Scenario: An item picked whose requirement id a capability holds keeps the term it moves once renumbered
    Given an item i1
    And the status of the item i1 is `ready`
    And the item i1 meets this readiness bar
    And a term t1
    And an element e1
    And the term t1 means the element e1
    And the item i1 moves the term t1
    And a module m1
    And the module m1 holds the element e1
    And a requirement id r1
    And the item i1 holds the requirement id r1
    And a capability c1
    And the capability c1 holds the requirement id r1
    And a batch b1
    When the person opens the batch b1
    Then the module m1 holds the term t1
    And the batches service keeps the module m1

  @g209 @r209
  Scenario: A task finishes with its tests run by the base checkout's `venv` virtual environment
    Given a task t1
    And an item i1
    And the item i1 has the task t1
    And the status of the task t1 is `running`
    And a scenario s1
    And the item i1 has the scenario s1
    And a workspace w1
    And the task t1 has the workspace w1
    And the scenario s1 succeeds in the workspace w1
    And the workspace w1 holds no virtual environment
    And this base checkout holds the `venv` virtual environment
    And this base checkout does not hold the `.venv` virtual environment
    And a session s2
    When the session s2 finishes the task t1
    Then the batches service sets the status of the task t1 to `done`

  @g211 @r211
  Scenario: A batch advanced with pending tasks only prepares them and asks the driver to build them
    Given a batch b1
    And the status of the batch b1 is `building`
    And an item i1
    And the batch b1 holds the item i1
    And a task t1
    And the item i1 has the task t1
    And the status of the task t1 is `pending`
    And a task t2
    And the item i1 has the task t2
    And the status of the task t2 is `pending`
    And no task of the batch b1 whose status is `failed` exists
    And no task of the batch b1 whose status is `running` exists
    And a batch brief b2
    And the batch b1 has the batch brief b2
    And a task t3
    And the batch b1 has the task t3
    And the status of the task t3 is `running`
    And a task t4
    And the batch b1 has the task t4
    And the status of the task t4 is `running`
    And a task t5
    And the batch b1 has the task t5
    And the status of the task t5 is `pending`
    When the driver advances the batch b1
    Then the batches service resumes the batch b1
    And the batches service returns the batch step b3
    And the instruction of the batch step b3 is `build task`
    And the batches service returns the task t3
    And the batches service returns the task t4
    And the batches service does not return the task t5
    And the batches service returns the batch brief b2

  @g212 @r212
  Scenario: A batch advanced with its last task built finishes it, submits the batch and asks for its review
    Given a batch b1
    And the status of the batch b1 is `building`
    And an item i1
    And the batch b1 holds the item i1
    And a task t1
    And the item i1 has the task t1
    And the status of the task t1 is `running`
    And a workspace w1
    And the task t1 has the workspace w1
    And a kept change k1
    And the kept change k1 cites the item i1
    And the workspace w1 holds the kept change k1
    And no scenario of the item i1 breaks in the workspace w1
    And a task t2
    And the batch b1 has the task t2
    And the status of the task t2 is `running`
    And no task of the batch b1 whose status is `pending` exists
    And no task of the batch b1 whose status is `failed` exists
    And no scenario breaks in a workspace of the batch b1
    When the driver advances the batch b1
    Then the batches service sets the status of the task t1 to `done`
    And the batches service submits the batch b1
    And the batches service returns the batch step b2
    And the instruction of the batch step b2 is `review change`

  @g213 @r213
  Scenario: A batch advanced whose built task's scenario breaks asks the driver to finish the task, naming the scenario
    Given a batch b1
    And the status of the batch b1 is `building`
    And an item i1
    And the batch b1 holds the item i1
    And a task t1
    And the item i1 has the task t1
    And the status of the task t1 is `running`
    And a workspace w1
    And the task t1 has the workspace w1
    And a kept change k1
    And the kept change k1 cites the item i1
    And the workspace w1 holds the kept change k1
    And a scenario s1
    And the item i1 has the scenario s1
    And the scenario s1 breaks in the workspace w1
    When the driver advances the batch b1
    Then the batches service returns the batch step b2
    And the instruction of the batch step b2 is `finish task`
    And the batches service returns the task t1
    And the batches service returns the scenario s1

  @g214 @r214
  Scenario: A batch advanced whose every task is done submits it, writes the review brief and asks for the review
    Given a batch b1
    And the status of the batch b1 is `building`
    And a task t1
    And the batch b1 has the task t1
    And the status of the task t1 is `done`
    And no scenario breaks in a workspace of the batch b1
    And a review brief r1
    And a review folder r2
    When the driver advances the batch b1
    Then the batches service submits the batch b1
    And the batches service keeps the review folder r2
    And the batch b1 has the review folder r2
    And the review folder r2 holds the review brief r1
    And the batches service returns the batch step b2
    And the instruction of the batch step b2 is `review change`
    And the batches service returns the review folder r2
    And the batches service returns the findings file f1
    And the review folder r2 holds the findings file f1

  @g215 @r215
  Scenario: A batch advanced whose item's scenario breaks in the batch asks the driver to fix the item's task
    Given a batch b1
    And the status of the batch b1 is `building`
    And an item i1
    And the batch b1 holds the item i1
    And a task t1
    And the item i1 has the task t1
    And the status of the task t1 is `done`
    And a task t2
    And the batch b1 has the task t2
    And the status of the task t2 is `done`
    And a scenario s1
    And the item i1 has the scenario s1
    And a workspace w1
    And the batch b1 has the workspace w1
    And the scenario s1 breaks in the workspace w1
    And no fix exists
    When the driver advances the batch b1
    Then the batches service returns the batch step b2
    And the instruction of the batch step b2 is `fix task`
    And the batches service returns the task t1

  @g218 @r218
  Scenario: A batch advanced in review with no reply yet writes the review brief and asks for the review
    Given a batch b1
    And the status of the batch b1 is `in-review`
    And no review folder of the batch b1 holds a findings file
    And a review brief r1
    And a review folder r2
    When the driver advances the batch b1
    Then the batches service keeps the review folder r2
    And the batch b1 has the review folder r2
    And the review folder r2 holds the review brief r1
    And the batches service returns the batch step b2
    And the instruction of the batch step b2 is `review change`
    And the batches service returns the review folder r2
    And the batches service returns the findings file f1
    And the review folder r2 holds the findings file f1

  @g219 @r219
  Scenario: A batch advanced in review with a reply to the brief for its head that holds a finding to fix now concludes the review and asks to fix the finding
    Given a batch b1
    And the status of the batch b1 is `in-review`
    And a proposed change p1
    And the batch b1 has the proposed change p1
    And a review finding r1
    And the review finding r1 is on the proposed change p1
    And the triage of the review finding r1 is `fix now`
    And a review folder r2
    And the batch b1 has the review folder r2
    And a head h1
    And the batch b1 has the head h1
    And a review brief r3
    And the review brief r3 is for the head h1
    And the review folder r2 holds the review brief r3
    And a reply r4
    And the reply r4 follows the review brief r3
    And a findings file f1
    And the findings file f1 holds the reply r4
    And the review folder r2 holds the findings file f1
    When the driver advances the batch b1
    Then the batches service concludes the review r5
    And the batch b1 has the review r5
    And the batches service returns the batch step b2
    And the instruction of the batch step b2 is `fix finding`
    And the batches service returns the review finding r1

  @g220 @r220
  Scenario: A batch advanced in review with a clean reply to the brief for its head concludes the review and tells the driver to stop
    Given a batch b1
    And the status of the batch b1 is `in-review`
    And a proposed change p1
    And the batch b1 has the proposed change p1
    And no review finding is on the proposed change p1
    And a review folder r1
    And the batch b1 has the review folder r1
    And a head h1
    And the batch b1 has the head h1
    And a review brief r2
    And the review brief r2 is for the head h1
    And the review folder r1 holds the review brief r2
    And a reply r3
    And the reply r3 follows the review brief r2
    And a findings file f1
    And the findings file f1 holds the reply r3
    And the review folder r1 holds the findings file f1
    When the driver advances the batch b1
    Then the batches service concludes the review r4
    And the batch b1 has the review r4
    And the batches service returns the batch step b2
    And the instruction of the batch step b2 is `stop`

  @g221 @r221
  Scenario: A batch advanced in review whose branch moved since its review brief writes a brief for its head and asks for the review
    Given a batch b1
    And the status of the batch b1 is `in-review`
    And a head h1
    And the batch b1 has the head h1
    And no review brief is for the head h1
    And a review brief r1
    And a review folder r2
    When the driver advances the batch b1
    Then the review brief r1 is for the head h1
    And the batches service keeps the review folder r2
    And the batch b1 has the review folder r2
    And the review folder r2 holds the review brief r1
    And the batches service returns the batch step b2
    And the instruction of the batch step b2 is `review change`
    And the batches service returns the review folder r2
    And the batches service returns the findings file f1
    And the review folder r2 holds the findings file f1

  @g222 @r222
  Scenario: A batch advanced in review whose brief for its head has no reply written after it asks for the review
    Given a batch b1
    And the status of the batch b1 is `in-review`
    And a review folder r1
    And the batch b1 has the review folder r1
    And a head h1
    And the batch b1 has the head h1
    And a review brief r2
    And the review brief r2 is for the head h1
    And the review folder r1 holds the review brief r2
    And no findings file in the review folder r1 holds a reply that follows the review brief r2
    When the driver advances the batch b1
    Then the batches service returns the batch step b2
    And the instruction of the batch step b2 is `review change`
    And the batches service returns the review folder r1
    And the batches service returns the findings file f1
    And the review folder r1 holds the findings file f1

  @g223 @r223
  Scenario: A layout file's shop directory holds the plan of an opened batch
    Given a shop directory s1
    And a layout file l1
    And the layout file l1 has the shop directory s1
    And a context folder c1
    And the context folder c1 holds the layout file l1
    And a batch b1
    When the person opens the batch b1
    Then the layout file l1 has the shop directory s2
    And the batches service keeps the batch plan b2
    And the shop directory s2 holds the batch plan b2

  @g224 @r224
  Scenario: A batch opened from a project folder keeps each task's workspace holding the project folder
    Given a session s1
    And a project folder p1
    And the session s1 works in the project folder p1
    And an item i1
    And the status of the item i1 is `ready`
    And the item i1 meets this readiness bar
    And the item i1 has no dependency
    And the item i1 does not exceed the review limit
    And a batch b1
    When the session s1 opens the batch b1
    Then the batches service allocates the item i1
    And the item i1 has the task t1
    And the batches service keeps the workspace w1
    And the task t1 has the workspace w1
    And the workspace w1 holds the project folder p1
    And the batches service applies the item i1 to the specification s2
    And the workspace w1 has the specification s2

  @g226 @r226
  Scenario: A batch in a project folder whose every task is done is submitted and its review brief written
    Given a session s1
    And a project folder p1
    And the session s1 works in the project folder p1
    And a batch b1
    And the status of the batch b1 is `building`
    And a task t1
    And the batch b1 has the task t1
    And the status of the task t1 is `done`
    And no scenario breaks in a workspace of the batch b1
    And a review brief r1
    And a review folder r2
    When the session s1 advances the batch b1
    Then the batches service submits the batch b1
    And the batches service keeps the review folder r2
    And the batch b1 has the review folder r2
    And the review folder r2 holds the review brief r1
    And the batches service returns the batch step b2
    And the instruction of the batch step b2 is `review change`
    And the batches service returns the review folder r2
    And the batches service returns the findings file f1
    And the review folder r2 holds the findings file f1

  @g227 @r227
  Scenario: A task in a project folder whose kept change touches a file of its chore finishes
    Given a session s1
    And a project folder p1
    And the session s1 works in the project folder p1
    And a task t1
    And an item i1
    And the item i1 has the task t1
    And the status of the task t1 is `running`
    And a chore c1
    And the item i1 holds the chore c1
    And a file f1
    And the chore c1 holds the file f1
    And a workspace w1
    And the task t1 has the workspace w1
    And a kept change k1
    And the workspace w1 holds the kept change k1
    And the kept change k1 touches the file f1
    And the chore c1 does not break in the workspace w1
    When the session s1 finishes the task t1
    Then the batches service sets the status of the task t1 to `done`

  @g229 @r229
  Scenario: A batch is not opened where no shared store exists to share its change
    Given no shared store exists
    And a batch b1
    When the person opens the batch b1
    Then the batches service refuses this request
    And the batches service names this shared store

  @g230 @r230
  Scenario: A batch is not opened while the issue host denies this repository's access
    Given the access of this issue host is `denied`
    And a batch b1
    When the person opens the batch b1
    Then the batches service refuses this request
    And the batches service names this issue host
    And the batches service names `issue host denying access`

  @g231 @r231
  Scenario: An item whose laid scenario neither succeeds nor breaks is allocated, naming the scenario
    Given an item i1
    And the status of the item i1 is `ready`
    And the item i1 meets this readiness bar
    And a scenario s1
    And the item i1 has the scenario s1
    And a requirement r1
    And the item i1 has the requirement r1
    And a requirement id r2
    And the requirement r1 has the requirement id r2
    And the scenario s1 refers to the requirement id r2
    And a workspace w1
    And a batch b1
    And the batch b1 has the workspace w1
    And the workspace w1 holds the requirement r1
    And the scenario s1 does not succeed in the workspace w1
    And the scenario s1 does not break in the workspace w1
    When the person opens the batch b1
    Then the batches service names the scenario s1

  @g235 @r235
  Scenario: A batch is not opened while the shared store does not answer
    Given the availability of this shared store is `unreachable`
    And a batch b1
    When the person opens the batch b1
    Then the batches service refuses this request
    And the batches service names this shared store
    And the batches service names `shared store unreachable`

  @g236 @r236
  Scenario: A task whose test run selects a few tests finishes with no test worker
    Given a task t1
    And an item i1
    And the item i1 has the task t1
    And the status of the task t1 is `running`
    And a scenario s1
    And the item i1 has the scenario s1
    And a workspace w1
    And the task t1 has the workspace w1
    And the scenario s1 succeeds in the workspace w1
    And a test run t2
    And the task t1 has the test run t2
    And a test t3
    And the test run t2 selects the test t3
    And a test t4
    And the test run t2 selects the test t4
    And a test t5
    And the test run t2 selects the test t5
    And a test t6
    And the test run t2 selects the test t6
    And a test t7
    And the test run t2 selects the test t7
    And a test t8
    And the test run t2 selects the test t8
    And a test t9
    And the test run t2 selects the test t9
    And a test t10
    And the test run t2 selects the test t10
    And a test t11
    And the test run t2 selects the test t11
    And a test t12
    And the test run t2 selects the test t12
    And a session s2
    When the session s2 finishes the task t1
    Then the batches service sets the status of the task t1 to `done`
    And the batches service keeps the test run t13
    And the task t1 has the test run t13
    And the parallelism of the test run t13 is `serial`

  @g237 @r237
  Scenario: A batch whose items hold a few requirements opens with no test worker
    Given an item i1
    And the status of the item i1 is `ready`
    And a requirement r1
    And the item i1 holds the requirement r1
    And the item i1 meets this readiness bar
    And a requirement r2
    And the item i1 holds the requirement r2
    And a requirement r3
    And the item i1 holds the requirement r3
    And a requirement r4
    And the item i1 holds the requirement r4
    And a requirement r5
    And the item i1 holds the requirement r5
    And a requirement r6
    And the item i1 holds the requirement r6
    And a requirement r7
    And the item i1 holds the requirement r7
    And a requirement r8
    And the item i1 holds the requirement r8
    And a requirement r9
    And the item i1 holds the requirement r9
    And a requirement r10
    And the item i1 holds the requirement r10
    And a batch b1
    When the person opens the batch b1
    Then the batches service keeps the test run t1
    And the batch b1 has the test run t1
    And the parallelism of the test run t1 is `serial`

  @g239 @r239
  Scenario: A task whose kept change adds a layout path to a Python file finishes where the context holds no layout rule
    Given a task t1
    And an item i1
    And the item i1 has the task t1
    And the status of the task t1 is `running`
    And a workspace w1
    And the task t1 has the workspace w1
    And a kept change k1
    And the workspace w1 holds the kept change k1
    And a Python file p1
    And the kept change k1 touches the Python file p1
    And a layout path l1
    And the Python file p1 adds the layout path l1
    And no settings file holds a layout rule
    And no scenario breaks in the workspace w1
    And a session s1
    When the session s1 finishes the task t1
    Then the batches service sets the status of the task t1 to `done`

  @g240 @r240
  Scenario: A review brief holds no code rule the context does not hold
    Given no settings file holds a review check
    And a review brief r1
    And a code rule c1
    And no settings file holds the code rule c1
    And the review brief r1 holds the code rule c1
    Then the batches service does not keep the review brief r1

  @g241 @r241
  Scenario: A batch opened takes a ready item of a started epic before a ready item in no epic
    Given an item i1
    And the status of the item i1 is `ready`
    And no epic holds the item i1
    And an epic e1
    And the status of the epic e1 is `started`
    And an item i2
    And the status of the item i2 is `ready`
    And the epic e1 holds the item i2
    And the item i2 meets this readiness bar
    And the item i2 has no dependency
    And the item i2 does not exceed the review limit
    And a batch b1
    And an item i3
    And no epic holds the item i3
    And an item i4
    And no epic holds the item i4
    When the person opens the batch b1
    Then the item i2 precedes the item i3
    And the item i2 precedes the item i4
    And the batches service allocates the item i2

  @g242 @r242
  Scenario: A batch opened takes a ready item of a started epic before a ready item of a draft epic
    Given an epic e1
    And the status of the epic e1 is `draft`
    And an item i1
    And the status of the item i1 is `ready`
    And the epic e1 holds the item i1
    And an epic e2
    And the status of the epic e2 is `started`
    And an item i2
    And the status of the item i2 is `ready`
    And the epic e2 holds the item i2
    And the item i2 meets this readiness bar
    And the item i2 has no dependency
    And the item i2 does not exceed the review limit
    And a batch b1
    And an item i3
    And an epic e3
    And the status of the epic e3 is `draft`
    And the epic e3 holds the item i3
    And an item i4
    And an epic e4
    And the status of the epic e4 is `draft`
    And the epic e4 holds the item i4
    And an item i5
    And an epic e5
    And the status of the epic e5 is `draft`
    And the epic e5 does not hold the item i5
    When the person opens the batch b1
    Then the item i2 precedes the item i3
    And the item i2 precedes the item i4
    And the item i2 does not precede the item i5
    And the batches service allocates the item i2

  @g243 @r243
  Scenario: A batch opened takes a ready item of a higher-ranked started epic first
    Given an epic e1
    And the status of the epic e1 is `started`
    And an item i1
    And the status of the item i1 is `ready`
    And the epic e1 holds the item i1
    And an epic e2
    And the status of the epic e2 is `started`
    And the rank of the epic e1 is `2`
    And the rank of the epic e2 is `1`
    And an item i2
    And the status of the item i2 is `ready`
    And the epic e2 holds the item i2
    And the item i2 meets this readiness bar
    And the item i2 has no dependency
    And the item i2 does not exceed the review limit
    And a batch b1
    And an item i3
    And an epic e3
    And the epic e2 outranks the epic e3
    And the epic e3 holds the item i3
    And an item i4
    And an epic e4
    And the epic e2 outranks the epic e4
    And the epic e4 holds the item i4
    And an item i5
    And an epic e5
    And the epic e2 outranks the epic e5
    And the epic e5 does not hold the item i5
    When the person opens the batch b1
    Then the item i2 precedes the item i3
    And the item i2 precedes the item i4
    And the item i2 does not precede the item i5
    And the batches service allocates the item i2

  @g244 @r244
  Scenario: A kept change that cites an item of the item id form finishes its task
    Given a batch b1
    And the status of the batch b1 is `building`
    And an item i1
    And the batch b1 holds the item i1
    And a task t1
    And the item i1 has the task t1
    And the status of the task t1 is `running`
    And the status of the item i1 is `in-batch`
    And an item id i2
    And the item i1 has the item id i2
    And the item id i2 conforms to the item id form
    And a workspace w1
    And the task t1 has the workspace w1
    And a kept change k1
    And the kept change k1 cites the item i1
    And the workspace w1 holds the kept change k1
    And no task of the batch b1 whose status is `failed` exists
    When the driver polls the batch b1
    Then the batches service returns the batch step b2
    And the instruction of the batch step b2 is `finish task`
    And the batches service returns the task t1

  @g245 @r245
  Scenario: The workspace name of an item's task holds the item id of the item, of either form
    Given an item i1
    And the status of the item i1 is `ready`
    And the item i1 meets this readiness bar
    And an item id i2
    And the item i1 has the item id i2
    And the item id i2 conforms to the item id form
    And a batch b1
    When the person opens the batch b1
    Then the workspace name w1 holds the item id i2
    And the workspace w2 has the workspace name w1
    And the batches service keeps the task t1
    And the item i1 has the task t1
    And the task t1 has the workspace w2

  @g246 @r246
  Scenario: A merged batch names no started epic it did not move
    Given a batch b1
    And the batch b1 exists
    And an epic e1
    And the status of the epic e1 is `started`
    And the epic e1 holds no item in the batch b1
    And a proposed change p1
    And the batch b1 has the proposed change p1
    When the person merges the proposed change p1
    Then the batches service does not return the epic e1

  @g247 @r247
  Scenario: A merged batch names each started epic it moved with the epic's items still to deliver, to read again
    Given an epic e1
    And the status of the epic e1 is `started`
    And an item i1
    And a batch b1
    And the batch b1 holds the item i1
    And the epic e1 holds the item i1
    And a proposed change p1
    And the batch b1 has the proposed change p1
    And an item i2
    And the epic e1 holds the item i2
    And the status of the item i2 is not `delivered`
    And an item i3
    And the epic e1 holds the item i3
    And the status of the item i3 is not `delivered`
    And an item i4
    And the status of the item i4 is not `delivered`
    And the epic e1 does not hold the item i4
    When the person merges the proposed change p1
    Then the batches service returns the epic e1
    And the batches service returns the item i2
    And the batches service returns the item i3
    And the batches service does not return the item i4

  @g248 @r248
  Scenario: A batch advanced to build its tasks names the agent model the settings give its implementer
    Given a batch b1
    And the status of the batch b1 is `building`
    And an item i1
    And the batch b1 holds the item i1
    And a task t1
    And the item i1 has the task t1
    And the status of the task t1 is `pending`
    And a task t2
    And the item i1 has the task t2
    And the status of the task t2 is `pending`
    And no task of the batch b1 whose status is `failed` exists
    And no task of the batch b1 whose status is `running` exists
    And an agent model a1
    And an implementer i2
    And the implementer i2 has the agent model a1
    And a settings file s1
    And the settings file s1 holds the implementer i2
    And a batch brief b2
    And the batch b1 has the batch brief b2
    And an agent model a2
    And the implementer i2 has the agent model a2
    And a task t3
    And the batch b1 has the task t3
    And the status of the task t3 is `running`
    And a task t4
    And the batch b1 has the task t4
    And the status of the task t4 is `running`
    And a task t5
    And the batch b1 has the task t5
    And the status of the task t5 is `pending`
    When the driver advances the batch b1
    Then the batches service resumes the batch b1
    And the batches service returns the batch step b3
    And the instruction of the batch step b3 is `build task`
    And the batches service returns the task t3
    And the batches service returns the task t4
    And the batches service does not return the task t5
    And the batches service returns the batch brief b2
    And the batches service returns the agent model a2

  @g249 @r249
  Scenario: A batch advanced to build its tasks with no implementer in the settings names opus
    Given a batch b1
    And the status of the batch b1 is `building`
    And an item i1
    And the batch b1 holds the item i1
    And a task t1
    And the item i1 has the task t1
    And the status of the task t1 is `pending`
    And a task t2
    And the item i1 has the task t2
    And the status of the task t2 is `pending`
    And no task of the batch b1 whose status is `failed` exists
    And no task of the batch b1 whose status is `running` exists
    And no settings file holds an implementer
    And a batch brief b2
    And the batch b1 has the batch brief b2
    And a task t3
    And the batch b1 has the task t3
    And the status of the task t3 is `running`
    And a task t4
    And the batch b1 has the task t4
    And the status of the task t4 is `running`
    And a task t5
    And the batch b1 has the task t5
    And the status of the task t5 is `pending`
    When the driver advances the batch b1
    Then the batches service resumes the batch b1
    And the batches service returns the batch step b3
    And the instruction of the batch step b3 is `build task`
    And the batches service returns the task t3
    And the batches service returns the task t4
    And the batches service does not return the task t5
    And the batches service returns the batch brief b2
    And the batches service returns the agent model a1
    And the variant of the agent model a1 is `opus`

  @g250 @r250
  Scenario: A batch advanced to fix a finding names the agent model the settings give its fixer
    Given a batch b1
    And the status of the batch b1 is `in-review`
    And a proposed change p1
    And the batch b1 has the proposed change p1
    And a review finding r1
    And the review finding r1 is on the proposed change p1
    And the triage of the review finding r1 is `fix now`
    And a review folder r2
    And the batch b1 has the review folder r2
    And a head h1
    And the batch b1 has the head h1
    And a review brief r3
    And the review brief r3 is for the head h1
    And the review folder r2 holds the review brief r3
    And a reply r4
    And the reply r4 follows the review brief r3
    And a findings file f1
    And the findings file f1 holds the reply r4
    And the review folder r2 holds the findings file f1
    And an agent model a1
    And a fixer f2
    And the fixer f2 has the agent model a1
    And a settings file s1
    And the settings file s1 holds the fixer f2
    And an agent model a2
    And the fixer f2 has the agent model a2
    When the driver advances the batch b1
    Then the batches service concludes the review r5
    And the batch b1 has the review r5
    And the batches service returns the batch step b2
    And the instruction of the batch step b2 is `fix finding`
    And the batches service returns the review finding r1
    And the batches service returns the agent model a2

  @g251 @r251
  Scenario: A batch advanced in review names the agent model the settings give its reviewer
    Given a batch b1
    And the status of the batch b1 is `in-review`
    And a review folder r1
    And the batch b1 has the review folder r1
    And a head h1
    And the batch b1 has the head h1
    And a review brief r2
    And the review brief r2 is for the head h1
    And the review folder r1 holds the review brief r2
    And no findings file in the review folder r1 holds a reply that follows the review brief r2
    And an agent model a1
    And a reviewer r3
    And the reviewer r3 has the agent model a1
    And a settings file s1
    And the settings file s1 holds the reviewer r3
    And an agent model a2
    And the reviewer r3 has the agent model a2
    When the driver advances the batch b1
    Then the batches service returns the batch step b2
    And the instruction of the batch step b2 is `review change`
    And the batches service returns the review folder r1
    And the batches service returns the findings file f1
    And the review folder r1 holds the findings file f1
    And the batches service returns the agent model a2

  @g252 @r252
  Scenario: A batch advanced to park an item names the agent model the settings give its judge
    Given a batch b1
    And the status of the batch b1 is `building`
    And an item i1
    And the batch b1 holds the item i1
    And a task t1
    And the item i1 has the task t1
    And the status of the task t1 is `failed`
    And the status of the item i1 is `in-batch`
    And an agent model a1
    And a judge j1
    And the judge j1 has the agent model a1
    And a settings file s1
    And the settings file s1 holds the judge j1
    And an agent model a2
    And the judge j1 has the agent model a2
    When the driver advances the batch b1
    Then the batches service returns the batch step b2
    And the instruction of the batch step b2 is `park item`
    And the batches service returns the task t1
    And the batches service returns the agent model a2

  @g253 @r253
  Scenario: A batch advanced with conflicting task branches asks the later item's task to merge the earlier branch, on the implementer's model
    Given a batch b1
    And the status of the batch b1 is `building`
    And a task t1
    And the batch b1 has the task t1
    And the status of the task t1 is `done`
    And an agent model a1
    And an implementer i1
    And the implementer i1 has the agent model a1
    And a settings file s1
    And the settings file s1 holds the implementer i1
    And an item i2
    And the batch b1 holds the item i2
    And a kept change k1
    And the kept change k1 cites the item i2
    And a file f1
    And the kept change k1 touches the file f1
    And a workspace w1
    And the batch b1 has the workspace w1
    And a kept change k2
    And the workspace w1 holds the kept change k2
    And the kept change k1 conflicts with the kept change k2
    And a task t2
    And the item i2 has the task t2
    And a branch b2
    And the workspace w1 has the branch b2
    And an agent model a2
    And the implementer i1 has the agent model a2
    When the driver advances the batch b1
    Then the batches service returns the batch step b3
    And the instruction of the batch step b3 is `fix task`
    And the batches service returns the task t2
    And the batches service returns the file f1
    And the batches service returns the branch b2
    And the batches service returns the agent model a2

  @g254 @r254
  Scenario: A batch advanced with conflicting task branches and no implementer set asks the later item's task to merge, on opus
    Given a batch b1
    And the status of the batch b1 is `building`
    And a task t1
    And the batch b1 has the task t1
    And the status of the task t1 is `done`
    And no settings file holds an implementer
    And an item i1
    And the batch b1 holds the item i1
    And a kept change k1
    And the kept change k1 cites the item i1
    And a file f1
    And the kept change k1 touches the file f1
    And a workspace w1
    And the batch b1 has the workspace w1
    And a kept change k2
    And the workspace w1 holds the kept change k2
    And the kept change k1 conflicts with the kept change k2
    And a task t2
    And the item i1 has the task t2
    And a branch b2
    And the workspace w1 has the branch b2
    When the driver advances the batch b1
    Then the batches service returns the batch step b3
    And the instruction of the batch step b3 is `fix task`
    And the batches service returns the task t2
    And the batches service returns the file f1
    And the batches service returns the branch b2
    And the batches service returns the agent model a1
    And the variant of the agent model a1 is `opus`

  @g255 @r255
  Scenario: A batch advanced with a task's commit that cites no item of the batch asks that task to amend it, on the implementer's model, before any submit
    Given a batch b1
    And the status of the batch b1 is `building`
    And a task t1
    And the status of the task t1 is `done`
    And the batch b1 has the task t1
    And a workspace w1
    And the task t1 has the workspace w1
    And a kept change k1
    And the kept change k1 cites no item in the batch b1
    And the workspace w1 holds the kept change k1
    And an agent model a1
    And an implementer i1
    And the implementer i1 has the agent model a1
    And a settings file s1
    And the settings file s1 holds the implementer i1
    And an agent model a2
    And the implementer i1 has the agent model a2
    When the driver advances the batch b1
    Then the batches service returns the batch step b2
    And the instruction of the batch step b2 is `fix task`
    And the batches service returns the task t1
    And the batches service returns the kept change k1
    And the batches service returns the agent model a2
    And the batches service does not submit the batch b1

  @g256 @r256
  Scenario: A batch advanced with a task's commit that cites no item of the batch and no implementer set asks that task to amend it, on opus, before any submit
    Given a batch b1
    And the status of the batch b1 is `building`
    And a task t1
    And the status of the task t1 is `done`
    And the batch b1 has the task t1
    And a workspace w1
    And the task t1 has the workspace w1
    And a kept change k1
    And the kept change k1 cites no item in the batch b1
    And the workspace w1 holds the kept change k1
    And no settings file holds an implementer
    When the driver advances the batch b1
    Then the batches service returns the batch step b2
    And the instruction of the batch step b2 is `fix task`
    And the batches service returns the task t1
    And the batches service returns the kept change k1
    And the batches service returns the agent model a1
    And the variant of the agent model a1 is `opus`
    And the batches service does not submit the batch b1

  @g261 @r261
  Scenario: A task repaired is finished again
    Given a task t1
    And the driver repairs the task t1
    When the implementers service completes the request to repair the task t1
    Then the driver finishes the task t1

  @g264 @r264
  Scenario: A task built is finished
    Given a task t1
    And the driver builds the task t1
    When the implementers service completes the request to build the task t1
    Then the driver finishes the task t1

  @g267 @r267
  Scenario: A proposed change reviewed has its review concluded
    Given a proposed change p1
    And the driver reviews the proposed change p1
    When the reviews service completes the request to review the proposed change p1 and returns a review r2
    Then the driver concludes the review r2

  @g269 @r269
  Scenario: A batch whose finding is corrected is submitted again
    Given a review finding r2
    And the driver corrects the review finding r2
    And a proposed change p1
    And a batch b1
    And the batch b1 has the proposed change p1
    And the review finding r2 is on the proposed change p1
    When the implementers service completes the request to correct the review finding r2
    Then the driver submits the batch b1

  @g271 @r271
  Scenario: A building batch whose last item is parked is abandoned
    Given a batch b1
    And the status of the batch b1 is `building`
    And an item i1
    And the status of the item i1 is `needs-input`
    And the driver parks the item i1
    And the batch b1 holds the item i1
    When the batches service completes the request to park the item i1
    Then the driver abandons the batch b1

  @g278 @r278
  Scenario: A task whose kept change adds a layout path to a Python file is not finished, naming the Python file adding a layout path reason
    Given a task t1
    And an item i1
    And the item i1 has the task t1
    And the status of the task t1 is `running`
    And a workspace w1
    And the task t1 has the workspace w1
    And a kept change k1
    And the workspace w1 holds the kept change k1
    And a Python file p1
    And the kept change k1 touches the Python file p1
    And a layout path l1
    And the Python file p1 adds the layout path l1
    And a layout rule l2
    And a settings file s1
    And the settings file s1 holds the layout rule l2
    And the workspace w1 holds the settings file s1
    And a session s2
    When the session s2 finishes the task t1
    Then the batches service refuses this request
    And the batches service names the layout path l1
    And the batches service names the Python file p1
    And the batches service names `Python file adding a layout path`

  @g279 @r279
  Scenario: A task whose chore breaks is not finished, naming the chore breaking reason
    Given a task t1
    And an item i1
    And the item i1 has the task t1
    And the status of the task t1 is `running`
    And a chore c1
    And the item i1 holds the chore c1
    And a workspace w1
    And the task t1 has the workspace w1
    And the chore c1 breaks in the workspace w1
    And a session s1
    When the session s1 finishes the task t1
    Then the batches service refuses this request
    And the batches service names the chore c1
    And the batches service names `chore breaking`

  @g280 @r280
  Scenario: A task that touches a file outside its chore is not finished, naming the file outside the chore reason
    Given a task t1
    And an item i1
    And the item i1 has the task t1
    And the status of the task t1 is `running`
    And a chore c1
    And the item i1 holds the chore c1
    And a workspace w1
    And the task t1 has the workspace w1
    And a kept change k1
    And the workspace w1 holds the kept change k1
    And a file f1
    And the chore c1 does not hold the file f1
    And the kept change k1 touches the file f1
    And a session s1
    When the session s1 finishes the task t1
    Then the batches service refuses this request
    And the batches service names the file f1
    And the batches service names `file outside the chore`

  @g283 @r283
  Scenario: A batch in review has a review brief for its head written
    Given a batch b1
    And the status of the batch b1 is `in-review`
    And a head h1
    And the batch b1 has the head h1
    When the driver briefs the batch b1
    Then the batches service keeps the review folder r1
    And the batch b1 has the review folder r1
    And the batches service returns the review brief r2
    And the review brief r2 is for the head h1
    And the review folder r1 holds the review brief r2

  @g284 @r284
  Scenario: A batch submitted has its review brief written
    Given a batch b1
    And the batches service submits the batch b1
    When the batches service completes the request to submit the batch b1 and returns a proposed change p1
    Then the driver briefs the batch b1

  @g285 @r285
  Scenario: A batch whose review brief is written has its proposed change reviewed
    Given a batch b1
    And the driver briefs the batch b1
    When the batches service completes the request to brief the batch b1 and returns a review brief r2
    Then the driver reviews the proposed change p1
    And the batch b1 has the proposed change p1

  @g287 @r287
  Scenario: A batch whose review is concluded with no open finding to fix now on its proposed change ends its run done
    Given a proposed change p1
    And a batch b1
    And the batch b1 has the proposed change p1
    And no review finding is on the proposed change p1
    And a review r2
    And the batches service concludes the review r2
    And the batch b1 has the review r2
    And the person runs the batch b1
    When the reviews service completes the request to conclude the review r2
    Then the batches service completes the request to run the batch b1

  @g288 @r288
  Scenario: A completed correction of a review finding sets its status to corrected
    Given a review finding r2
    And the driver corrects the review finding r2
    When the implementers service completes the request to correct the review finding r2
    Then the batches service sets the status of the review finding r2 to `corrected`

  @g290 @r290
  Scenario: An item whose task's finish is refused a third time in a row for one reason is parked, naming the reason
    Given a task t1
    And an item i1
    And the item i1 has the task t1
    And a refused finish r4
    And the task t1 has the refused finish r4
    And a refused finish r5
    And the task t1 has the refused finish r5
    And a refused finish r1
    And the task t1 has the refused finish r1
    And a reason r2
    And the refused finish r1 has the reason r2
    And the driver finishes the task t1
    When the batches service refuses the request to finish the task t1
    Then the driver parks the item i1
    And the driver names the reason r2

  @g291 @r291
  Scenario: A refused finish of a task is kept by the batches service, so any driver reads the count
    Given a task t1
    And the driver finishes the task t1
    When the batches service refuses the request to finish the task t1
    Then the batches service keeps the refused finish r2
    And the task t1 has the refused finish r2
    And the refused finish r2 has the reason r3

  @g292 @r292
  Scenario: A finish done of a task starts the count of its refused finishes again
    Given a refused finish r1
    And a task t1
    And the task t1 has the refused finish r1
    And the driver finishes the task t1
    And a refused finish r3
    And the task t1 has the refused finish r3
    When the batches service completes the request to finish the task t1
    Then the batches service does not keep the refused finish r3

  @g295 @r295
  Scenario: A batch submitted writes each changelog entry of its tasks into the changelog and keeps none of them
    Given a task t1
    And a batch b1
    And the batch b1 has the task t1
    And a changelog entry c1
    And the task t1 has the changelog entry c1
    And a changelog entry c3
    And a task t2
    And the batch b1 has the task t2
    And the task t2 has the changelog entry c3
    When the driver submits the batch b1
    Then the batches service keeps the changelog c2
    And the changelog c2 holds the changelog entry c1
    And the batches service does not keep the changelog entry c3

  @g296 @r296
  Scenario: A chore task whose kept change touches its own changelog entry finishes
    Given a task t1
    And an item i1
    And the item i1 has the task t1
    And the status of the task t1 is `running`
    And a chore c1
    And the item i1 holds the chore c1
    And a workspace w1
    And the task t1 has the workspace w1
    And a kept change k1
    And the workspace w1 holds the kept change k1
    And a changelog entry c2
    And the task t1 has the changelog entry c2
    And the kept change k1 touches the changelog entry c2
    And the chore c1 does not break in the workspace w1
    And a session s1
    When the session s1 finishes the task t1
    Then the batches service sets the status of the task t1 to `done`

  @g298 @r298
  Scenario: A task finished with its batch is done
    Given an item i1
    And a batch b1
    And the batch b1 holds the item i1
    And the status of the item i1 is `in-batch`
    And a task t1
    And the item i1 has the task t1
    And the status of the task t1 is `running`
    And a scenario s1
    And the item i1 has the scenario s1
    And a workspace w1
    And the task t1 has the workspace w1
    And the scenario s1 succeeds in the workspace w1
    And a session s2
    When the session s2 finishes the task t1 with the batch b1
    Then the batches service sets the status of the task t1 to `done`

  @g299 @r299
  Scenario: An item parked with its batch and a question is suspended with the question
    Given an item i1
    And a batch b1
    And the batch b1 holds the item i1
    And the status of the item i1 is `in-batch`
    And a session s1
    And a question q1
    When the session s1 parks the item i1 with the batch b1 and the question q1
    Then the batches service suspends the item i1 with the question q1

  @g300 @r300
  Scenario: A task whose kept change pushes a Python file over the size limit is not finished, naming the Python file exceeding the size limit reason
    Given an item i1
    And a batch b1
    And the batch b1 holds the item i1
    And the status of the item i1 is `in-batch`
    And a task t1
    And the item i1 has the task t1
    And the status of the task t1 is `running`
    And a workspace w1
    And the task t1 has the workspace w1
    And a kept change k1
    And the workspace w1 holds the kept change k1
    And a Python file p1
    And the kept change k1 touches the Python file p1
    And the Python file p1 exceeds `300`
    And a size rule s2
    And a settings file s1
    And the settings file s1 holds the size rule s2
    And the workspace w1 holds the settings file s1
    And a session s3
    When the session s3 finishes the task t1 with the batch b1
    Then the batches service refuses this request
    And the batches service names the Python file p1
    And the batches service names `Python file exceeding the size limit`

  @g301 @r301
  Scenario: A batch monitored gives itself in the read object form
    Given a batch b1
    When the person monitors the batch b1
    Then the batch b1 conforms to the read object form
    And the batches service returns the batch b1

  @g302 @r302
  Scenario: A batch monitored gives each task in the read object form
    Given a task t1
    And a batch b1
    And the batch b1 has the task t1
    When the person monitors the batch b1
    Then the task t1 conforms to the read object form
    And the batches service returns the task t1

  @g303 @r303
  Scenario: A batch monitored gives each item in the read object form
    Given an item i1
    And a batch b1
    And the batch b1 holds the item i1
    When the person monitors the batch b1
    Then the item i1 conforms to the read object form
    And the batches service returns the item i1

  @g304 @r304
  Scenario: A batch monitored gives each workspace of a task in the read object form
    Given a task t1
    And a batch b1
    And the batch b1 has the task t1
    And a workspace w1
    And the task t1 has the workspace w1
    When the person monitors the batch b1
    Then the workspace w1 conforms to the read object form
    And the batches service returns the workspace w1

  @g305 @r305
  Scenario: A batch monitored gives each kept change of a workspace in the read object form
    Given a workspace w1
    And a batch b1
    And the batch b1 has the workspace w1
    And a kept change k1
    And the workspace w1 holds the kept change k1
    When the person monitors the batch b1
    Then the kept change k1 conforms to the read object form
    And the batches service returns the kept change k1

  @g306 @r306
  Scenario: A batch monitored gives its proposed change in the read object form
    Given a proposed change p1
    And a batch b1
    And the batch b1 has the proposed change p1
    When the person monitors the batch b1
    Then the proposed change p1 conforms to the read object form
    And the batches service returns the proposed change p1

  @g307 @r307
  Scenario: A batch monitored gives each review finding in the read object form
    Given a review r1
    And a batch b1
    And the batch b1 has the review r1
    And a review finding r2
    And the review r1 holds the review finding r2
    When the person monitors the batch b1
    Then the review finding r2 conforms to the read object form
    And the batches service returns the review finding r2

  @g308 @r308
  Scenario: A batch monitored gives each refused finish and its reason in the read object form
    Given a task t1
    And a batch b1
    And the batch b1 has the task t1
    And a refused finish r1
    And the task t1 has the refused finish r1
    When the person monitors the batch b1
    Then the refused finish r1 conforms to the read object form
    And the batches service returns the refused finish r1

  @g309 @r309
  Scenario: A batch monitored gives the reason of each refused finish in the read object form
    Given a task t1
    And a batch b1
    And the batch b1 has the task t1
    And a refused finish r1
    And the task t1 has the refused finish r1
    And a reason r2
    And the refused finish r1 has the reason r2
    When the person monitors the batch b1
    Then the reason r2 conforms to the read object form
    And the batches service returns the reason r2

  @g312 @r312
  Scenario: A concluded review has every finding to fix now on its batch's proposed change corrected
    Given a proposed change p1
    And a batch b1
    And the batch b1 has the proposed change p1
    And a review finding r1
    And the review finding r1 is on the proposed change p1
    And the status of the review finding r1 is `open`
    And the triage of the review finding r1 is `fix now`
    And a review r3
    And the batches service concludes the review r3
    And the batch b1 has the review r3
    And a review finding r4
    And the review finding r4 is on the proposed change p1
    And the triage of the review finding r4 is `fix now`
    And the status of the review finding r4 is `open`
    And a review finding r5
    And the review finding r5 is on the proposed change p1
    And the triage of the review finding r5 is `fix now`
    And the status of the review finding r5 is `open`
    And a review finding r6
    And the review finding r6 is on the proposed change p1
    And the triage of the review finding r6 is `fix now`
    And the status of the review finding r6 is `corrected`
    When the reviews service completes the request to conclude the review r3
    Then the driver corrects the review finding r4
    And the driver corrects the review finding r5
    And the driver does not correct the review finding r6

  @g313 @r313
  Scenario: A batch monitored in a project folder gives a kept change that conflicts with another on a file they touch in the read object form
    Given a session s1
    And a project folder p1
    And the session s1 works in the project folder p1
    And a workspace w1
    And a batch b1
    And the batch b1 has the workspace w1
    And a kept change k1
    And the workspace w1 holds the kept change k1
    And a file f1
    And the kept change k1 touches the file f1
    And a kept change k2
    And the kept change k2 touches the file f1
    And the kept change k1 conflicts with the kept change k2
    When the session s1 monitors the batch b1
    Then the kept change k2 conforms to the read object form
    And the batches service returns the kept change k2

  @g314 @r314
  Scenario: A batch monitored in a project folder gives each workspace of a task holding the project folder
    Given a session s1
    And a project folder p1
    And the session s1 works in the project folder p1
    And a task t1
    And a batch b1
    And the batch b1 has the task t1
    And a workspace w1
    And the task t1 has the workspace w1
    When the session s1 monitors the batch b1
    Then the workspace w1 holds the project folder p1
    And the batches service returns the workspace w1

  @g315 @r315
  Scenario: A task finishes while the tests of another task of its batch run
    Given a batch b1
    And the status of the batch b1 is `building`
    And a task t1
    And the batch b1 has the task t1
    And a test run t2
    And the test run t2 has no duration
    And the task t1 has the test run t2
    And an item i1
    And the batch b1 holds the item i1
    And a task t3
    And the item i1 has the task t3
    And the status of the task t3 is `running`
    And a scenario s1
    And the item i1 has the scenario s1
    And a workspace w1
    And the task t3 has the workspace w1
    And the scenario s1 succeeds in the workspace w1
    And a session s2
    When the session s2 finishes the task t3
    Then the batches service sets the status of the task t3 to `done`

  @g316 @r316
  Scenario: A review finding a concluded review confirms is fixed
    Given a review r1
    And a batch b1
    And the batch b1 has the review r1
    And a review finding r2
    And the review r1 confirms the review finding r2
    And the batches service concludes the review r1
    When the reviews service completes the request to conclude the review r1
    Then the batches service sets the status of the review finding r2 to `fixed`

  @g317 @r317
  Scenario: A batch monitored gives a review finding a later review confirms as fixed
    Given a review r1
    And a batch b1
    And the batch b1 has the review r1
    And a review finding r2
    And the review r1 confirms the review finding r2
    When the person monitors the batch b1
    Then the status of the review finding r2 is `fixed`
    And the batches service returns the review finding r2

  @g318 @r318
  Scenario: A node run routed returns a next request for each transition it takes, holding every thing the next operation takes
    Given a node run n1
    And a graph node g1
    And the node run n1 is for the graph node g1
    And an operation outcome o1
    And the node run n1 has the operation outcome o1
    And a graph transition g2
    And the graph transition g2 leaves the graph node g1
    And the graph transition g2 holds the operation outcome o1
    And the graph transition g2 holds no precondition
    And a graph node g3
    And an operation o2
    And the graph node g3 is for the operation o2
    And the graph transition g2 reaches the graph node g3
    And a referent r1
    And the operation o2 takes the referent r1
    And a batch b1
    When the driver routes the node run n1 with the batch b1
    Then the batches service returns the next request n2
    And the next request n2 is for the operation o2
    And the next request n2 holds the referent r1

  @g325 @r325
  Scenario: A building batch run is resumed
    Given a batch b1
    And the status of the batch b1 is `building`
    When the person runs the batch b1
    Then the driver resumes the batch b1

  @g326 @r326
  Scenario: A batch run in review has its review brief written
    Given a batch b1
    And the status of the batch b1 is `in-review`
    When the person runs the batch b1
    Then the driver briefs the batch b1

  @g330 @r330
  Scenario: An item whose task's build is refused with an open question is parked with that question
    Given a task t1
    And the driver builds the task t1
    And an item i1
    And the item i1 has the task t1
    When the implementers service refuses the request to build the task t1 with an open question o1
    Then the driver parks the item i1 with the open question o1

  @g331 @r331
  Scenario: An item whose task's repair is refused with an open question is parked with that question
    Given a task t1
    And the driver repairs the task t1
    And an item i1
    And the item i1 has the task t1
    When the implementers service refuses the request to repair the task t1 with an open question o1
    Then the driver parks the item i1 with the open question o1

  @g332 @r332
  Scenario: An item whose finding's correction is refused with an open question is parked with that question
    Given a review finding r2
    And the driver corrects the review finding r2
    And an item i1
    And the review finding r2 cites the item i1
    When the implementers service refuses the request to correct the review finding r2 with an open question o1
    Then the driver parks the item i1 with the open question o1

  @g333 @r333
  Scenario: A node run routed on a transition to an exit node returns the exit node, which ends the run
    Given a node run n1
    And a graph node g1
    And the node run n1 is for the graph node g1
    And an operation outcome o1
    And the node run n1 has the operation outcome o1
    And a graph transition g2
    And the graph transition g2 leaves the graph node g1
    And the graph transition g2 holds the operation outcome o1
    And the graph transition g2 holds no precondition
    And an exit node e1
    And the graph transition g2 reaches the exit node e1
    And a batch b1
    When the driver routes the node run n1 with the batch b1
    Then the batches service returns the exit node e1

  @g335 @r335
  Scenario: A done task repaired after a refused submit is finished again
    Given a batch b1
    And the status of the batch b1 is `building`
    And an item i1
    And the batch b1 holds the item i1
    And the status of the item i1 is `in-batch`
    And a task t1
    And the item i1 has the task t1
    And the status of the task t1 is `done`
    And a scenario s1
    And the item i1 has the scenario s1
    And a workspace w1
    And the task t1 has the workspace w1
    And the scenario s1 succeeds in the workspace w1
    And a session s2
    When the session s2 finishes the task t1 with the batch b1
    Then the batches service sets the status of the task t1 to `done`

  @g336 @r336
  Scenario: A done task whose scenario breaks after its repair is refused again
    Given a batch b1
    And the status of the batch b1 is `building`
    And an item i1
    And the batch b1 holds the item i1
    And the status of the item i1 is `in-batch`
    And a task t1
    And the item i1 has the task t1
    And the status of the task t1 is `done`
    And a scenario s1
    And the item i1 has the scenario s1
    And a workspace w1
    And the task t1 has the workspace w1
    And the scenario s1 breaks in the workspace w1
    And a session s2
    When the session s2 finishes the task t1 with the batch b1
    Then the batches service refuses this request
    And the batches service names the scenario s1

  @g337 @r337
  Scenario: An abandoned batch refuses its run, naming the batch abandoned reason
    Given a batch b1
    And the driver abandons the batch b1
    And the person runs the batch b1
    When the batches service completes the request to abandon the batch b1
    Then the batches service refuses the request to run the batch b1
    And the batches service names `batch abandoned`

  @g338 @r338
  Scenario: A node run whose outcome no transition takes is refused, naming its replied reason
    Given a node run n1
    And a graph node g1
    And the node run n1 is for the graph node g1
    And an operation outcome o1
    And the node run n1 has the operation outcome o1
    And no graph transition leaves the graph node g1
    And a batch b1
    When the driver routes the node run n1 with the batch b1
    Then the batches service refuses this request
    And the batches service names the graph node g1
    And the batches service names the operation outcome o1
    And the batches service names the replied reason r1
    And the node run n1 has the replied reason r1
    And the batches service names `graph node outcome no graph transition takes`

  @g339 @r339
  Scenario: The item of the task whose own kept change cites no item of its batch is parked, naming the reason, when the batch's submit is refused a third time in a row for one reason
    Given a refused submit r4
    And a batch b1
    And the batch b1 has the refused submit r4
    And a refused submit r5
    And the batch b1 has the refused submit r5
    And a refused submit r1
    And the batch b1 has the refused submit r1
    And a reason r2
    And the refused submit r1 has the reason r2
    And an item i1
    And the batch b1 holds the item i1
    And a task t1
    And the item i1 has the task t1
    And a kept change k1
    And the task t1 has the kept change k1
    And the kept change k1 cites no item in the batch b1
    And the batches service submits the batch b1
    When the batches service refuses the request to submit the batch b1 with the `kept change citing no item` reason
    Then the driver parks the item i1
    And the driver names the reason r2

  @g340 @r340
  Scenario: A refused submit of a batch is kept by the batches service, so any driver reads the count
    Given a batch b1
    And the batches service submits the batch b1
    When the batches service refuses the request to submit the batch b1
    Then the batches service keeps the refused submit r2
    And the batch b1 has the refused submit r2
    And the refused submit r2 has the reason r3

  @g341 @r341
  Scenario: Every task of the item whose kept change conflicts is repaired with the file and the branch, while the batch's submit is refused at most twice in a row for one reason
    Given a refused submit r2
    And a batch b1
    And the batch b1 has the refused submit r2
    And a refused submit r3
    And the batch b1 has the refused submit r3
    And an item i1
    And the batch b1 holds the item i1
    And a kept change k1
    And the kept change k1 cites the item i1
    And a file f1
    And the kept change k1 touches the file f1
    And a workspace w1
    And the batch b1 has the workspace w1
    And a kept change k2
    And the workspace w1 holds the kept change k2
    And the kept change k1 conflicts with the kept change k2
    And the batches service submits the batch b1
    And a task t1
    And the item i1 has the task t1
    And a task t2
    And the item i1 has the task t2
    When the batches service refuses the request to submit the batch b1 with the `conflicting kept change` reason
    Then the workspace w1 has the branch b2
    And the driver repairs the task t1 with the file f1 and the branch b2
    And the workspace w1 has the branch b3
    And the driver repairs the task t2 with the file f1 and the branch b3

  @g342 @r342
  Scenario: Only the task whose own kept change cites no item of its batch is repaired, with the kept change and its branch, while the batch's submit is refused at most twice in a row for one reason
    Given a refused submit r2
    And a batch b1
    And the batch b1 has the refused submit r2
    And a refused submit r3
    And the batch b1 has the refused submit r3
    And a task t1
    And the batch b1 has the task t1
    And a kept change k1
    And the task t1 has the kept change k1
    And the kept change k1 cites no item in the batch b1
    And the batches service submits the batch b1
    When the batches service refuses the request to submit the batch b1 with the `kept change citing no item` reason
    Then the task t1 has the workspace w1
    And the workspace w1 has the branch b2
    And the driver repairs the task t1 with the kept change k1 and the branch b2

  @g343 @r343
  Scenario: The item whose kept change conflicts is parked, naming the reason, when the batch's submit is refused a third time in a row for one reason
    Given a refused submit r4
    And a batch b1
    And the batch b1 has the refused submit r4
    And a refused submit r5
    And the batch b1 has the refused submit r5
    And a refused submit r1
    And the batch b1 has the refused submit r1
    And a reason r2
    And the refused submit r1 has the reason r2
    And an item i1
    And the batch b1 holds the item i1
    And a kept change k1
    And the kept change k1 cites the item i1
    And a workspace w1
    And the batch b1 has the workspace w1
    And a kept change k2
    And the workspace w1 holds the kept change k2
    And the kept change k1 conflicts with the kept change k2
    And the batches service submits the batch b1
    When the batches service refuses the request to submit the batch b1 with the `conflicting kept change` reason
    Then the driver parks the item i1
    And the driver names the reason r2

  @g344 @r344
  Scenario: Every task of an item whose scenario breaks is repaired when the submit is refused with the breaking scenario reason
    Given an item i1
    And a batch b1
    And the batch b1 holds the item i1
    And a scenario s1
    And the item i1 has the scenario s1
    And a workspace w1
    And the batch b1 has the workspace w1
    And the scenario s1 breaks in the workspace w1
    And the batches service submits the batch b1
    And a task t1
    And the item i1 has the task t1
    And a task t2
    And the item i1 has the task t2
    And a task t3
    And the item i1 does not have the task t3
    When the batches service refuses the request to submit the batch b1 with the `breaking scenario` reason
    Then the driver repairs the task t1
    And the driver repairs the task t2
    And the driver does not repair the task t3

  @g346 @r346
  Scenario: A task finishes while its workspace holds another task's merged kept change that cites no item of the batch
    Given an item i1
    And a batch b1
    And the batch b1 holds the item i1
    And a task t1
    And the item i1 has the task t1
    And the status of the task t1 is `running`
    And a scenario s1
    And the item i1 has the scenario s1
    And a workspace w1
    And the task t1 has the workspace w1
    And the scenario s1 succeeds in the workspace w1
    And a kept change k1
    And the task t1 does not have the kept change k1
    And the workspace w1 holds the kept change k1
    And the kept change k1 cites no item in the batch b1
    And a session s2
    When the session s2 finishes the task t1
    Then the batches service sets the status of the task t1 to `done`

  @g347 @r347
  Scenario: A task whose own kept change cites no item of its batch is not finished, naming the kept change citing no item reason
    Given an item i1
    And a batch b1
    And the batch b1 holds the item i1
    And the status of the item i1 is `in-batch`
    And a task t1
    And the item i1 has the task t1
    And the status of the task t1 is `running`
    And a kept change k1
    And the task t1 has the kept change k1
    And the kept change k1 cites no item in the batch b1
    And a session s1
    When the session s1 finishes the task t1 with the batch b1
    Then the batches service refuses this request
    And the batches service names the kept change k1
    And the batches service names `kept change citing no item`

  @g348 @r348
  Scenario: A task whose finish is refused for its own kept change citing no item, at most twice in a row, is repaired with the kept change
    Given an item i1
    And a batch b1
    And the batch b1 holds the item i1
    And a task t1
    And the item i1 has the task t1
    And a refused finish r2
    And the task t1 has the refused finish r2
    And a refused finish r3
    And the task t1 has the refused finish r3
    And a kept change k1
    And the task t1 has the kept change k1
    And the kept change k1 cites no item in the batch b1
    And the driver finishes the task t1
    When the batches service refuses the request to finish the task t1 with the `kept change citing no item` reason
    Then the driver repairs the task t1 with the kept change k1

  @g349 @r349
  Scenario: A refused node run that no transition routes onward is refused, naming its own replied reason
    Given a node run n1
    And a graph node g1
    And the node run n1 is for the graph node g1
    And a replied reason r1
    And the node run n1 has the replied reason r1
    And the node run n1 has no next request
    And the node run n1 has no exit node
    And a batch b1
    When the driver routes the node run n1 with the batch b1
    Then the batches service refuses this request
    And the batches service names the graph node g1
    And the batches service names the operation outcome o1
    And the node run n1 has the operation outcome o1
    And the batches service names the replied reason r1
    And the batches service names `graph node refused with no next request`

  @g351 @r351
  Scenario: The item of a task whose workspace holds a kept change that no task of the batch has and that cites no item of the batch is parked, naming the reason, when the batch's submit is refused a third time in a row for one reason
    Given a refused submit r4
    And a batch b1
    And the batch b1 has the refused submit r4
    And a refused submit r5
    And the batch b1 has the refused submit r5
    And a refused submit r1
    And the batch b1 has the refused submit r1
    And a reason r2
    And the refused submit r1 has the reason r2
    And an item i1
    And the batch b1 holds the item i1
    And a task t1
    And the item i1 has the task t1
    And a workspace w1
    And the task t1 has the workspace w1
    And a kept change k1
    And the workspace w1 holds the kept change k1
    And no task of the batch b1 has the kept change k1
    And the kept change k1 cites no item in the batch b1
    And the batches service submits the batch b1
    When the batches service refuses the request to submit the batch b1 with the `kept change citing no item` reason
    Then the driver parks the item i1
    And the driver names the reason r2

  @g354 @r354
  Scenario: A run of a batch awaiting merge ends at once
    Given a batch b1
    And the status of the batch b1 is `awaiting-merge`
    And a proposed change p1
    And the batch b1 has the proposed change p1
    And the person runs the batch b1
    When the person runs the batch b1
    Then the batches service completes the request to run the batch b1
    And the batches service names the proposed change p1

  @g355 @r355
  Scenario: A node run with a replied reason whose outcome no transition takes, as an agent's failed reply with its own reason, is refused naming that reason
    Given a node run n1
    And a graph node g1
    And the node run n1 is for the graph node g1
    And an operation outcome o1
    And the node run n1 has the operation outcome o1
    And a replied reason r1
    And the node run n1 has the replied reason r1
    And no graph transition leaves the graph node g1
    And a batch b1
    When the driver routes the node run n1 with the batch b1
    Then the batches service refuses this request
    And the batches service names the graph node g1
    And the batches service names the operation outcome o1
    And the batches service names the replied reason r1
    And the batches service names `graph node outcome no graph transition takes`

  @g356 @r356
  Scenario: A run whose task's build fails is refused, naming the task
    Given a task t1
    And the driver builds the task t1
    And a batch b1
    And the batch b1 has the task t1
    And the person runs the batch b1
    When the implementers service fails the request to build the task t1
    Then the batches service refuses the request to run the batch b1
    And the batches service names the task t1

  @g357 @r357
  Scenario: A run whose task's repair fails is refused, naming the task
    Given a task t1
    And the driver repairs the task t1
    And a batch b1
    And the batch b1 has the task t1
    And the person runs the batch b1
    When the implementers service fails the request to repair the task t1
    Then the batches service refuses the request to run the batch b1
    And the batches service names the task t1

  @g358 @r358
  Scenario: A run whose finding's correction fails is refused, naming the review finding
    Given a review finding r2
    And the driver corrects the review finding r2
    And a proposed change p1
    And a batch b1
    And the batch b1 has the proposed change p1
    And the review finding r2 is on the proposed change p1
    And the person runs the batch b1
    When the implementers service fails the request to correct the review finding r2
    Then the batches service refuses the request to run the batch b1
    And the batches service names the review finding r2

  @g359 @r359
  Scenario: A task whose workspace holds a kept change citing no item of the batch through a merge of another task's branch is repaired with that branch, to merge it again, while the batch's submit is refused at most twice in a row for one reason
    Given a refused submit r2
    And a batch b1
    And the batch b1 has the refused submit r2
    And a refused submit r3
    And the batch b1 has the refused submit r3
    And a task t1
    And the batch b1 has the task t1
    And a workspace w1
    And the task t1 has the workspace w1
    And a branch b2
    And the workspace w1 has the branch b2
    And a task t2
    And the batch b1 has the task t2
    And a workspace w2
    And the task t2 has the workspace w2
    And a kept change k1
    And the kept change k1 merges the branch b2
    And the workspace w2 holds the kept change k1
    And a kept change k2
    And the workspace w2 holds the kept change k2
    And no task of the batch b1 has the kept change k2
    And the kept change k2 cites no item in the batch b1
    And the batches service submits the batch b1
    When the batches service refuses the request to submit the batch b1 with the `kept change citing no item` reason
    Then the driver repairs the task t2 with the kept change k2 and the branch b2

  @g360 @r360
  Scenario: Every task whose workspace holds a kept change that no task of the batch has and that cites no item of the batch, through no merge of another task's branch, is repaired with the kept change and its own branch, while the batch's submit is refused at most twice in a row for one reason
    Given a refused submit r2
    And a batch b1
    And the batch b1 has the refused submit r2
    And a refused submit r3
    And the batch b1 has the refused submit r3
    And a task t1
    And the batch b1 has the task t1
    And a workspace w1
    And the task t1 has the workspace w1
    And a kept change k1
    And the workspace w1 holds the kept change k1
    And no task of the batch b1 has the kept change k1
    And the kept change k1 cites no item in the batch b1
    And no kept change in the workspace w1 merges a branch of a workspace of a task of the batch b1
    And the batches service submits the batch b1
    When the batches service refuses the request to submit the batch b1 with the `kept change citing no item` reason
    Then the workspace w1 has the branch b2
    And the driver repairs the task t1 with the kept change k1 and the branch b2

  @g361 @r361
  Scenario: A task whose finish is refused for a breaking scenario, at most twice in a row, is repaired with the scenario, its failure, the task's refused finishes and the batch brief
    Given an item i1
    And a batch b1
    And the batch b1 holds the item i1
    And a task t1
    And the item i1 has the task t1
    And a refused finish r2
    And the task t1 has the refused finish r2
    And a refused finish r3
    And the task t1 has the refused finish r3
    And a scenario s1
    And the item i1 has the scenario s1
    And a workspace w1
    And the task t1 has the workspace w1
    And the scenario s1 breaks in the workspace w1
    And the driver finishes the task t1
    When the batches service refuses the request to finish the task t1 with the `breaking scenario` reason
    Then the scenario s1 has the failure f1
    And the task t1 has the refused finish r4
    And the batch b1 has the batch brief b2
    And the driver repairs the task t1 with the scenario s1 and the failure f1 and the refused finish r4 and the batch brief b2

  @g362 @r362
  Scenario: A task whose finish is refused for its breaking chore, at most twice in a row, is repaired with its refused finishes and the batch brief
    Given a task t1
    And a batch b1
    And the batch b1 has the task t1
    And a refused finish r2
    And the task t1 has the refused finish r2
    And a refused finish r3
    And the task t1 has the refused finish r3
    And the driver finishes the task t1
    When the batches service refuses the request to finish the task t1 with the `chore breaking` reason
    Then the task t1 has the refused finish r4
    And the batch b1 has the batch brief b2
    And the driver repairs the task t1 with the refused finish r4 and the batch brief b2

  @g363 @r363
  Scenario: A task whose finish is refused for a file outside its chore, at most twice in a row, is repaired with the file, its refused finishes and the batch brief
    Given an item i1
    And a batch b1
    And the batch b1 holds the item i1
    And a task t1
    And the item i1 has the task t1
    And a refused finish r2
    And the task t1 has the refused finish r2
    And a refused finish r3
    And the task t1 has the refused finish r3
    And a chore c1
    And the item i1 holds the chore c1
    And a workspace w1
    And the task t1 has the workspace w1
    And a kept change k1
    And the workspace w1 holds the kept change k1
    And a file f1
    And the chore c1 does not hold the file f1
    And the kept change k1 touches the file f1
    And the driver finishes the task t1
    When the batches service refuses the request to finish the task t1 with the `file outside the chore` reason
    Then the task t1 has the refused finish r4
    And the batch b1 has the batch brief b2
    And the driver repairs the task t1 with the file f1 and the refused finish r4 and the batch brief b2

  @g364 @r364
  Scenario: A task whose finish is refused for a kept change touching a feature, at most twice in a row, is repaired with its refused finishes and the batch brief
    Given a task t1
    And a batch b1
    And the batch b1 has the task t1
    And a refused finish r2
    And the task t1 has the refused finish r2
    And a refused finish r3
    And the task t1 has the refused finish r3
    And the driver finishes the task t1
    When the batches service refuses the request to finish the task t1 with the `kept change touching a feature` reason
    Then the task t1 has the refused finish r4
    And the batch b1 has the batch brief b2
    And the driver repairs the task t1 with the refused finish r4 and the batch brief b2

  @g365 @r365
  Scenario: A task whose finish is refused for a Python file adding a layout path, at most twice in a row, is repaired with its refused finishes and the batch brief
    Given a task t1
    And a batch b1
    And the batch b1 has the task t1
    And a refused finish r2
    And the task t1 has the refused finish r2
    And a refused finish r3
    And the task t1 has the refused finish r3
    And the driver finishes the task t1
    When the batches service refuses the request to finish the task t1 with the `Python file adding a layout path` reason
    Then the task t1 has the refused finish r4
    And the batch b1 has the batch brief b2
    And the driver repairs the task t1 with the refused finish r4 and the batch brief b2

  @g366 @r366
  Scenario: A task whose finish is refused for a Python file exceeding the size limit, at most twice in a row, is repaired with its refused finishes and the batch brief
    Given a task t1
    And a batch b1
    And the batch b1 has the task t1
    And a refused finish r2
    And the task t1 has the refused finish r2
    And a refused finish r3
    And the task t1 has the refused finish r3
    And the driver finishes the task t1
    When the batches service refuses the request to finish the task t1 with the `Python file exceeding the size limit` reason
    Then the task t1 has the refused finish r4
    And the batch b1 has the batch brief b2
    And the driver repairs the task t1 with the refused finish r4 and the batch brief b2

  @g367 @r367
  Scenario: A running task whose scenario breaks is not finished, naming the scenario, its failure and the breaking scenario reason
    Given an item i1
    And a batch b1
    And the batch b1 holds the item i1
    And the status of the item i1 is `in-batch`
    And a task t1
    And the item i1 has the task t1
    And the status of the task t1 is `running`
    And a scenario s1
    And the item i1 has the scenario s1
    And a workspace w1
    And the task t1 has the workspace w1
    And the scenario s1 breaks in the workspace w1
    And a session s2
    When the session s2 finishes the task t1 with the batch b1
    Then the batches service refuses this request
    And the batches service names the scenario s1
    And the batches service names the failure f1
    And the scenario s1 has the failure f1
    And the batches service names `breaking scenario`

  @g368 @r368
  Scenario: A batch advanced with a task whose item holds only model lines or terms finishes the task itself, with no build asked
    Given a batch b1
    And the status of the batch b1 is `building`
    And an item i1
    And the batch b1 holds the item i1
    And a task t1
    And the item i1 has the task t1
    And the status of the task t1 is `pending`
    And the item i1 holds no requirement
    And the item i1 holds no chore
    When the driver advances the batch b1
    Then the batches service sets the status of the task t1 to `done`

  @g370 @r370
  Scenario: A resumed batch has each running task whose item holds only model lines or terms finished, with no build asked
    Given a batch b1
    And the status of the batch b1 is `building`
    And an item i1
    And the batch b1 holds the item i1
    And a task t1
    And the item i1 has the task t1
    And the status of the task t1 is `running`
    And the item i1 holds no requirement
    And the item i1 holds no chore
    And the batches service resumes the batch b1
    When the batches service completes the request to resume the batch b1
    Then the driver finishes the task t1 with the batch b1

  @g373 @r373
  Scenario: A run whose submit is refused a second time in a row for a scenario of no item in the batch is refused, naming the scenario
    Given a refused submit r2
    And a batch b1
    And the batch b1 has the refused submit r2
    And a refused submit r3
    And the batch b1 has the refused submit r3
    And a workspace w1
    And the batch b1 has the workspace w1
    And a scenario s1
    And the scenario s1 breaks in the workspace w1
    And no scenario of an item in the batch b1 breaks in the workspace w1
    And the batches service submits the batch b1
    And the person runs the batch b1
    When the batches service refuses the request to submit the batch b1 with the `breaking scenario` reason
    Then the batches service refuses the request to run the batch b1
    And the batches service names the scenario s1

  @g375 @r375
  Scenario: A task whose kept change joins a requirement group to an operation is not finished
    Given an item i1
    And a batch b1
    And the batch b1 holds the item i1
    And the status of the item i1 is `in-batch`
    And a task t1
    And the item i1 has the task t1
    And the status of the task t1 is `running`
    And a kept change k1
    And the task t1 has the kept change k1
    And a requirement group r1
    And the kept change k1 joins the requirement group r1
    And a session s1
    When the session s1 finishes the task t1 with the batch b1
    Then the batches service refuses this request
    And the batches service names the kept change k1
    And the batches service names `kept change joining a requirement group`

  @g377 @r377
  Scenario: An item holding a group that joins an operation with no graph declaration is reopened at batch opening, naming the group and the operation
    Given an item i1
    And the status of the item i1 is `ready`
    And the item i1 does not meet this readiness bar
    And an operation o1
    And the operation o1 has no graph declaration
    And a requirement group r1
    And the requirement group r1 joins the operation o1
    And the item i1 holds the requirement group r1
    And a batch b1
    When the person opens the batch b1
    Then the batches service reopens the item i1
    And the batches service names the requirement group r1
    And the batches service names the operation o1

  @g378 @r378
  Scenario: A task finishes while its workspace holds another task's merged kept change that touches a feature
    Given an item i1
    And a batch b1
    And the batch b1 holds the item i1
    And a task t1
    And the item i1 has the task t1
    And the status of the task t1 is `running`
    And a scenario s1
    And the item i1 has the scenario s1
    And a workspace w1
    And the task t1 has the workspace w1
    And the scenario s1 succeeds in the workspace w1
    And a kept change k1
    And the task t1 does not have the kept change k1
    And the workspace w1 holds the kept change k1
    And a feature f1
    And the kept change k1 touches the feature f1
    And a session s2
    When the session s2 finishes the task t1
    Then the batches service sets the status of the task t1 to `done`

  @g379 @r379
  Scenario: A task whose own change touches a feature is not finished, naming the kept change touching a feature reason
    Given a task t1
    And an item i1
    And the item i1 has the task t1
    And the status of the task t1 is `running`
    And a kept change k1
    And the task t1 has the kept change k1
    And a feature f1
    And the kept change k1 touches the feature f1
    And a session s1
    When the session s1 finishes the task t1
    Then the batches service refuses this request
    And the batches service names the kept change k1
    And the batches service names `kept change touching a feature`

  @g381 @r381
  Scenario: A refused conclude of a batch's review is kept by the batches service, so any driver reads the count
    Given a review r2
    And the batches service concludes the review r2
    And a batch b1
    And the batch b1 has the review r2
    When the reviews service refuses the request to conclude the review r2
    Then the batches service keeps the refused conclude r3
    And the batch b1 has the refused conclude r3
    And the refused conclude r3 has the reason r4

  @g382 @r382
  Scenario: A conclude done of a batch's review starts the count of its refused concludes again
    Given a refused conclude r1
    And a batch b1
    And the batch b1 has the refused conclude r1
    And a review r3
    And the batches service concludes the review r3
    And the batch b1 has the review r3
    And a refused conclude r4
    And the batch b1 has the refused conclude r4
    When the reviews service completes the request to conclude the review r3
    Then the batches service does not keep the refused conclude r4

  @g385 @r385
  Scenario: A task's change to its changelog entry after its batch's workspace gathered the entry is kept in the changelog at the next submit, not refused as a conflicting kept change
    Given a workspace w1
    And a batch b1
    And the batch b1 has the workspace w1
    And a task t1
    And the batch b1 has the task t1
    And a changelog entry c2
    And the task t1 has the changelog entry c2
    And a changelog c1
    And the changelog c1 holds the changelog entry c2
    And the workspace w1 holds the changelog c1
    And a kept change k1
    And the task t1 has the kept change k1
    And the workspace w1 does not hold the kept change k1
    And the kept change k1 touches the changelog entry c2
    And a changelog entry c4
    And a task t2
    And the batch b1 has the task t2
    And the task t2 has the changelog entry c4
    When the driver submits the batch b1
    Then the batches service keeps the kept change k1
    And the batches service keeps the changelog c3
    And the changelog c3 holds the changelog entry c2
    And the batches service does not keep the changelog entry c4

  @g391 @r391
  Scenario: A batch resumed gives each running chore task its check naming the task's workspace
    Given a batch b1
    And the status of the batch b1 is `building`
    And an item i1
    And the batch b1 holds the item i1
    And a task t1
    And the item i1 has the task t1
    And the status of the task t1 is `running`
    And a chore c1
    And the item i1 holds the chore c1
    And a session s1
    And a workspace w1
    And a chore check c2
    When the session s1 resumes the batch b1
    Then the task t1 has the workspace w1
    And the batches service returns the chore check c2
    And the chore check c2 holds the workspace w1

  @g393 @r393
  Scenario: A batch opened keeps a brief that holds each chore and its check naming each task's workspace
    Given an item i1
    And the status of the item i1 is `ready`
    And a chore c1
    And the item i1 holds the chore c1
    And the item i1 meets this readiness bar
    And a batch b1
    And a workspace w1
    And a chore check c2
    When the person opens the batch b1
    Then the batches service keeps the batch brief b2
    And the batch brief b2 holds the chore c1
    And the batch b1 has the task t1
    And the task t1 has the workspace w1
    And the batches service keeps the chore check c2
    And the batch brief b2 holds the chore check c2
    And the chore check c2 holds the workspace w1

  @g396 @r396
  Scenario: A resumed batch has each running task whose only kept change citing its item is an amendment built with the batch brief (case 1)
    Given a batch b1
    And the status of the batch b1 is `building`
    And an item i1
    And the batch b1 holds the item i1
    And a task t1
    And the item i1 has the task t1
    And the status of the task t1 is `running`
    And a workspace w1
    And the task t1 has the workspace w1
    And an amendment a1
    And the amendment a1 cites the item i1
    And the workspace w1 holds the amendment a1
    And a kept change k1
    And the kept change k1 cites the item i1
    And the workspace w1 holds the kept change k1
    And a requirement r2
    And the item i1 holds the requirement r2
    And the batches service resumes the batch b1
    When the batches service completes the request to resume the batch b1
    Then the batch b1 has the batch brief b2
    And the driver builds the task t1 with the batch brief b2

  @g396 @r396
  Scenario: A resumed batch has each running task whose only kept change citing its item is an amendment built with the batch brief (case 2)
    Given a batch b1
    And the status of the batch b1 is `building`
    And an item i1
    And the batch b1 holds the item i1
    And a task t1
    And the item i1 has the task t1
    And the status of the task t1 is `running`
    And a workspace w1
    And the task t1 has the workspace w1
    And an amendment a1
    And the amendment a1 cites the item i1
    And the workspace w1 holds the amendment a1
    And a kept change k1
    And the kept change k1 cites the item i1
    And the workspace w1 holds the kept change k1
    And a chore c1
    And the item i1 holds the chore c1
    And the batches service resumes the batch b1
    When the batches service completes the request to resume the batch b1
    Then the batch b1 has the batch brief b2
    And the driver builds the task t1 with the batch brief b2

  @g397 @r397
  Scenario: A resumed batch has each running task whose workspace holds a kept change citing its item finished, with no build asked (case 1)
    Given a batch b1
    And the status of the batch b1 is `building`
    And an item i1
    And the batch b1 holds the item i1
    And a task t1
    And the item i1 has the task t1
    And the status of the task t1 is `running`
    And a workspace w1
    And the task t1 has the workspace w1
    And a kept change k1
    And the kept change k1 cites the item i1
    And the workspace w1 holds the kept change k1
    And a requirement r2
    And the item i1 holds the requirement r2
    And the batches service resumes the batch b1
    When the batches service completes the request to resume the batch b1
    Then the driver finishes the task t1 with the batch b1

  @g397 @r397
  Scenario: A resumed batch has each running task whose workspace holds a kept change citing its item finished, with no build asked (case 2)
    Given a batch b1
    And the status of the batch b1 is `building`
    And an item i1
    And the batch b1 holds the item i1
    And a task t1
    And the item i1 has the task t1
    And the status of the task t1 is `running`
    And a workspace w1
    And the task t1 has the workspace w1
    And a kept change k1
    And the kept change k1 cites the item i1
    And the workspace w1 holds the kept change k1
    And a chore c1
    And the item i1 holds the chore c1
    And the batches service resumes the batch b1
    When the batches service completes the request to resume the batch b1
    Then the driver finishes the task t1 with the batch b1

  @g398 @r398
  Scenario: A resumed batch has each running task whose workspace holds no kept change citing its item built with the batch brief (case 1)
    Given a batch b1
    And the status of the batch b1 is `building`
    And an item i1
    And the batch b1 holds the item i1
    And a task t1
    And the item i1 has the task t1
    And the status of the task t1 is `running`
    And a workspace w1
    And the task t1 has the workspace w1
    And no kept change in the workspace w1 cites the item i1
    And a requirement r2
    And the item i1 holds the requirement r2
    And the batches service resumes the batch b1
    When the batches service completes the request to resume the batch b1
    Then the batch b1 has the batch brief b2
    And the driver builds the task t1 with the batch brief b2

  @g398 @r398
  Scenario: A resumed batch has each running task whose workspace holds no kept change citing its item built with the batch brief (case 2)
    Given a batch b1
    And the status of the batch b1 is `building`
    And an item i1
    And the batch b1 holds the item i1
    And a task t1
    And the item i1 has the task t1
    And the status of the task t1 is `running`
    And a workspace w1
    And the task t1 has the workspace w1
    And no kept change in the workspace w1 cites the item i1
    And a chore c1
    And the item i1 holds the chore c1
    And the batches service resumes the batch b1
    When the batches service completes the request to resume the batch b1
    Then the batch b1 has the batch brief b2
    And the driver builds the task t1 with the batch brief b2

  @g399 @r399
  Scenario: A batch resumed keeps no correction of the run before it
    Given a batch b1
    And a correction c1
    And a review finding r1
    And a proposed change p1
    And the batch b1 has the proposed change p1
    And the review finding r1 is on the proposed change p1
    And the correction c1 is for the review finding r1
    When the driver resumes the batch b1
    Then the batches service does not keep the correction c1

  @g400 @r400
  Scenario: A batch whose every task of an item still in it is done when a task is finished, with no open review finding to fix now of such an item, is submitted
    Given a batch b1
    And the status of the batch b1 is `building`
    And an item i1
    And the batch b1 holds the item i1
    And the status of the item i1 is not `needs-input`
    And no task of an item in the batch b1 whose status is `in-batch` whose status is `pending` exists
    And no task of an item in the batch b1 whose status is `in-batch` whose status is `running` exists
    And no task of an item in the batch b1 whose status is `in-batch` whose status is `failed` exists
    And no review of the batch b1 holds a review finding whose triage is `fix now` whose status is `open` that cites an item whose status is `in-batch`
    And a task t1
    And the driver finishes the task t1
    And the batch b1 has the task t1
    When the batches service completes the request to finish the task t1
    Then the driver submits the batch b1

  @g401 @r401
  Scenario: A batch whose every task of an item still in it is done when an item is parked, with no open review finding to fix now of such an item, is submitted
    Given a batch b1
    And the status of the batch b1 is `building`
    And an item i1
    And the batch b1 holds the item i1
    And the status of the item i1 is not `needs-input`
    And no task of an item in the batch b1 whose status is `in-batch` whose status is `pending` exists
    And no task of an item in the batch b1 whose status is `in-batch` whose status is `running` exists
    And no task of an item in the batch b1 whose status is `in-batch` whose status is `failed` exists
    And no review of the batch b1 holds a review finding whose triage is `fix now` whose status is `open` that cites an item whose status is `in-batch`
    And an item i2
    And the driver parks the item i2
    And the batch b1 holds the item i2
    When the batches service completes the request to park the item i2
    Then the driver submits the batch b1

  @g402 @r402
  Scenario: A batch whose every task of an item still in it is done when a task is finished has each open review finding to fix now with no correction under way corrected
    Given a batch b1
    And the status of the batch b1 is `building`
    And no task of an item in the batch b1 whose status is `in-batch` whose status is `pending` exists
    And no task of an item in the batch b1 whose status is `in-batch` whose status is `running` exists
    And no task of an item in the batch b1 whose status is `in-batch` whose status is `failed` exists
    And a review r1
    And the batch b1 has the review r1
    And a review finding r2
    And the review r1 holds the review finding r2
    And the status of the review finding r2 is `open`
    And the triage of the review finding r2 is `fix now`
    And an item i1
    And the batch b1 holds the item i1
    And the review finding r2 cites the item i1
    And the status of the item i1 is not `needs-input`
    And no correction is for the review finding r2
    And a task t1
    And the driver finishes the task t1
    And the batch b1 has the task t1
    When the batches service completes the request to finish the task t1
    Then the driver corrects the review finding r2

  @g403 @r403
  Scenario: A batch whose every task of an item still in it is done when an item is parked has each open review finding to fix now with no correction under way corrected
    Given a batch b1
    And the status of the batch b1 is `building`
    And no task of an item in the batch b1 whose status is `in-batch` whose status is `pending` exists
    And no task of an item in the batch b1 whose status is `in-batch` whose status is `running` exists
    And no task of an item in the batch b1 whose status is `in-batch` whose status is `failed` exists
    And a review r1
    And the batch b1 has the review r1
    And a review finding r2
    And the review r1 holds the review finding r2
    And the status of the review finding r2 is `open`
    And the triage of the review finding r2 is `fix now`
    And an item i1
    And the batch b1 holds the item i1
    And the review finding r2 cites the item i1
    And the status of the item i1 is not `needs-input`
    And no correction is for the review finding r2
    And an item i2
    And the driver parks the item i2
    And the batch b1 holds the item i2
    When the batches service completes the request to park the item i2
    Then the driver corrects the review finding r2

  @g404 @r404
  Scenario: A review finding the driver has corrected keeps its correction as under way
    Given a review finding r1
    When the driver corrects the review finding r1
    Then the batches service keeps the correction c1
    And the correction c1 is for the review finding r1

  @g411 @r411
  Scenario: A resumed batch whose every task of an item still in it is done, with no open review finding to fix now of such an item, is submitted
    Given a batch b1
    And the status of the batch b1 is `building`
    And an item i1
    And the batch b1 holds the item i1
    And the status of the item i1 is not `needs-input`
    And no task of an item in the batch b1 whose status is `in-batch` whose status is `pending` exists
    And no task of an item in the batch b1 whose status is `in-batch` whose status is `running` exists
    And no task of an item in the batch b1 whose status is `in-batch` whose status is `failed` exists
    And no review of the batch b1 holds a review finding whose triage is `fix now` whose status is `open` that cites an item whose status is `in-batch`
    And the batches service resumes the batch b1
    When the batches service completes the request to resume the batch b1
    Then the driver submits the batch b1

  @g412 @r412
  Scenario: A resumed batch whose every task of an item still in it is done has each open review finding to fix now of such an item corrected
    Given a batch b1
    And the status of the batch b1 is `building`
    And no task of an item in the batch b1 whose status is `in-batch` whose status is `pending` exists
    And no task of an item in the batch b1 whose status is `in-batch` whose status is `running` exists
    And no task of an item in the batch b1 whose status is `in-batch` whose status is `failed` exists
    And a review r1
    And the batch b1 has the review r1
    And a review finding r2
    And the review r1 holds the review finding r2
    And the status of the review finding r2 is `open`
    And the triage of the review finding r2 is `fix now`
    And an item i1
    And the batch b1 holds the item i1
    And the review finding r2 cites the item i1
    And the status of the item i1 is not `needs-input`
    And the batches service resumes the batch b1
    When the batches service completes the request to resume the batch b1
    Then the driver corrects the review finding r2

  @g413 @r413
  Scenario: A batch another run holds refuses a second run, naming the run that holds it
    Given a batch b1
    And the status of the batch b1 is not `awaiting-merge`
    And a driving run d1
    And the driving run d1 holds the batch b1
    And the status of the driving run d1 is `running`
    When the person runs the batch b1
    Then the batches service refuses this request
    And the batches service names the driving run d1
    And the batches service names `batch held by another run`

  @g414 @r414
  Scenario: A building batch that no run holds is held by the run that starts
    Given a batch b1
    And the status of the batch b1 is `building`
    And no driving run holds the batch b1
    When the person runs the batch b1
    Then the batches service keeps the driving run d1
    And the driving run d1 holds the batch b1

  @g415 @r415
  Scenario: A batch in review that no run holds is held by the run that starts
    Given a batch b1
    And the status of the batch b1 is `in-review`
    And no driving run holds the batch b1
    When the person runs the batch b1
    Then the batches service keeps the driving run d1
    And the driving run d1 holds the batch b1

  @g416 @r416
  Scenario: The hold on a batch ends with its run
    Given a batch b1
    And a driving run d1
    And the driving run d1 holds the batch b1
    And the status of the driving run d1 is `running`
    When the driver ends the driving run d1
    Then the batches service sets the status of the driving run d1 to `ended`
    And the batches service keeps the batch b2
    And the driving run d1 does not hold the batch b2

  @g417 @r417
  Scenario: A batch held by a run that no longer runs is taken over
    Given a batch b1
    And the status of the batch b1 is not `awaiting-merge`
    And a driving run d1
    And the driving run d1 holds the batch b1
    And the status of the driving run d1 is `lost`
    And a driving run d2
    When the person runs the batch b1
    Then the batches service sets the status of the driving run d1 to `ended`
    And the batches service keeps the driving run d2
    And the driving run d2 holds the batch b1

  @g420 @r420
  Scenario: A batch run with the graph runner replies with the outcome its graph run ended with
    Given a batch b1
    And the status of the batch b1 is not `awaiting-merge`
    And the presence of `langgraph` is `installed`
    And a graph run g1
    And the batch b1 has the graph run g1
    And an operation outcome o1
    And the graph run g1 has the operation outcome o1
    When the person runs the batch b1 with the graph runner
    Then the batches service returns the operation outcome o1

  @g421 @r421
  Scenario: A batch run with the graph runner that has a proposed change names it
    Given a batch b1
    And the status of the batch b1 is not `awaiting-merge`
    And the presence of `langgraph` is `installed`
    And a graph run g1
    And the batch b1 has the graph run g1
    And an operation outcome o1
    And the graph run g1 has the operation outcome o1
    And a proposed change p1
    And the batch b1 has the proposed change p1
    When the person runs the batch b1 with the graph runner
    Then the batches service returns the operation outcome o1
    And the batches service names the proposed change p1

  @g422 @r422
  Scenario: A batch run with the graph runner where LangGraph is missing is refused, naming the package and the version the plugin pins
    Given a batch b1
    And the status of the batch b1 is not `awaiting-merge`
    And the presence of `langgraph` is `missing`
    When the person runs the batch b1 with the graph runner
    Then the batches service refuses this request
    And the batches service names `langgraph`
    And the batches service names the version v1
    And `langgraph` has the version v1
    And this plugin pins the version v1

  @g423 @r423
  Scenario: A batch run without the graph runner has no graph run
    Given a batch b1
    And a graph run g1
    And the batch b1 has the graph run g1
    When the person runs the batch b1 without the graph runner
    Then the batches service does not keep the graph run g1

  @g424 @r424
  Scenario: A batch merged keeps its run log for its measurement
    Given a run log r1
    And a batch b1
    And the batch b1 has the run log r1
    And a proposed change p1
    And the batch b1 has the proposed change p1
    When the person merges the proposed change p1
    Then the batches service keeps the run log r1

  @g425 @r425
  Scenario: A batch abandoned keeps its run log for its measurement
    Given a run log r1
    And a batch b1
    And the batch b1 has the run log r1
    When the person abandons the batch b1
    Then the batches service keeps the run log r1

  @g427 @r427
  Scenario: A task finishes with a test invocation that begins with a variable
    Given a task t1
    And an item i1
    And the item i1 has the task t1
    And the status of the task t1 is `running`
    And a scenario s1
    And the item i1 has the scenario s1
    And a workspace w1
    And the task t1 has the workspace w1
    And the scenario s1 succeeds in the workspace w1
    And the workspace w1 holds no virtual environment
    And a virtual environment v1
    And this base checkout holds the virtual environment v1
    And a variable v2
    And a test invocation t2
    And the test invocation t2 holds the variable v2
    And a settings file s2
    And the settings file s2 holds the test invocation t2
    And a session s3
    When the session s3 finishes the task t1
    Then the batches service sets the status of the task t1 to `done`

  @g428 @r428
  Scenario: A batch whose run of the graph ends refused says to carry it on by the batch workflow, and no run holds it
    Given a batch b1
    And the status of the batch b1 is not `awaiting-merge`
    And the status of the batch b1 is not `abandoned`
    And the presence of `langgraph` is `installed`
    And a graph run g1
    And the batch b1 has the graph run g1
    And the ending of the graph run g1 is `refused`
    When the person runs the batch b1 with the graph runner
    Then the batches service returns the driving instruction d1
    And the chosen driver of the driving instruction d1 is `batch workflow`
    And the batches service keeps the driving run d2
    And the status of the driving run d2 is `ended`

  @g429 @r429
  Scenario: A batch whose run of the graph breaks says to carry it on by the batch workflow, and no run holds it
    Given a batch b1
    And the status of the batch b1 is not `awaiting-merge`
    And the status of the batch b1 is not `abandoned`
    And the presence of `langgraph` is `installed`
    And a graph run g1
    And the batch b1 has the graph run g1
    And the ending of the graph run g1 is `broken`
    When the person runs the batch b1 with the graph runner
    Then the batches service returns the driving instruction d1
    And the chosen driver of the driving instruction d1 is `batch workflow`
    And the batches service keeps the driving run d2
    And the status of the driving run d2 is `ended`

  @g430 @r430
  Scenario: A batch started where the settings choose the graph runner says to run it with the graph runner, and how
    Given a driver setting d1
    And a settings file s1
    And the settings file s1 holds the driver setting d1
    And the chosen driver of the driver setting d1 is `graph runner`
    And a batch b1
    When the person opens the batch b1
    Then the batches service returns the driving instruction d2
    And the chosen driver of the driving instruction d2 is `graph runner`

  @g431 @r431
  Scenario: A batch started where the settings choose the batch workflow says to run it by the batch workflow, and how
    Given a driver setting d1
    And a settings file s1
    And the settings file s1 holds the driver setting d1
    And the chosen driver of the driver setting d1 is `batch workflow`
    And a batch b1
    When the person opens the batch b1
    Then the batches service returns the driving instruction d2
    And the chosen driver of the driving instruction d2 is `batch workflow`

  @g432 @r432
  Scenario: A task whose finish is refused for a changelog entry mentioning a retired name, at most twice in a row, is repaired
    Given a task t1
    And a batch b1
    And the batch b1 has the task t1
    And a refused finish r3
    And the task t1 has the refused finish r3
    And a refused finish r4
    And the task t1 has the refused finish r4
    And a changelog entry c1
    And the task t1 has the changelog entry c1
    And a retired name r1
    And the changelog entry c1 mentions the retired name r1
    And the driver finishes the task t1
    When the batches service refuses the request to finish the task t1 with the `changelog entry mentioning a retired name` reason
    Then the task t1 has the refused finish r5
    And the batch b1 has the batch brief b2
    And the driver repairs the task t1 with the changelog entry c1 and the refused finish r5 and the batch brief b2

  @g434 @r434
  Scenario: A batch opened keeps a brief whose test invocations hold no variable and name each task's workspace
    Given an item i1
    And the status of the item i1 is `ready`
    And a requirement r1
    And the item i1 holds the requirement r1
    And the item i1 meets this readiness bar
    And a batch b1
    And a test invocation t1
    And a batch brief b2
    And a workspace w1
    And a test invocation t2
    And a variable v1
    When the person opens the batch b1
    Then the test invocation t1 holds no variable
    And the batches service keeps the batch brief b2
    And the batch brief b2 holds the test invocation t1
    And the batch b1 has the task t3
    And the task t3 has the workspace w1
    And the batches service keeps the test invocation t2
    And the batch brief b2 holds the test invocation t2
    And the test invocation t2 holds the workspace w1

  @g435 @r435
  Scenario: A task finishes with a test invocation that names the base checkout's virtual environment
    Given a task t1
    And an item i1
    And the item i1 has the task t1
    And the status of the task t1 is `running`
    And a scenario s1
    And the item i1 has the scenario s1
    And a workspace w1
    And the task t1 has the workspace w1
    And the scenario s1 succeeds in the workspace w1
    And the workspace w1 holds no virtual environment
    And a virtual environment v1
    And this base checkout holds the virtual environment v1
    And a test invocation t2
    And the test invocation t2 holds the virtual environment v1
    And a settings file s2
    And the settings file s2 holds the test invocation t2
    And a session s3
    When the session s3 finishes the task t1
    Then the batches service sets the status of the task t1 to `done`

  @g436 @r436
  Scenario: A batch opened keeps a brief whose test invocation names the base checkout's virtual environment
    Given an item i1
    And the status of the item i1 is `ready`
    And a requirement r1
    And the item i1 holds the requirement r1
    And the item i1 meets this readiness bar
    And a virtual environment v1
    And this base checkout holds the virtual environment v1
    And a batch b1
    And a test invocation t1
    And a batch brief b2
    When the person opens the batch b1
    Then the test invocation t1 holds the virtual environment v1
    And the batches service keeps the batch brief b2
    And the batch brief b2 holds the test invocation t1

  @g437 @r437
  Scenario: A task whose changelog entry mentions a retired name is not finished, naming the retired name and the changelog entry mentioning a retired name reason
    Given an item i1
    And a batch b1
    And the batch b1 holds the item i1
    And the status of the item i1 is `in-batch`
    And a task t1
    And the item i1 has the task t1
    And the status of the task t1 is `running`
    And a changelog entry c1
    And the task t1 has the changelog entry c1
    And a retired name r1
    And the changelog entry c1 mentions the retired name r1
    And a session s1
    When the session s1 finishes the task t1 with the batch b1
    Then the batches service refuses this request
    And the batches service names the retired name r1
    And the batches service names the changelog entry c1
    And the batches service names `changelog entry mentioning a retired name`

  @g438 @r438
  Scenario: A task whose kept change adds a finding of an analysis tool to a Python file is not finished, naming the finding and the Python file adding a finding reason
    Given an item i1
    And a batch b1
    And the batch b1 holds the item i1
    And the status of the item i1 is `in-batch`
    And a task t1
    And the item i1 has the task t1
    And the status of the task t1 is `running`
    And a workspace w1
    And the task t1 has the workspace w1
    And a kept change k1
    And the workspace w1 holds the kept change k1
    And a Python file p1
    And the kept change k1 touches the Python file p1
    And a finding f1
    And an analysis tool a1
    And the analysis tool a1 has the finding f1
    And the Python file p1 adds the finding f1
    And a layout rule l1
    And a settings file s1
    And the settings file s1 holds the layout rule l1
    And the workspace w1 holds the settings file s1
    And a session s2
    When the session s2 finishes the task t1 with the batch b1
    Then the batches service refuses this request
    And the batches service names the finding f1
    And the batches service names the Python file p1
    And the batches service names `Python file adding a finding`

  @g439 @r439
  Scenario: A task whose kept change touches a Python file that held a finding before it and adds none is finished
    Given an item i1
    And a batch b1
    And the batch b1 holds the item i1
    And the status of the item i1 is `in-batch`
    And a task t1
    And the item i1 has the task t1
    And the status of the task t1 is `running`
    And a workspace w1
    And the task t1 has the workspace w1
    And a kept change k1
    And the workspace w1 holds the kept change k1
    And a Python file p1
    And the kept change k1 touches the Python file p1
    And a finding f1
    And an analysis tool a1
    And the analysis tool a1 has the finding f1
    And the Python file p1 holds the finding f1
    And the Python file p1 adds no finding
    And a layout rule l1
    And a settings file s1
    And the settings file s1 holds the layout rule l1
    And the workspace w1 holds the settings file s1
    And no scenario breaks in the workspace w1
    And a session s2
    When the session s2 finishes the task t1 with the batch b1
    Then the batches service sets the status of the task t1 to `done`

  @g440 @r440
  Scenario: A task whose Python file adds a finding and whose chore breaks is not finished, naming both with their reasons
    Given an item i1
    And a batch b1
    And the batch b1 holds the item i1
    And the status of the item i1 is `in-batch`
    And a task t1
    And the item i1 has the task t1
    And the status of the task t1 is `running`
    And a chore c1
    And the item i1 holds the chore c1
    And a workspace w1
    And the task t1 has the workspace w1
    And the chore c1 breaks in the workspace w1
    And a kept change k1
    And the workspace w1 holds the kept change k1
    And a Python file p1
    And the kept change k1 touches the Python file p1
    And a finding f1
    And an analysis tool a1
    And the analysis tool a1 has the finding f1
    And the Python file p1 adds the finding f1
    And a layout rule l1
    And a settings file s1
    And the settings file s1 holds the layout rule l1
    And the workspace w1 holds the settings file s1
    And a session s2
    When the session s2 finishes the task t1 with the batch b1
    Then the batches service refuses this request
    And the batches service names the finding f1
    And the batches service names the Python file p1
    And the batches service names `Python file adding a finding`
    And the batches service names the chore c1
    And the batches service names `chore breaking`

  @g441 @r441
  Scenario: A task whose finish is refused for a Python file adding a finding, at most twice in a row, is repaired with its refused finishes and the batch brief
    Given a task t1
    And a batch b1
    And the batch b1 has the task t1
    And a refused finish r2
    And the task t1 has the refused finish r2
    And a refused finish r3
    And the task t1 has the refused finish r3
    And the driver finishes the task t1
    When the batches service refuses the request to finish the task t1 with the `Python file adding a finding` reason
    Then the task t1 has the refused finish r4
    And the batch b1 has the batch brief b2
    And the driver repairs the task t1 with the refused finish r4 and the batch brief b2

  @g442 @r442
  Scenario: A batch opened keeps a brief with no lint check and no audit check, which finishing a task runs itself
    Given an item i1
    And the status of the item i1 is `ready`
    And the item i1 meets this readiness bar
    And a batch b1
    And a lint check l1
    And an audit check a1
    And the batch brief b2 holds the audit check a1
    When the person opens the batch b1
    Then the batches service keeps the batch brief b2
    And the batch brief b2 holds no lint check
    And the batches service does not keep the audit check a1

  @g443 @r443
  Scenario: A task whose item's scenario has a step with no handler is not finished, naming the step and the step with no handler reason
    Given an item i1
    And a batch b1
    And the batch b1 holds the item i1
    And the status of the item i1 is `in-batch`
    And a task t1
    And the item i1 has the task t1
    And the status of the task t1 is `running`
    And a scenario s1
    And the item i1 has the scenario s1
    And a step s2
    And the step s2 has no handler
    And the scenario s1 has the step s2
    And a session s3
    When the session s3 finishes the task t1 with the batch b1
    Then the batches service refuses this request
    And the batches service names the step s2
    And the batches service names `step with no handler`

  @g444 @r444
  Scenario: A task whose Python file exceeds the size limit and whose scenario breaks is not finished, naming both with their reasons
    Given an item i1
    And a batch b1
    And the batch b1 holds the item i1
    And the status of the item i1 is `in-batch`
    And a task t1
    And the item i1 has the task t1
    And the status of the task t1 is `running`
    And a workspace w1
    And the task t1 has the workspace w1
    And a kept change k1
    And the workspace w1 holds the kept change k1
    And a Python file p1
    And the kept change k1 touches the Python file p1
    And the Python file p1 exceeds `300`
    And a size rule s2
    And a settings file s1
    And the settings file s1 holds the size rule s2
    And the workspace w1 holds the settings file s1
    And a scenario s3
    And the item i1 has the scenario s3
    And the scenario s3 breaks in the workspace w1
    And a session s4
    When the session s4 finishes the task t1 with the batch b1
    Then the batches service refuses this request
    And the batches service names the Python file p1
    And the batches service names `Python file exceeding the size limit`
    And the batches service names the scenario s3
    And the batches service names the failure f1
    And the scenario s3 has the failure f1
    And the batches service names `breaking scenario`

  @g445 @r445
  Scenario: A task whose finish is refused for a step with no handler, at most twice in a row, is repaired with its refused finishes and the batch brief
    Given a task t1
    And a batch b1
    And the batch b1 has the task t1
    And a refused finish r2
    And the task t1 has the refused finish r2
    And a refused finish r3
    And the task t1 has the refused finish r3
    And the driver finishes the task t1
    When the batches service refuses the request to finish the task t1 with the `step with no handler` reason
    Then the task t1 has the refused finish r4
    And the batch b1 has the batch brief b2
    And the driver repairs the task t1 with the refused finish r4 and the batch brief b2

  @g446 @r446
  Scenario: A ready item whose new line's scenario passes on the lay is reopened
    Given an item i1
    And the status of the item i1 is `ready`
    And the item i1 meets this readiness bar
    And a requirement r1
    And the item i1 holds the requirement r1
    And the requirement r1 retires no requirement id
    And a scenario s1
    And the item i1 has the scenario s1
    And a requirement id r2
    And the requirement r1 has the requirement id r2
    And the scenario s1 refers to the requirement id r2
    And a workspace w1
    And a batch b1
    And the batch b1 has the workspace w1
    And the scenario s1 succeeds in the workspace w1
    When the person opens the batch b1
    Then the batches service reopens the item i1
    And the batches service names the scenario s1

  @g447 @r447
  Scenario: A ready item given back at opening because its scenario passes on the lay frees its share of the review limit for each item it displaces
    Given an item i1
    And the status of the item i1 is `ready`
    And the item i1 meets this readiness bar
    And a requirement r1
    And the item i1 holds the requirement r1
    And the requirement r1 retires no requirement id
    And a scenario s1
    And the item i1 has the scenario s1
    And a requirement id r2
    And the requirement r1 has the requirement id r2
    And the scenario s1 refers to the requirement id r2
    And a workspace w1
    And a batch b1
    And the batch b1 has the workspace w1
    And the scenario s1 succeeds in the workspace w1
    And an item i2
    And the item i1 displaces the item i2
    And the status of the item i2 is `ready`
    And the item i2 meets this readiness bar
    And the item i2 has no dependency
    And the item i2 does not exceed the review limit
    When the person opens the batch b1
    Then the batches service allocates the item i2

  @g448 @r448
  Scenario: A ready item given back at opening because a requirement of it violates a rule frees its share of the review limit for each item it displaces
    Given an item i1
    And the status of the item i1 is `ready`
    And the item i1 meets this readiness bar
    And a requirement r1
    And the item i1 has the requirement r1
    And a rule r2
    And the requirement r1 violates the rule r2
    And an item i2
    And the item i1 displaces the item i2
    And the status of the item i2 is `ready`
    And the item i2 meets this readiness bar
    And the item i2 has no dependency
    And the item i2 does not exceed the review limit
    And a batch b1
    When the person opens the batch b1
    Then the batches service allocates the item i2

  @g449 @r449
  Scenario: A ready item given back at opening with an item it depends on frees its share of the review limit for each item it displaces
    Given an item i1
    And the status of the item i1 is `ready`
    And the item i1 meets this readiness bar
    And a requirement r1
    And the item i1 has the requirement r1
    And a rule r2
    And the requirement r1 violates the rule r2
    And a dependency d1
    And the dependency d1 is on the item i1
    And the dependency d1 exists
    And an item i2
    And the item i2 has the dependency d1
    And the status of the item i2 is `ready`
    And the item i2 meets this readiness bar
    And an item i3
    And the item i2 displaces the item i3
    And the status of the item i3 is `ready`
    And the item i3 meets this readiness bar
    And the item i3 has no dependency
    And the item i3 does not exceed the review limit
    And a batch b1
    When the person opens the batch b1
    Then the batches service allocates the item i3

  @g450 @r450
  Scenario: A ready item whose every line retires a requirement is not reopened when the scenario of a line that retires a requirement of another capability passes on the lay
    Given an item i1
    And the status of the item i1 is `ready`
    And the item i1 meets this readiness bar
    And a requirement r5
    And the requirement r5 retires no requirement id
    And the item i1 does not hold the requirement r5
    And a requirement r1
    And a capability c1
    And the capability c1 has the requirement r1
    And the item i1 holds the requirement r1
    And a scenario s1
    And the item i1 has the scenario s1
    And a requirement id r2
    And the requirement r1 has the requirement id r2
    And the scenario s1 refers to the requirement id r2
    And a workspace w1
    And a batch b1
    And the batch b1 has the workspace w1
    And the scenario s1 succeeds in the workspace w1
    And a requirement r3
    And a capability c2
    And the capability c2 has the requirement r3
    And a requirement id r4
    And the requirement r3 has the requirement id r4
    And the requirement r1 retires the requirement id r4
    When the person opens the batch b1
    Then the batches service does not reopen the item i1

  @g451 @r451
  Scenario: A batch whose review's conclude is refused once for its reply has the review mended, told every slip in the reply
    Given a refused conclude r5
    And a batch b1
    And the batch b1 has the refused conclude r5
    And a review folder r1
    And the batch b1 has the review folder r1
    And a reply r2
    And a findings file f1
    And the findings file f1 holds the reply r2
    And the review folder r1 holds the findings file f1
    And a review r4
    And the batches service concludes the review r4
    And the batch b1 has the review r4
    And a slip s1
    And the reply r2 holds the slip s1
    And a slip s2
    And the reply r2 holds the slip s2
    And a slip s3
    And the reply r2 does not hold the slip s3
    When the reviews service refuses the request to conclude the review r4 with the `reply outside the findings form` reason
    Then the driver mends the review r4 with the slip s1
    And the driver mends the review r4 with the slip s2
    And the driver does not mend the review r4 with the slip s3

  @g452 @r452
  Scenario: A batch whose review's conclude is refused twice in a row for its reply has its proposed change reviewed again
    Given a refused conclude r3
    And a batch b1
    And the batch b1 has the refused conclude r3
    And a refused conclude r4
    And the batch b1 has the refused conclude r4
    And a review r2
    And the batches service concludes the review r2
    And the batch b1 has the review r2
    When the reviews service refuses the request to conclude the review r2 with the `reply outside the findings form` reason
    Then the driver reviews the proposed change p1
    And the batch b1 has the proposed change p1

  @g453 @r453
  Scenario: A review mended is concluded
    Given a review r2
    And the driver mends the review r2
    And a batch b1
    And the batch b1 has the review r2
    When the reviews service completes the request to mend the review r2 and returns a review r3
    Then the driver concludes the review r3

  @g454 @r454
  Scenario: A batch whose review's mend fails has its proposed change reviewed again
    Given a review r2
    And the driver mends the review r2
    And a batch b1
    And the batch b1 has the review r2
    When the reviews service fails the request to mend the review r2
    Then the driver reviews the proposed change p1
    And the batch b1 has the proposed change p1

  @g455 @r455
  Scenario: A batch run with the graph runner where the specification holds no graph declaration of the operation runs the graph the plugin ships (case 1)
    Given a batch b1
    And the status of the batch b1 is `building`
    And the presence of `langgraph` is `installed`
    And a shipped graph s1
    And an operation o1
    And the shipped graph s1 is for the operation o1
    And the shipped graph s1 exists
    And no graph declaration in this specification is for the operation o1
    When the person runs the batch b1 with the graph runner
    Then the batches service keeps the graph run g1
    And the shipped graph s1 has the graph run g1

  @g455 @r455
  Scenario: A batch run with the graph runner where the specification holds no graph declaration of the operation runs the graph the plugin ships (case 2)
    Given a batch b1
    And the status of the batch b1 is `in-review`
    And the presence of `langgraph` is `installed`
    And a shipped graph s1
    And an operation o1
    And the shipped graph s1 is for the operation o1
    And the shipped graph s1 exists
    And no graph declaration in this specification is for the operation o1
    When the person runs the batch b1 with the graph runner
    Then the batches service keeps the graph run g1
    And the shipped graph s1 has the graph run g1

  @g456 @r456
  Scenario: A building batch run with the graph runner where the specification holds the graph declaration of the operation has its graph compiled for its base revision and run
    Given a batch b1
    And the status of the batch b1 is `building`
    And the presence of `langgraph` is `installed`
    And a graph declaration g1
    And an operation o1
    And the graph declaration g1 is for the operation o1
    And this specification holds the graph declaration g1
    And a shipped graph s1
    And the shipped graph s1 is for the operation o1
    And the shipped graph s1 exists
    When the person runs the batch b1 with the graph runner
    Then the batch b1 has the base revision b2
    And the batches service keeps the compiled graph c1
    And the compiled graph c1 is for the base revision b2
    And the batches service keeps the graph run g2
    And the compiled graph c1 has the graph run g2

  @g457 @r457
  Scenario: A batch in review run with the graph runner where the specification holds the graph declaration of the operation has its graph compiled for its base revision and run
    Given a batch b1
    And the status of the batch b1 is `in-review`
    And the presence of `langgraph` is `installed`
    And a graph declaration g1
    And an operation o1
    And the graph declaration g1 is for the operation o1
    And this specification holds the graph declaration g1
    And a shipped graph s1
    And the shipped graph s1 is for the operation o1
    And the shipped graph s1 exists
    When the person runs the batch b1 with the graph runner
    Then the batch b1 has the base revision b2
    And the batches service keeps the compiled graph c1
    And the compiled graph c1 is for the base revision b2
    And the batches service keeps the graph run g2
    And the compiled graph c1 has the graph run g2

  @g458 @r458
  Scenario: A batch started where the settings choose no driver and LangGraph is installed says to run it with the graph runner, and how
    Given no settings file holds a driver setting
    And the presence of `langgraph` is `installed`
    And a batch b1
    When the person opens the batch b1
    Then the batches service returns the driving instruction d1
    And the chosen driver of the driving instruction d1 is `graph runner`

  @g459 @r459
  Scenario: A batch started where the settings choose no driver and LangGraph is missing says to run it by the batch workflow, and how, naming the package and the version the plugin pins
    Given no settings file holds a driver setting
    And the presence of `langgraph` is `missing`
    And a batch b1
    When the person opens the batch b1
    Then the batches service returns the driving instruction d1
    And the chosen driver of the driving instruction d1 is `batch workflow`
    And the batches service names `langgraph`
    And the batches service names the version v1
    And `langgraph` has the version v1
    And this plugin pins the version v1

  @g460 @r460
  Scenario: A task whose own workspace breaks a scenario of no item in the batch is repaired with the scenario and its failure, when the batch's submit is refused for it the first time in a row
    Given a refused submit r2
    And a batch b1
    And the batch b1 has the refused submit r2
    And a workspace w1
    And the batch b1 has the workspace w1
    And a scenario s1
    And the scenario s1 breaks in the workspace w1
    And no scenario of an item in the batch b1 breaks in the workspace w1
    And an item i1
    And the batch b1 holds the item i1
    And the status of the item i1 is `in-batch`
    And a task t1
    And the item i1 has the task t1
    And a workspace w2
    And the task t1 has the workspace w2
    And the scenario s1 breaks in the workspace w2
    And the batches service submits the batch b1
    And a task t2
    And a workspace w3
    And the scenario s1 does not break in the workspace w3
    And the task t2 has the workspace w3
    When the batches service refuses the request to submit the batch b1 with the `breaking scenario` reason
    Then the scenario s1 has the failure f1
    And the batch b1 has the batch brief b2
    And the driver repairs the task t1 with the scenario s1 and the failure f1 and the batch brief b2
    And the driver does not repair the task t2

  @g461 @r461
  Scenario: The last task of a batch is repaired, with the batch's branch, for a scenario of no item in the batch that breaks in the batch's workspace and in no task's own, a fault of the tasks together
    Given a refused submit r2
    And a batch b1
    And the batch b1 has the refused submit r2
    And a workspace w1
    And the batch b1 has the workspace w1
    And a scenario s1
    And the scenario s1 breaks in the workspace w1
    And no scenario of an item in the batch b1 breaks in the workspace w1
    And the scenario s1 breaks in no workspace of a task of the batch b1
    And an item i1
    And the batch b1 holds the item i1
    And the status of the item i1 is `in-batch`
    And a task t1
    And the item i1 has the task t1
    And the status of the task t1 is `done`
    And no task of the batch b1 follows no task of the batch b1
    And the batches service submits the batch b1
    And a kept change k1
    And the batch b1 has the kept change k1
    And a kept change k2
    And the batch b1 has the kept change k2
    And a kept change k3
    And the batch b1 does not have the kept change k3
    When the batches service refuses the request to submit the batch b1 with the `breaking scenario` reason
    Then the batch b1 has the workspace w1
    And the workspace w1 holds the kept change k1
    And the workspace w1 holds the kept change k2
    And the workspace w1 does not hold the kept change k3
    And the batches service keeps the workspace w1
    And the scenario s1 has the failure f1
    And the workspace w1 has the branch b2
    And the batch b1 has the batch brief b3
    And the driver repairs the task t1 with the scenario s1 and the failure f1 and the branch b2 and the batch brief b3

  @g462 @r462
  Scenario: A building batch monitored gives each task's agent time so far and the batch's cost so far
    Given a batch b1
    And the status of the batch b1 is `building`
    And a task t1
    And the batch b1 has the task t1
    And an agent time a1
    And the task t1 has the agent time a1
    And a cost c1
    And the batch b1 has the cost c1
    When the person monitors the batch b1
    Then the batches service returns the task t1
    And the batches service returns the agent time a1
    And the batches service returns the cost c1

  @g463 @r463
  Scenario: A task finished runs each test that reads a file its kept change touches
    Given an item i1
    And a batch b1
    And the batch b1 holds the item i1
    And the status of the item i1 is `in-batch`
    And a task t1
    And the item i1 has the task t1
    And the status of the task t1 is `running`
    And a workspace w1
    And the task t1 has the workspace w1
    And a kept change k1
    And the workspace w1 holds the kept change k1
    And a file f1
    And the kept change k1 touches the file f1
    And a test t2
    And the test t2 reads the file f1
    And a scenario s1
    And the item i1 has the scenario s1
    And the scenario s1 succeeds in the workspace w1
    And a session s2
    When the session s2 finishes the task t1 with the batch b1
    Then the batches service sets the status of the task t1 to `done`
    And the batches service keeps the test run t3
    And the task t1 has the test run t3
    And the test run t3 selects the test t2

  @g464 @r464
  Scenario: A task whose kept change touches a file that a breaking test reads is not finished, naming the test and the breaking scenario reason
    Given an item i1
    And a batch b1
    And the batch b1 holds the item i1
    And the status of the item i1 is `in-batch`
    And a task t1
    And the item i1 has the task t1
    And the status of the task t1 is `running`
    And a workspace w1
    And the task t1 has the workspace w1
    And a kept change k1
    And the workspace w1 holds the kept change k1
    And a file f1
    And the kept change k1 touches the file f1
    And a test t2
    And the test t2 reads the file f1
    And the test t2 breaks
    And a session s1
    When the session s1 finishes the task t1 with the batch b1
    Then the batches service refuses this request
    And the batches service names the test t2
    And the batches service names `breaking scenario`

  @g465 @r465
  Scenario: A task whose finish is refused for a breaking test that reads a file its kept change touches, at most twice in a row, is repaired with its refused finishes and the batch brief
    Given a task t1
    And a batch b1
    And the batch b1 has the task t1
    And a refused finish r2
    And the task t1 has the refused finish r2
    And a refused finish r3
    And the task t1 has the refused finish r3
    And a workspace w1
    And the task t1 has the workspace w1
    And a kept change k1
    And the workspace w1 holds the kept change k1
    And a file f1
    And the kept change k1 touches the file f1
    And a test t2
    And the test t2 reads the file f1
    And the test t2 breaks
    And the driver finishes the task t1
    When the batches service refuses the request to finish the task t1 with the `breaking scenario` reason
    Then the task t1 has the refused finish r4
    And the batch b1 has the batch brief b2
    And the driver repairs the task t1 with the refused finish r4 and the batch brief b2
