---
id: capability/missingmass.io/shopsystem/shopsystem-bdd/measurement
kind: capability
title: Measurement
narrator: the person
group: service
module: measurement
specifies: service measurement
language: codified-2
retired: [g4, r4, g8, r8, g1, r1, g12, r12]
unbuilt: [r18, r19, r20, r21, r22, r23, r25, r26]
---

# Measurement

## Purpose
What a batch cost and what it found: measured once merged, compared with another, and defects reported against its
items.

## Behaviour

### [g2] A batch measured keeps its review findings by grade
- [r2] When the person measures a batch that has a proposed change, the measurement service shall keep a measurement of
  the batch and return the number of review findings on the proposed change whose grade is `Critical`, the number of
  review findings on the proposed change whose grade is `Important` and the number of review findings on the proposed
  change whose grade is `Minor`.

### [g3] A defect reported in a delivered item is kept for its batch
- [r3] While an item in a batch is `delivered`, when the person reports a defect in the item, the measurement service
  shall keep a defect for the batch that the item has.

### [g5] A measurement viewed gives the round trips of a stage row
Restates: batch-measurement#r44@0.29, batch-measurement#r54@0.29.
- [r5] When the person views a measurement that has a stage row that has a round trip, the measurement service shall
  return the number of round trips of the stage row, every stage row of the measurement and the total row of the
  measurement.
```given
the measurement `m1` holds:
  {"stages": [{"work-item": "cart-1", "stage": "research", "agent": "researcher", "session": "s-1", "turns": 14, "round_trips": 7}], "work_items": [], "totals": {"stages": 1, "sessions": 1, "turns": 14, "round_trips": 7}}
```

### [g6] A measurement viewed gives no round trip of a stage row that has none
Restates: batch-measurement#r56@0.29.
- [r6] When the person views a measurement that has a stage row that has no round trip, the measurement service shall
  return every stage row of the measurement and not return a round trip.
```given
the measurement `m2` holds:
  {"stages": [{"work-item": "cart-1", "stage": "research", "agent": "researcher", "session": "s-1", "turns": 14}], "work_items": [], "totals": {"stages": 1, "sessions": 1, "turns": 14}}
```

### [g7] A measurement viewed gives the tool uses, dispatches and compactions of a session row
Restates: batch-measurement#r61@0.29.
- [r7] When the person views a measurement that has a session row, the measurement service shall return the number of
  tool uses of the session row, every dispatch of the session row and the number of compactions of the session row.
```given
the measurement `m3` holds:
  {"stages": [], "work_items": [], "totals": {"stages": 0, "sessions": 0}, "sessions": [{"session": "s-9", "started": null, "dispatched_by": null, "output_tokens": 9000, "new_input_tokens": 4000, "cache_read_tokens": 80000, "round_trips": 6, "tool_uses": {"Bash": 2}, "dispatched": ["s-11"], "compactions": 1}]}
```

### [g9] A measurement compared gives its tool uses and compactions
Restates: batch-measurement#r62@0.29.
- [r9] When the person compares a measurement that has a session row, the measurement service shall return the number of
  tool uses in the measurement and the number of compactions in the measurement.
```given
the measurement `m3` holds:
  {"stages": [], "work_items": [], "totals": {"stages": 0, "sessions": 0}, "sessions": [{"session": "s-9", "started": null, "dispatched_by": null, "output_tokens": 9000, "new_input_tokens": 4000, "cache_read_tokens": 80000, "round_trips": 6, "tool_uses": {"Bash": 2}, "dispatched": ["s-11"], "compactions": 1}]}
```

### [g10] A batch compared with another batch gives their measurements and a ratio
- [r10] When the person compares a batch with another batch, the measurement service shall return two measurements and a ratio.

### [g11] A measurement compared with another measurement gives their total rows and a ratio
- [r11] When the person compares a measurement with another measurement, the measurement service shall return two total rows and a ratio.

