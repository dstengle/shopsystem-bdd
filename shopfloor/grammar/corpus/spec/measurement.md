# measurement: every live line with its intended reading (the domain contract, 0.38.0)

## r2
From: telemetry#r6, reworded in request words (0.38.0).

```reading
When the person measures a batch that has a proposed change, the measurement service shall keep a measurement of the batch and return the number of review findings on the proposed change whose grade is `Critical`, the number of review findings on the proposed change whose grade is `Important` and the number of review findings on the proposed change whose grade is `Minor`.
shall [x1: agent the person (constant), x4: service the measurement service (constant)]
  when [x2: batch, x3: proposed change]
    of(x3, x2)
    request(e1, measurement.measure, subject: x1, object: x2)
  response [x5: measurement, x6: number, x8: number, x10: number]
    of(x5, x2)
    keep(e2, subject: x4, object: x5)
    number x6 of [x7: review finding]
      on(x7, x3)
      grade(x7) = `Critical`
    return(e3, subject: x4, object: x6)
    number x8 of [x9: review finding]
      on(x9, x3)
      grade(x9) = `Important`
    return(e4, subject: x4, object: x8)
    number x10 of [x11: review finding]
      on(x11, x3)
      grade(x11) = `Minor`
    return(e5, subject: x4, object: x10)
```

## r3
From: telemetry#r7, reworded in request words (0.38.0).

```reading
While an item in a batch is `delivered`, when the person reports a defect in the item, the measurement service shall keep a defect for the batch that the item has.
shall [x3: agent the person (constant), x5: service the measurement service (constant)]
  while [x1: item, x2: batch]
    in(x1, x2)
    status(x1) = `delivered`
  when [x4: defect]
    request(e1, measurement.report, subject: x3, object: x4, in: x1)
  response [x6: defect]
    for(x6, x2)
    of(x6, x1)
    keep(e2, subject: x5, object: x6)
```

## r5
From: batch-measurement#r23, reworded in request words (0.38.0).

```reading
When the person views a measurement that has a stage row that has a round trip, the measurement service shall return the number of round trips of the stage row, every stage row of the measurement and the total row of the measurement.
shall [x1: agent the person (constant), x5: service the measurement service (constant)]
  when [x2: measurement, x3: stage row, x4: round trip]
    of(x4, x3)
    of(x3, x2)
    request(e1, measurement.view, subject: x1, object: x2)
  response [x6: number, x9: total row]
    number x6 of [x7: round trip]
      of(x7, x3)
    return(e2, subject: x5, object: x6)
    every [x8: stage row]
      of(x8, x2)
      scope
        return(e3, subject: x5, object: x8)
    of(x9, x2)
    return(e4, subject: x5, object: x9)
```

## r6
From: batch-measurement#r24, reworded in request words (0.38.0).

```reading
When the person views a measurement that has a stage row that has no round trip, the measurement service shall return every stage row of the measurement and not return a round trip.
shall [x1: agent the person (constant), x5: service the measurement service (constant)]
  when [x2: measurement, x3: stage row]
    not [x4: round trip]
      of(x4, x3)
    of(x3, x2)
    request(e1, measurement.view, subject: x1, object: x2)
  response
    every [x6: stage row]
      of(x6, x2)
      scope
        return(e2, subject: x5, object: x6)
    not [x7: round trip]
      return(e3, subject: x5, object: x7)
```

## r7
From: batch-measurement#r25, reworded in request words (0.38.0).

```reading
When the person views a measurement that has a session row, the measurement service shall return the number of tool uses of the session row, every dispatch of the session row and the number of compactions of the session row.
shall [x1: agent the person (constant), x4: service the measurement service (constant)]
  when [x2: measurement, x3: session row]
    of(x3, x2)
    request(e1, measurement.view, subject: x1, object: x2)
  response [x5: number, x8: number]
    number x5 of [x6: tool use]
      of(x6, x3)
    return(e2, subject: x4, object: x5)
    every [x7: dispatch]
      of(x7, x3)
      scope
        return(e3, subject: x4, object: x7)
    number x8 of [x9: compaction]
      of(x9, x3)
    return(e4, subject: x4, object: x8)
```

