---
id: capability/missingmass.io/shopsystem/shopsystem-bdd/measurement
kind: capability
title: Measurement
narrator: the person
group: service
module: measurement
specifies: service measurement
language: codified-2
retired: [g4, r4, g8, r8, g1, r1, g12, r12, r29]
unbuilt: [r40]
---

# Measurement

## Purpose
What a batch cost and what it found: measured once merged, compared with another, and defects reported against its
items.

## Behaviour

### [r2] A batch measured keeps its review findings by grade
When the person measures a batch that has a proposed change, the measurement service shall keep a measurement of the batch and return the number of review findings on the proposed change whose grade is `Critical`, the number of review findings on the proposed change whose grade is `Important` and the number of review findings on the proposed change whose grade is `Minor`.

### [r3] A defect reported in a delivered item is kept for its batch
While an item in a batch is `delivered`, when the person reports a defect in the item, the measurement service shall keep a defect for the batch that the item has.

### [r5] A measurement viewed gives the round trips of a stage row
When the person views a measurement that has a stage row that has a round trip, the measurement service shall return the number of round trips of the stage row, every stage row of the measurement and the total row of the measurement.
Restates: batch-measurement#r44@0.29, batch-measurement#r54@0.29.

```given
the measurement `m1` holds:
  {"stages": [{"work-item": "cart-1", "stage": "research", "agent": "researcher", "session": "s-1", "turns": 14, "round_trips": 7}], "work_items": [], "totals": {"stages": 1, "sessions": 1, "turns": 14, "round_trips": 7}}
```

### [r6] A measurement viewed gives no round trip of a stage row that has none
When the person views a measurement that has a stage row that has no round trip, the measurement service shall return every stage row of the measurement and not return a round trip.
Restates: batch-measurement#r56@0.29.

```given
the measurement `m2` holds:
  {"stages": [{"work-item": "cart-1", "stage": "research", "agent": "researcher", "session": "s-1", "turns": 14}], "work_items": [], "totals": {"stages": 1, "sessions": 1, "turns": 14}}
```

### [r7] A measurement viewed gives the tool uses, dispatches and compactions of a session row
When the person views a measurement that has a session row, the measurement service shall return the number of tool uses of the session row, every dispatch of the session row and the number of compactions of the session row.
Restates: batch-measurement#r61@0.29.

```given
the measurement `m3` holds:
  {"stages": [], "work_items": [], "totals": {"stages": 0, "sessions": 0}, "sessions": [{"session": "s-9", "started": null, "dispatched_by": null, "output_tokens": 9000, "new_input_tokens": 4000, "cache_read_tokens": 80000, "round_trips": 6, "tool_uses": {"Bash": 2}, "dispatched": ["s-11"], "compactions": 1}]}
```

### [r9] A measurement compared gives its tool uses and compactions
When the person compares a measurement that has a session row, the measurement service shall return the number of tool uses in the measurement and the number of compactions in the measurement.
Restates: batch-measurement#r62@0.29.

```given
the measurement `m3` holds:
  {"stages": [], "work_items": [], "totals": {"stages": 0, "sessions": 0}, "sessions": [{"session": "s-9", "started": null, "dispatched_by": null, "output_tokens": 9000, "new_input_tokens": 4000, "cache_read_tokens": 80000, "round_trips": 6, "tool_uses": {"Bash": 2}, "dispatched": ["s-11"], "compactions": 1}]}
```

### [r10] A batch compared with another batch gives their measurements and a ratio
When the person compares a batch with another batch, the measurement service shall return two measurements and a ratio.

### [r11] A measurement compared with another measurement gives their total rows and a ratio
When the person compares a measurement with another measurement, the measurement service shall return two total rows and a ratio.