```given
the measurement `m1` holds:
  {"stages": [{"work-item": "cart-1", "stage": "research", "agent": "researcher", "session": "s-1", "turns": 14, "round_trips": 7}], "work_items": [], "totals": {"stages": 1, "sessions": 1, "turns": 14, "round_trips": 7}}
the measurement `m3` holds:
  {"stages": [], "work_items": [], "totals": {"stages": 0, "sessions": 0}, "sessions": [{"session": "s-9", "started": null, "dispatched_by": null, "output_tokens": 9000, "new_input_tokens": 4000, "cache_read_tokens": 80000, "round_trips": 6, "tool_uses": {"Bash": 2}, "dispatched": ["s-11"], "compactions": 1}]}
```

### [g13] A batch's opening time is kept by phase
- [r13] While a batch is `merged`, when the person measures the batch, the measurement service shall keep a measurement of the batch and return the wall time of the batch, the session time of the batch, the tokens of the batch, the cost of every role of the batch, the duration of every test run of the measurement, the opening time of the measurement and the duration of every opening phase of the measurement.

### [g14] A batch measured gives the cost of its start-up and of each digression, and the wait from each review's end to its record
- [r14] When the person measures a batch, the measurement service shall keep a measurement of the batch and return the cost of the start-up of the batch, the cost of every digression of the batch and the duration of every review wait of the measurement.

### [g15] A batch measured counts each dispatch whose description does not name the batch as a digression
- [r15] While a batch has a dispatch that has a dispatch description that does not mention the batch, when the person measures the batch, the measurement service shall keep a measurement of the batch and return the digression of the dispatch.

### [g16] An operational review of the batches since a batch gives the trend of each cost, time and signal and names its outliers
- [r16] When the person reviews the batches since a batch, the measurement service shall keep an operational review and return the trend of the cost of every role of the operational review, the trend of the wall time of the operational review, the trend of the session time of the operational review, the trend of the agent time of every role of the operational review, the trend of the agent time of every agent type of the operational review, the trend of the duration of every test run of the operational review, the trend of the opening time of the operational review, the trend of the duration of every opening phase of the operational review, the trend of the duration of every tool run of the operational review, the trend of every signal of the operational review and every outlier of the operational review.

### [g17] A batch measured gives the agent model of each agent role it ran with
- [r17] While a settings file holds an agent role that has an agent model, when the person measures a batch, the measurement service shall keep a measurement of the batch and return the agent model of the agent role.

### [g18] A batch measured counts a build of its run log as implementing
- [r18] While a batch has a run log that holds a node run whose agent operation is `build`, when the person measures the batch, the measurement service shall keep a measurement of the batch, keep the node run in a role whose activity is `implementing` and return the cost of the role.

### [g19] A batch measured counts a repair of its run log as implementing
- [r19] While a batch has a run log that holds a node run whose agent operation is `repair`, when the person measures the batch, the measurement service shall keep a measurement of the batch, keep the node run in a role whose activity is `implementing` and return the cost of the role.

### [g20] A batch measured counts a look at a failure of its run log as implementing
- [r20] While a batch has a run log that holds a node run whose agent operation is `look at`, when the person measures the batch, the measurement service shall keep a measurement of the batch, keep the node run in a role whose activity is `implementing` and return the cost of the role.

### [g21] A batch measured counts a correction of its run log as fixing
- [r21] While a batch has a run log that holds a node run whose agent operation is `correct`, when the person measures the batch, the measurement service shall keep a measurement of the batch, keep the node run in a role whose activity is `fixing` and return the cost of the role.

### [g22] A batch measured counts a review of its run log as review
- [r22] While a batch has a run log that holds a node run whose agent operation is `review`, when the person measures the batch, the measurement service shall keep a measurement of the batch, keep the node run in a role whose activity is `review` and return the cost of the role.

### [g23] A batch measured counts no node run of its run log as a digression
- [r23] While a batch has a run log that holds a node run, when the person measures the batch, the measurement service shall keep a measurement of the batch and not return a digression of the node run.

### [g25] A batch with no run log is measured as run by the workflow
- [r25] While a batch has no run log, when the person measures the batch, the measurement service shall keep a measurement of the batch whose batch driver is `workflow`.

### [g26] A batch with a run log is measured as run by the graph runner
- [r26] While a batch has a run log, when the person measures the batch, the measurement service shall keep a measurement of the batch whose batch driver is `graph runner`.

## Dropped
- batch-measurement#r45@0.29: retired with measurement#r8 by b420.