## r9
From: batch-measurement#r27, reworded in request words (0.38.0).

```reading
When the person compares a measurement that has a session row, the measurement service shall return the number of tool uses in the measurement and the number of compactions in the measurement.
shall [x1: agent the person (constant), x4: service the measurement service (constant)]
  when [x2: measurement, x3: session row]
    of(x3, x2)
    request(e1, measurement.compare, subject: x1, object: x2)
  response [x5: number, x7: number]
    number x5 of [x6: tool use]
      in(x6, x2)
    return(e2, subject: x4, object: x5)
    number x7 of [x8: compaction]
      in(x8, x2)
    return(e3, subject: x4, object: x7)
```

## r10
Retires: r4. From: b420 r10.

```reading
When the person compares a batch with another batch, the measurement service shall return two measurements and a ratio.
shall [x1: agent the person (constant), x4: service the measurement service (constant)]
  when [x2: batch, x3: batch]
    distinct(x3, x2)
    request(e1, measurement.compare, subject: x1, object: x2, with: x3)
  response [x5: measurement, x6: measurement, x7: ratio]
    return(e2, subject: x4, object: x5)
    distinct(x6, x5)
    return(e3, subject: x4, object: x6)
    return(e4, subject: x4, object: x7)
```

## r11
Retires: r8. From: b420 r11.

```reading
When the person compares a measurement with another measurement, the measurement service shall return two total rows and a ratio.
shall [x1: agent the person (constant), x4: service the measurement service (constant)]
  when [x2: measurement, x3: measurement]
    distinct(x3, x2)
    request(e1, measurement.compare, subject: x1, object: x2, with: x3)
  response [x5: total row, x6: total row, x7: ratio]
    return(e2, subject: x4, object: x5)
    distinct(x6, x5)
    return(e3, subject: x4, object: x6)
    return(e4, subject: x4, object: x7)
```

## r13
Retires: r12. From: b876 r13.

```reading
While a batch is `merged`, when the person measures the batch, the measurement service shall keep a measurement of the batch and return the wall time of the batch, the session time of the batch, the tokens of the batch, the cost of every role of the batch, the duration of every test run of the measurement, the opening time of the measurement and the duration of every opening phase of the measurement.
shall [x2: agent the person (constant), x3: service the measurement service (constant)]
  while [x1: batch]
    status(x1) = `merged`
  when
    request(e1, measurement.measure, subject: x2, object: x1)
  response [x4: measurement, x5: wall time, x6: session time, x7: token, x12: opening time]
    of(x4, x1)
    keep(e2, subject: x3, object: x4)
    of(x5, x1)
    return(e3, subject: x3, object: x5)
    of(x6, x1)
    return(e4, subject: x3, object: x6)
    of(x7, x1)
    return(e5, subject: x3, object: x7)
    every [x8: role]
      of(x8, x1)
      scope [x9: cost]
        of(x9, x8)
        return(e6, subject: x3, object: x9)
    every [x10: test run]
      of(x10, x4)
      scope [x11: duration]
        of(x11, x10)
        return(e7, subject: x3, object: x11)
    of(x12, x4)
    return(e8, subject: x3, object: x12)
    every [x13: opening phase]
      of(x13, x4)
      scope [x14: duration]
        of(x14, x13)
        return(e9, subject: x3, object: x14)
```

## r14
From: b1003 r14.

```reading
When the person measures a batch, the measurement service shall keep a measurement of the batch and return the cost of the start-up of the batch, the cost of every digression of the batch and the duration of every review wait of the measurement.
shall [x1: agent the person (constant), x3: service the measurement service (constant)]
  when [x2: batch]
    request(e1, measurement.measure, subject: x1, object: x2)
  response [x4: measurement, x5: start-up, x6: cost]
    of(x4, x2)
    keep(e2, subject: x3, object: x4)
    of(x5, x2)
    of(x6, x5)
    return(e3, subject: x3, object: x6)
    every [x7: digression]
      of(x7, x2)
      scope [x8: cost]
        of(x8, x7)
        return(e4, subject: x3, object: x8)
    every [x9: review wait]
      of(x9, x4)
      scope [x10: duration]
        of(x10, x9)
        return(e5, subject: x3, object: x10)
```