```given
the measurement `m1` holds:
  {"stages": [{"work-item": "cart-1", "stage": "research", "agent": "researcher", "session": "s-1", "turns": 14, "round_trips": 7}], "work_items": [], "totals": {"stages": 1, "sessions": 1, "turns": 14, "round_trips": 7}}
the measurement `m3` holds:
  {"stages": [], "work_items": [], "totals": {"stages": 0, "sessions": 0}, "sessions": [{"session": "s-9", "started": null, "dispatched_by": null, "output_tokens": 9000, "new_input_tokens": 4000, "cache_read_tokens": 80000, "round_trips": 6, "tool_uses": {"Bash": 2}, "dispatched": ["s-11"], "compactions": 1}]}
```

### [r13] A batch's opening time is kept by phase
While a batch is `merged`, when the person measures the batch, the measurement service shall keep a measurement of the batch and return the wall time of the batch, the session time of the batch, the tokens of the batch, the cost of every role of the batch, the duration of every test run of the measurement, the opening time of the measurement and the duration of every opening phase of the measurement.

### [r14] A batch measured gives the cost of its start-up and of each digression, and the wait from each review's end to its record
When the person measures a batch, the measurement service shall keep a measurement of the batch and return the cost of the start-up of the batch, the cost of every digression of the batch and the duration of every review wait of the measurement.

### [r15] A batch measured counts each dispatch whose description does not name the batch as a digression
While a batch has a dispatch that has a dispatch description that does not mention the batch, when the person measures the batch, the measurement service shall keep a measurement of the batch and return the digression of the dispatch.

### [r16] An operational review of the batches since a batch gives the trend of each cost, time and signal and names its outliers
When the person reviews the batches since a batch, the measurement service shall keep an operational review and return the trend of the cost of every role of the operational review, the trend of the wall time of the operational review, the trend of the session time of the operational review, the trend of the agent time of every role of the operational review, the trend of the agent time of every agent type of the operational review, the trend of the duration of every test run of the operational review, the trend of the opening time of the operational review, the trend of the duration of every opening phase of the operational review, the trend of the duration of every tool run of the operational review, the trend of every signal of the operational review and every outlier of the operational review.

### [r17] A batch measured gives the agent model of each agent role it ran with
While a settings file holds an agent role that has an agent model, when the person measures a batch, the measurement service shall keep a measurement of the batch and return the agent model of the agent role.

### [r18] A batch measured counts a build of its run log as implementing
While a batch has a run log that holds a node run whose agent operation is `build`, when the person measures the batch, the measurement service shall keep a measurement of the batch, keep the node run in a role whose activity is `implementing` and return the cost of the role.

### [r19] A batch measured counts a repair of its run log as implementing
While a batch has a run log that holds a node run whose agent operation is `repair`, when the person measures the batch, the measurement service shall keep a measurement of the batch, keep the node run in a role whose activity is `implementing` and return the cost of the role.

### [r20] A batch measured counts a look at a failure of its run log as implementing
While a batch has a run log that holds a node run whose agent operation is `look at`, when the person measures the batch, the measurement service shall keep a measurement of the batch, keep the node run in a role whose activity is `implementing` and return the cost of the role.

### [r21] A batch measured counts a correction of its run log as fixing
While a batch has a run log that holds a node run whose agent operation is `correct`, when the person measures the batch, the measurement service shall keep a measurement of the batch, keep the node run in a role whose activity is `fixing` and return the cost of the role.

### [r22] A batch measured counts a review of its run log as review
While a batch has a run log that holds a node run whose agent operation is `review`, when the person measures the batch, the measurement service shall keep a measurement of the batch, keep the node run in a role whose activity is `review` and return the cost of the role.

### [r23] A batch measured counts no node run of its run log as a digression
While a batch has a run log that holds a node run, when the person measures the batch, the measurement service shall keep a measurement of the batch and not return a digression of the node run.

### [r25] A batch with no run log is measured as run by the workflow
While a batch has no run log, when the person measures the batch, the measurement service shall keep a measurement of the batch whose batch driver is `workflow`.

### [r26] A batch with a run log is measured as run by the graph runner
While a batch has a run log, when the person measures the batch, the measurement service shall keep a measurement of the batch whose batch driver is `graph runner`.