## r15
From: b1156 r15.

```reading
While a batch has a dispatch that has a dispatch description that does not mention the batch, when the person measures the batch, the measurement service shall keep a measurement of the batch and return the digression of the dispatch.
shall [x4: agent the person (constant), x5: service the measurement service (constant)]
  while [x1: batch, x2: dispatch, x3: dispatch description]
    not
      mention(subject: x3, object: x1)
    of(x3, x2)
    of(x2, x1)
  when
    request(e1, measurement.measure, subject: x4, object: x1)
  response [x6: measurement, x7: digression]
    of(x6, x1)
    keep(e2, subject: x5, object: x6)
    of(x7, x2)
    return(e3, subject: x5, object: x7)
```

## r16
From: b1157 r16.

```reading
When the person reviews the batches since a batch, the measurement service shall keep an operational review and return the trend of the cost of every role of the operational review, the trend of the wall time of the operational review, the trend of the session time of the operational review, the trend of the agent time of every role of the operational review, the trend of the agent time of every agent type of the operational review, the trend of the duration of every test run of the operational review, the trend of the opening time of the operational review, the trend of the duration of every opening phase of the operational review, the trend of the duration of every tool run of the operational review, the trend of every signal of the operational review and every outlier of the operational review.
shall [x1: agent the person (constant), x3: service the measurement service (constant)]
  when [x2: batch]
    request(e1, measurement.review batches, subject: x1, the batches since: x2)
  response [x4: operational review, x8: wall time, x9: trend, x10: session time, x11: trend, x21: opening time, x22: trend]
    keep(e2, subject: x3, object: x4)
    every [x5: role]
      of(x5, x4)
      scope [x6: cost, x7: trend]
        of(x6, x5)
        of(x7, x6)
        return(e3, subject: x3, object: x7)
    of(x8, x4)
    of(x9, x8)
    return(e4, subject: x3, object: x9)
    of(x10, x4)
    of(x11, x10)
    return(e5, subject: x3, object: x11)
    every [x12: role]
      of(x12, x4)
      scope [x13: agent time, x14: trend]
        of(x13, x12)
        of(x14, x13)
        return(e6, subject: x3, object: x14)
    every [x15: agent type]
      of(x15, x4)
      scope [x16: agent time, x17: trend]
        of(x16, x15)
        of(x17, x16)
        return(e7, subject: x3, object: x17)
    every [x18: test run]
      of(x18, x4)
      scope [x19: duration, x20: trend]
        of(x19, x18)
        of(x20, x19)
        return(e8, subject: x3, object: x20)
    of(x21, x4)
    of(x22, x21)
    return(e9, subject: x3, object: x22)
    every [x23: opening phase]
      of(x23, x4)
      scope [x24: duration, x25: trend]
        of(x24, x23)
        of(x25, x24)
        return(e10, subject: x3, object: x25)
    every [x26: tool run]
      of(x26, x4)
      scope [x27: duration, x28: trend]
        of(x27, x26)
        of(x28, x27)
        return(e11, subject: x3, object: x28)
    every [x29: signal]
      of(x29, x4)
      scope [x30: trend]
        of(x30, x29)
        return(e12, subject: x3, object: x30)
    every [x31: outlier]
      of(x31, x4)
      scope
        return(e13, subject: x3, object: x31)
```

## r17
From: i1224 r17.

```reading
While a settings file holds an agent role that has an agent model, when the person measures a batch, the measurement service shall keep a measurement of the batch and return the agent model of the agent role.
shall [x4: agent the person (constant), x6: service the measurement service (constant)]
  while [x1: settings file, x2: agent role, x3: agent model]
    of(x3, x2)
    in(x2, x1)
  when [x5: batch]
    request(e1, measurement.measure, subject: x4, object: x5)
  response [x7: measurement, x8: agent model]
    of(x7, x5)
    keep(e2, subject: x6, object: x7)
    of(x8, x2)
    return(e3, subject: x6, object: x8)
```

## r18
From: i1474 r18.

```reading
While a batch has a run log that holds a node run whose agent operation is `build`, when the person measures the batch, the measurement service shall keep a measurement of the batch, keep the node run in a role whose activity is `implementing` and return the cost of the role.
shall [x4: agent the person (constant), x5: service the measurement service (constant)]
  while [x1: batch, x2: run log, x3: node run]
    agent operation(x3) = `build`
    in(x3, x2)
    of(x2, x1)
  when
    request(e1, measurement.measure, subject: x4, object: x1)
  response [x6: measurement, x7: role, x8: cost]
    of(x6, x1)
    keep(e2, subject: x5, object: x6)
    activity(x7) = `implementing`
    in(x3, x7)
    keep(e3, subject: x5, object: x3)
    of(x8, x7)
    return(e4, subject: x5, object: x8)
```

## r19
From: i1474 r19.

```reading
While a batch has a run log that holds a node run whose agent operation is `repair`, when the person measures the batch, the measurement service shall keep a measurement of the batch, keep the node run in a role whose activity is `implementing` and return the cost of the role.
shall [x4: agent the person (constant), x5: service the measurement service (constant)]
  while [x1: batch, x2: run log, x3: node run]
    agent operation(x3) = `repair`
    in(x3, x2)
    of(x2, x1)
  when
    request(e1, measurement.measure, subject: x4, object: x1)
  response [x6: measurement, x7: role, x8: cost]
    of(x6, x1)
    keep(e2, subject: x5, object: x6)
    activity(x7) = `implementing`
    in(x3, x7)
    keep(e3, subject: x5, object: x3)
    of(x8, x7)
    return(e4, subject: x5, object: x8)
```

## r20
From: i1474 r20.

```reading
While a batch has a run log that holds a node run whose agent operation is `look at`, when the person measures the batch, the measurement service shall keep a measurement of the batch, keep the node run in a role whose activity is `implementing` and return the cost of the role.
shall [x4: agent the person (constant), x5: service the measurement service (constant)]
  while [x1: batch, x2: run log, x3: node run]
    agent operation(x3) = `look at`
    in(x3, x2)
    of(x2, x1)
  when
    request(e1, measurement.measure, subject: x4, object: x1)
  response [x6: measurement, x7: role, x8: cost]
    of(x6, x1)
    keep(e2, subject: x5, object: x6)
    activity(x7) = `implementing`
    in(x3, x7)
    keep(e3, subject: x5, object: x3)
    of(x8, x7)
    return(e4, subject: x5, object: x8)
```

## r21
From: i1474 r21.

```reading
While a batch has a run log that holds a node run whose agent operation is `correct`, when the person measures the batch, the measurement service shall keep a measurement of the batch, keep the node run in a role whose activity is `fixing` and return the cost of the role.
shall [x4: agent the person (constant), x5: service the measurement service (constant)]
  while [x1: batch, x2: run log, x3: node run]
    agent operation(x3) = `correct`
    in(x3, x2)
    of(x2, x1)
  when
    request(e1, measurement.measure, subject: x4, object: x1)
  response [x6: measurement, x7: role, x8: cost]
    of(x6, x1)
    keep(e2, subject: x5, object: x6)
    activity(x7) = `fixing`
    in(x3, x7)
    keep(e3, subject: x5, object: x3)
    of(x8, x7)
    return(e4, subject: x5, object: x8)
```

## r22
From: i1474 r22.