### [r27] The failed tests listed give each one's batch, test, first error line, operation and commit
While a batch has a test failure, when the person lists the failures, the measurement service shall return the batch, the test of the test failure, the error line of the test failure, the batch operation of the test failure and the kept change of the test failure.

### [r28] A failed test that passed later on the same commit is listed as a failure that is no fault
While a test failure has a test and the test failure has a kept change and the test passes later on the kept change, when the person lists the failures, the measurement service shall return the test failure whose later pass is `same commit`.

### [r30] A failed test that has not passed since is listed so
While a test failure has a test and the test passes later on no kept change, when the person lists the failures, the measurement service shall return the test failure whose later pass is `no commit`.

### [r31] A failed test that passed later on another commit of the same content is listed as one that passed on the same commit
While a test failure has a test and the test failure has a kept change and the test passes later on another kept change that matches the kept change, when the person lists the failures, the measurement service shall return the test failure whose later pass is `same commit`.

### [r32] A failed test that passed later only on a commit of other content is listed so
While a test failure has a test and the test failure has a kept change and the test does not pass later on the kept change and the test passes later on no kept change that matches the kept change and the test passes later on another kept change, when the person lists the failures, the measurement service shall return the test failure whose later pass is `another commit`.

### [r33] A failed test that a later run's report does not say passed, as one skipped, expected to fail or not listed, is listed as not passed since
While a test failure has a test and the test passes later on no kept change and a test run selects the test and the test run has a test report that does not confirm the test, when the person lists the failures, the measurement service shall return the test failure whose later pass is `no commit`.

### [r34] A failed test whose later run wrote no report is listed as not passed since
While a test failure has a test and the test passes later on no kept change and a test run selects the test and the test run has no test report, when the person lists the failures, the measurement service shall return the test failure whose later pass is `no commit`.

### [r36] A session of Claude Opus 5.6 is priced at the price of Claude Opus 5.6
While a batch has a model name that has a price, when the person measures the batch, the measurement service shall keep a measurement of the batch and return a cost at the price.

```given
the model name `claude-opus-5-6` holds:
  {"input": 4.0, "output": 20.0, "cache_read": 0.20}
```

### [r37] A model name that is a priced one and a date after it is priced as that one
While a batch has a dated id of a model name and the dated id has no price and the model name has a price, when the person measures the batch, the measurement service shall keep a measurement of the batch and return a cost at the price.

```given
the model name `claude-opus-5-6` holds:
  {"input": 4.0, "output": 20.0, "cache_read": 0.20}
the dated id `claude-opus-5-6-20261201` holds:
  {}
```

### [r38] A further version of a priced model, with no price of its own, is said to be unpriced and not priced as that model
While a batch has a further version of a model name and the further version has no price and the model name has a price, when the person measures the batch, the measurement service shall keep a measurement of the batch and return the further version whose pricing is `unpriced`.

```given
the model name `claude-opus-5` holds:
  {"input": 5.0, "output": 25.0, "cache_read": 0.50}
the further version `claude-opus-5-9` holds:
  {}
```

### [r39] A batch whose measured agent cost differs by over 5 percent from the cost its node runs give says both
While a batch has a cost difference that exceeds the `5` cost tolerance, when the person measures the batch, the measurement service shall keep a measurement of the batch and return the cost difference, the agent cost of the batch and the node cost of the batch.

### [r35] A batch whose measured agent cost is within 5 percent of the cost its node runs give says no difference
While a batch has a cost difference that does not exceed the `5` cost tolerance, when the person measures the batch, the measurement service shall keep a measurement of the batch and not return the cost difference.

### [r40] A batch measured gives no test run, opening time or opening phase of another bounded context's batch of the same number
While a batch has a test run and the batch has an opening time and the batch has an opening phase and the batch shares a number with another batch and the batch is `merged`, when the person measures the batch, the measurement service shall keep a measurement of the batch, not return the duration of the test run, not return the duration of the opening phase and not return the opening time of a batch that shares a number with the batch.

## Dropped
- batch-measurement#r45@0.29: retired with measurement#r8 by b420.