```reading
While a batch has a run log that holds a node run whose agent operation is `review`, when the person measures the batch, the measurement service shall keep a measurement of the batch, keep the node run in a role whose activity is `review` and return the cost of the role.
shall [x4: agent the person (constant), x5: service the measurement service (constant)]
  while [x1: batch, x2: run log, x3: node run]
    agent operation(x3) = `review`
    in(x3, x2)
    of(x2, x1)
  when
    request(e1, measurement.measure, subject: x4, object: x1)
  response [x6: measurement, x7: role, x8: cost]
    of(x6, x1)
    keep(e2, subject: x5, object: x6)
    activity(x7) = `review`
    in(x3, x7)
    keep(e3, subject: x5, object: x3)
    of(x8, x7)
    return(e4, subject: x5, object: x8)
```

## r23
From: i1474 r23.

```reading
While a batch has a run log that holds a node run, when the person measures the batch, the measurement service shall keep a measurement of the batch and not return a digression of the node run.
shall [x4: agent the person (constant), x5: service the measurement service (constant)]
  while [x1: batch, x2: run log, x3: node run]
    in(x3, x2)
    of(x2, x1)
  when
    request(e1, measurement.measure, subject: x4, object: x1)
  response [x6: measurement]
    of(x6, x1)
    keep(e2, subject: x5, object: x6)
    not [x7: digression]
      of(x7, x3)
      return(e3, subject: x5, object: x7)
```

## r25
From: i1474 r25.

```reading
While a batch has no run log, when the person measures the batch, the measurement service shall keep a measurement of the batch whose batch driver is `workflow`.
shall [x3: agent the person (constant), x4: service the measurement service (constant)]
  while [x1: batch]
    not [x2: run log]
      of(x2, x1)
  when
    request(e1, measurement.measure, subject: x3, object: x1)
  response [x5: measurement]
    of(x5, x1)
    batch driver(x5) = `workflow`
    keep(e2, subject: x4, object: x5)
```

## r26
From: i1474 r26.

```reading
While a batch has a run log, when the person measures the batch, the measurement service shall keep a measurement of the batch whose batch driver is `graph runner`.
shall [x3: agent the person (constant), x4: service the measurement service (constant)]
  while [x1: batch, x2: run log]
    of(x2, x1)
  when
    request(e1, measurement.measure, subject: x3, object: x1)
  response [x5: measurement]
    of(x5, x1)
    batch driver(x5) = `graph runner`
    keep(e2, subject: x4, object: x5)
```

## r27
From: b1196 r27.

```reading
While a batch has a test failure, when the person lists the failures, the measurement service shall return the batch, the test of the test failure, the error line of the test failure, the batch operation of the test failure and the kept change of the test failure.
shall [x3: agent the person (constant), x4: service the measurement service (constant)]
  while [x1: batch, x2: test failure]
    of(x2, x1)
  when
    request(e1, measurement.list test failures, subject: x3, the failures)
  response [x5: test, x6: error line, x7: batch operation, x8: kept change]
    return(e2, subject: x4, object: x1)
    of(x5, x2)
    return(e3, subject: x4, object: x5)
    of(x6, x2)
    return(e4, subject: x4, object: x6)
    batch operation(x2) = x7
    return(e5, subject: x4, object: x7)
    of(x8, x2)
    return(e6, subject: x4, object: x8)
```

## r28
From: b1196 r28.

```reading
While a test failure has a test and the test failure has a kept change and the test passes later on the kept change, when the person lists the failures, the measurement service shall return the test failure whose later pass is `same commit`.
shall [x4: agent the person (constant), x5: service the measurement service (constant)]
  while [x1: test failure, x2: test, x3: kept change]
    of(x2, x1)
    of(x3, x1)
    pass later on(subject: x2, object: x3)
  when
    request(e1, measurement.list test failures, subject: x4, the failures)
  response
    later pass(x1) = `same commit`
    return(e2, subject: x5, object: x1)
```

## r30
From: b1196 r30.

```reading
While a test failure has a test and the test passes later on no kept change, when the person lists the failures, the measurement service shall return the test failure whose later pass is `no commit`.
shall [x4: agent the person (constant), x5: service the measurement service (constant)]
  while [x1: test failure, x2: test]
    of(x2, x1)
    not [x3: kept change]
      pass later on(subject: x2, object: x3)
  when
    request(e1, measurement.list test failures, subject: x4, the failures)
  response
    later pass(x1) = `no commit`
    return(e2, subject: x5, object: x1)
```

## r31
From: i1829 r31.

```reading
While a test failure has a test and the test failure has a kept change and the test passes later on another kept change that matches the kept change, when the person lists the failures, the measurement service shall return the test failure whose later pass is `same commit`.
shall [x5: agent the person (constant), x6: service the measurement service (constant)]
  while [x1: test failure, x2: test, x3: kept change, x4: kept change]
    of(x2, x1)
    of(x3, x1)
    distinct(x4, x3)
    match(subject: x4, object: x3)
    pass later on(subject: x2, object: x4)
  when
    request(e1, measurement.list test failures, subject: x5, the failures)
  response
    later pass(x1) = `same commit`
    return(e2, subject: x6, object: x1)
```

## r32
Retires: r29. From: i1829 r32.

```reading
While a test failure has a test and the test failure has a kept change and the test does not pass later on the kept change and the test passes later on no kept change that matches the kept change and the test passes later on another kept change, when the person lists the failures, the measurement service shall return the test failure whose later pass is `another commit`.
shall [x6: agent the person (constant), x7: service the measurement service (constant)]
  while [x1: test failure, x2: test, x3: kept change, x5: kept change]
    of(x2, x1)
    of(x3, x1)
    not
      pass later on(subject: x2, object: x3)
    not [x4: kept change]
      match(subject: x4, object: x3)
      pass later on(subject: x2, object: x4)
    distinct(x5, x3)
    pass later on(subject: x2, object: x5)
  when
    request(e1, measurement.list test failures, subject: x6, the failures)
  response
    later pass(x1) = `another commit`
    return(e2, subject: x7, object: x1)
```

## r33
From: i1829 r33.

```reading
While a test failure has a test and the test passes later on no kept change and a test run selects the test and the test run has a test report that does not confirm the test, when the person lists the failures, the measurement service shall return the test failure whose later pass is `no commit`.
shall [x6: agent the person (constant), x7: service the measurement service (constant)]
  while [x1: test failure, x2: test, x4: test run, x5: test report]
    of(x2, x1)
    not [x3: kept change]
      pass later on(subject: x2, object: x3)
    select(subject: x4, object: x2)
    not
      confirm#2(subject: x5, object: x2)
    of(x5, x4)
  when
    request(e1, measurement.list test failures, subject: x6, the failures)
  response
    later pass(x1) = `no commit`
    return(e2, subject: x7, object: x1)
```

## r34
From: i1829 r34.

```reading
While a test failure has a test and the test passes later on no kept change and a test run selects the test and the test run has no test report, when the person lists the failures, the measurement service shall return the test failure whose later pass is `no commit`.
shall [x6: agent the person (constant), x7: service the measurement service (constant)]
  while [x1: test failure, x2: test, x4: test run]
    of(x2, x1)
    not [x3: kept change]
      pass later on(subject: x2, object: x3)
    select(subject: x4, object: x2)
    not [x5: test report]
      of(x5, x4)
  when
    request(e1, measurement.list test failures, subject: x6, the failures)
  response
    later pass(x1) = `no commit`
    return(e2, subject: x7, object: x1)
```

## r35
From: i1833 r35.

```reading
While a batch has a cost difference that does not exceed the `5` cost tolerance, when the person measures the batch, the measurement service shall keep a measurement of the batch and not return the cost difference.
shall [x3: cost tolerance `5` (parameter), x4: agent the person (constant), x5: service the measurement service (constant)]
  while [x1: batch, x2: cost difference]
    not
      exceed#2(subject: x2, object: x3)
    of(x2, x1)
  when
    request(e1, measurement.measure, subject: x4, object: x1)
  response [x6: measurement]
    of(x6, x1)
    keep(e2, subject: x5, object: x6)
    not
      return(e3, subject: x5, object: x2)
```

## r36
From: i1833 r36.

```reading
While a batch has a model name that has a price, when the person measures the batch, the measurement service shall keep a measurement of the batch and return a cost at the price.
shall [x4: agent the person (constant), x5: service the measurement service (constant)]
  while [x1: batch, x2: model name, x3: price]
    of(x3, x2)
    of(x2, x1)
  when
    request(e1, measurement.measure, subject: x4, object: x1)
  response [x6: measurement, x7: cost]
    of(x6, x1)
    keep(e2, subject: x5, object: x6)
    at(x7, x3)
    return(e3, subject: x5, object: x7)
```

## r37
From: i1833 r37.

```reading
While a batch has a dated id of a model name and the dated id has no price and the model name has a price, when the person measures the batch, the measurement service shall keep a measurement of the batch and return a cost at the price.
shall [x6: agent the person (constant), x7: service the measurement service (constant)]
  while [x1: batch, x2: dated id, x3: model name, x5: price]
    of(x2, x3)
    of(x2, x1)
    not [x4: price]
      of(x4, x2)
    of(x5, x3)
  when
    request(e1, measurement.measure, subject: x6, object: x1)
  response [x8: measurement, x9: cost]
    of(x8, x1)
    keep(e2, subject: x7, object: x8)
    at(x9, x5)
    return(e3, subject: x7, object: x9)
```

## r38
From: i1833 r38.

```reading
While a batch has a further version of a model name and the further version has no price and the model name has a price, when the person measures the batch, the measurement service shall keep a measurement of the batch and return the further version whose pricing is `unpriced`.
shall [x6: agent the person (constant), x7: service the measurement service (constant)]
  while [x1: batch, x2: further version, x3: model name, x5: price]
    of(x2, x3)
    of(x2, x1)
    not [x4: price]
      of(x4, x2)
    of(x5, x3)
  when
    request(e1, measurement.measure, subject: x6, object: x1)
  response [x8: measurement]
    of(x8, x1)
    keep(e2, subject: x7, object: x8)
    pricing(x2) = `unpriced`
    return(e3, subject: x7, object: x2)
```

## r39
From: i1833 r39.

```reading
While a batch has a cost difference that exceeds the `5` cost tolerance, when the person measures the batch, the measurement service shall keep a measurement of the batch and return the cost difference, the agent cost of the batch and the node cost of the batch.
shall [x3: cost tolerance `5` (parameter), x4: agent the person (constant), x5: service the measurement service (constant)]
  while [x1: batch, x2: cost difference]
    exceed#2(subject: x2, object: x3)
    of(x2, x1)
  when
    request(e1, measurement.measure, subject: x4, object: x1)
  response [x6: measurement, x7: agent cost, x8: node cost]
    of(x6, x1)
    keep(e2, subject: x5, object: x6)
    return(e3, subject: x5, object: x2)
    of(x7, x1)
    return(e4, subject: x5, object: x7)
    of(x8, x1)
    return(e5, subject: x5, object: x8)
```

## r40
From: i1870 r40.

```reading
While a batch has a test run and the batch has an opening time and the batch has an opening phase and the batch shares a number with another batch and the batch is `merged`, when the person measures the batch, the measurement service shall keep a measurement of the batch, not return the duration of the test run, not return the duration of the opening phase and not return the opening time of a batch that shares a number with the batch.
shall [x6: agent the person (constant), x7: service the measurement service (constant)]
  while [x1: batch, x2: test run, x3: opening time, x4: opening phase, x5: batch]
    of(x2, x1)
    of(x3, x1)
    of(x4, x1)
    distinct(x5, x1)
    share a number(subject: x1, with: x5)
    status(x5) = `merged`
  when
    request(e1, measurement.measure, subject: x6, object: x5)
  response [x8: measurement, x9: duration, x10: duration]
    of(x8, x5)
    keep(e2, subject: x7, object: x8)
    of(x9, x2)
    not
      return(e3, subject: x7, object: x9)
    of(x10, x4)
    not
      return(e4, subject: x7, object: x10)
    not [x11: batch, x12: opening time]
      share a number(subject: x11, with: x5)
      of(x12, x11)
      return(e5, subject: x7, object: x12)
```
