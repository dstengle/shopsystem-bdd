# reviews: every live line with its intended reading (the domain contract, 0.38.0)

## r2
From: batches#r37, reworded in request words (0.38.0).

```reading
While the status of an item in a batch is `needs-input` and a kept change cites the item, when the person submits the batch, the batches service shall keep a proposed change of the batch that does not hold the kept change.
shall [x4: agent the person (constant), x5: service the batches service (constant)]
  while [x1: item, x2: batch, x3: kept change]
    in(x1, x2)
    status(x1) = `needs-input`
    cite(subject: x3, object: x1)
  when
    request(e1, batches.submit, subject: x4, object: x2)
  response [x6: proposed change]
    of(x6, x2)
    not
      in(x3, x6)
    keep(e2, subject: x5, object: x6)
```

## r5
From: batches#r35, reworded in request words (0.38.0).

```reading
While a batch is `building` and every task of the batch is `done`, when the person submits the batch, the batches service shall keep a proposed change of the batch and set the status of the batch to `in-review`.
shall [x3: agent the person (constant), x4: service the batches service (constant)]
  while [x1: batch]
    status(x1) = `building`
    every [x2: task]
      of(x2, x1)
      scope
        status(x2) = `done`
  when
    request(e1, batches.submit, subject: x3, object: x1)
  response [x5: proposed change]
    of(x5, x1)
    keep(e2, subject: x4, object: x5)
    initiates(e3, subject: x4, status(x1) = `in-review`)
```

## r6
From: b449 r6.

```reading
While a batch is `building` and every task of the batch is `done` and the workspace of the batch holds a virtual environment, when the person submits the batch, the batches service shall keep a proposed change of the batch and set the status of the batch to `in-review`.
shall [x5: agent the person (constant), x6: service the batches service (constant)]
  while [x1: batch, x3: workspace, x4: virtual environment]
    status(x1) = `building`
    every [x2: task]
      of(x2, x1)
      scope
        status(x2) = `done`
    of(x3, x1)
    in(x4, x3)
  when
    request(e1, batches.submit, subject: x5, object: x1)
  response [x7: proposed change]
    of(x7, x1)
    keep(e2, subject: x6, object: x7)
    initiates(e3, subject: x6, status(x1) = `in-review`)
```

## r7
From: b491 r7.

```reading
While a batch is `building` and every task of the batch is `done` and an item in the batch is `in-batch` and a kept change that touches a file cites the item and another kept change touches the file and another item in the batch is `in-batch` and the kept change cites the item and no kept change conflicts with a kept change, when the person submits the batch, the batches service shall keep a proposed change of the batch that holds the kept change and set the status of the batch to `in-review`.
shall [x10: agent the person (constant), x11: service the batches service (constant)]
  while [x1: batch, x3: item, x4: kept change, x5: file, x6: kept change, x7: item]
    status(x1) = `building`
    every [x2: task]
      of(x2, x1)
      scope
        status(x2) = `done`
    in(x3, x1)
    status(x3) = `in-batch`
    touch(subject: x4, object: x5)
    cite(subject: x4, object: x3)
    distinct(x6, x4)
    touch(subject: x6, object: x5)
    distinct(x7, x3)
    in(x7, x1)
    status(x7) = `in-batch`
    cite(subject: x6, object: x7)
    not [x8: kept change, x9: kept change]
      conflict(subject: x8, with: x9)
  when
    request(e1, batches.submit, subject: x10, object: x1)
  response [x12: proposed change]
    of(x12, x1)
    in(x6, x12)
    keep(e2, subject: x11, object: x12)
    initiates(e3, subject: x11, status(x1) = `in-review`)
```

## r9
From: b492 r9.

```reading
While a batch is `awaiting-merge` and the workspace of the batch holds a base merge, when the person submits the batch, the batches service shall keep a proposed change of the batch and set the status of the batch to `in-review`.
shall [x4: agent the person (constant), x5: service the batches service (constant)]
  while [x1: batch, x2: workspace, x3: base merge]
    status(x1) = `awaiting-merge`
    of(x2, x1)
    in(x3, x2)
  when
    request(e1, batches.submit, subject: x4, object: x1)
  response [x6: proposed change]
    of(x6, x1)
    keep(e2, subject: x5, object: x6)
    initiates(e3, subject: x5, status(x1) = `in-review`)
```

## r11
From: b69 r11.

```reading
While a batch is `awaiting-merge`, when the person reopens the batch with a review finding, the batches service shall keep a review of the batch that holds the review finding and set the status of the batch to `building`.
shall [x2: agent the person (constant), x4: service the batches service (constant)]
  while [x1: batch]
    status(x1) = `awaiting-merge`
  when [x3: review finding]
    request(e1, batches.reopen, subject: x2, object: x1)
    param(e1, review finding, x3)
  response [x5: review]
    of(x5, x1)
    in(x3, x5)
    keep(e2, subject: x4, object: x5)
    initiates(e3, subject: x4, status(x1) = `building`)
```

## r12
From: b69 r12.

```reading
While a batch is not `awaiting-merge`, if the person reopens the batch with a review finding, then the batches service shall refuse the request and name the batch.
shall [x2: agent the person (constant), x4: service the batches service (constant), x5: request "the request the trigger makes" (indexical)]
  while [x1: batch]
    not
      status(x1) = `awaiting-merge`
  if [x3: review finding]
    request(e1, batches.reopen, subject: x2, object: x1)
    param(e1, review finding, x3)
  response
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x1)
```

## r14
From: b703 r14.

```reading
While a batch is `building` and every task of the batch is `done` and a review of the batch exists and an item in the batch is `in-batch` and a scenario of the item succeeds in the workspace of the batch and the workspace of a task of the item holds a kept change that cites the item, when the person submits the batch, the batches service shall keep a proposed change of the batch and set the status of the batch to `in-review`.
shall [x10: agent the person (constant), x11: service the batches service (constant)]
  while [x1: batch, x3: review, x4: item, x5: scenario, x6: workspace, x7: task, x8: workspace, x9: kept change]
    status(x1) = `building`
    every [x2: task]
      of(x2, x1)
      scope
        status(x2) = `done`
    of(x3, x1)
    exists(x3)
    in(x4, x1)
    status(x4) = `in-batch`
    of(x5, x4)
    of(x6, x1)
    succeed(subject: x5, in: x6)
    of(x7, x4)
    of(x8, x7)
    cite(subject: x9, object: x4)
    in(x9, x8)
  when
    request(e1, batches.submit, subject: x10, object: x1)
  response [x12: proposed change]
    of(x12, x1)
    keep(e2, subject: x11, object: x12)
    initiates(e3, subject: x11, status(x1) = `in-review`)
```

## r15
Retires: r13. From: b874 r15.

```reading
While an item in a batch is `in-batch` and every task of the batch is `done` and the workspace of a task of the item holds an amendment that cites the item and a scenario of the item succeeds in the workspace of the batch, when the person submits the batch, the batches service shall keep a proposed change of the batch and set the status of the batch to `in-review`.
shall [x9: agent the person (constant), x10: service the batches service (constant)]
  while [x1: item, x2: batch, x4: task, x5: workspace, x6: amendment, x7: scenario, x8: workspace]
    in(x1, x2)
    status(x1) = `in-batch`
    every [x3: task]
      of(x3, x2)
      scope
        status(x3) = `done`
    of(x4, x1)
    of(x5, x4)
    cite(subject: x6, object: x1)
    in(x6, x5)
    of(x7, x1)
    of(x8, x2)
    succeed(subject: x7, in: x8)
  when
    request(e1, batches.submit, subject: x9, object: x2)
  response [x11: proposed change]
    of(x11, x2)
    keep(e2, subject: x10, object: x11)
    initiates(e3, subject: x10, status(x2) = `in-review`)
```

## r17
From: b874 r17.

```reading
While the status of an item in a batch is `needs-input` and the item holds a requirement, when the person submits the batch, the batches service shall keep a workspace of the batch that does not hold the requirement.
shall [x4: agent the person (constant), x5: service the batches service (constant)]
  while [x1: item, x2: batch, x3: requirement]
    in(x1, x2)
    status(x1) = `needs-input`
    in(x3, x1)
  when
    request(e1, batches.submit, subject: x4, object: x2)
  response [x6: workspace]
    of(x6, x2)
    not
      in(x3, x6)
    keep(e2, subject: x5, object: x6)
```

## r18
Retires: batches#r174. From: b874 r18.

```reading
While the status of an item in a batch is `needs-input` and the item holds a requirement and the requirement retires the requirement id of a requirement that enforces a design-decision, when the person submits the batch, the batches service shall keep a workspace of the batch that holds no design-decision that supersedes the design-decision.
shall [x7: agent the person (constant), x8: service the batches service (constant)]
  while [x1: item, x2: batch, x3: requirement, x4: requirement, x5: design-decision, x6: requirement id]
    in(x1, x2)
    status(x1) = `needs-input`
    in(x3, x1)
    enforce(subject: x4, object: x5)
    of(x6, x4)
    retire(subject: x3, object: x6)
  when
    request(e1, batches.submit, subject: x7, object: x2)
  response [x9: workspace]
    of(x9, x2)
    not [x10: design-decision]
      supersede(subject: x10, object: x5)
      in(x10, x9)
    keep(e2, subject: x8, object: x9)
```

## r19
Retires: batches#r178. From: b874 r19.

```reading
While the status of an item in a batch is `needs-input` and the item holds a requirement and the requirement retires the requirement id of a requirement that enforces a design-decision and another item in the batch is `in-batch` and the item holds another requirement and the requirement retires the requirement id, when the person submits the batch, the batches service shall keep a workspace of the batch that holds a design-decision that supersedes the design-decision.
shall [x9: agent the person (constant), x10: service the batches service (constant)]
  while [x1: item, x2: batch, x3: requirement, x4: requirement, x5: design-decision, x6: requirement id, x7: item, x8: requirement]
    in(x1, x2)
    status(x1) = `needs-input`
    in(x3, x1)
    enforce(subject: x4, object: x5)
    of(x6, x4)
    retire(subject: x3, object: x6)
    distinct(x7, x1)
    in(x7, x2)
    status(x7) = `in-batch`
    distinct(x8, x4)
    in(x8, x7)
    retire(subject: x8, object: x6)
  when
    request(e1, batches.submit, subject: x9, object: x2)
  response [x11: workspace, x12: design-decision]
    of(x11, x2)
    supersede(subject: x12, object: x5)
    in(x12, x11)
    keep(e2, subject: x10, object: x11)
```

## r20
Retires: r1. From: b874 r20.

```reading
While an item in a batch is `in-batch`, when the person submits the batch, the batches service shall keep a proposed change of the batch that cites the item and apply the item to the specification of the workspace of the batch.
shall [x3: agent the person (constant), x4: service the batches service (constant)]
  while [x1: item, x2: batch]
    in(x1, x2)
    status(x1) = `in-batch`
  when
    request(e1, batches.submit, subject: x3, object: x2)
  response [x5: proposed change, x6: workspace, x7: specification]
    of(x5, x2)
    cite(subject: x5, object: x1)
    keep(e2, subject: x4, object: x5)
    of(x6, x2)
    of(x7, x6)
    request(e3, specification.apply, subject: x4, object: x1, to: x7)
```

## r21
From: b983 r21.

```reading
While a batch is `building` and every task of the batch is `done` and an item in the batch is `in-batch` and a kept change that touches an adapter contract cites the item and a proposed change of the batch holds the kept change, when the person submits the batch, the batches service shall keep a proposed change of the batch that holds the kept change.
shall [x7: agent the person (constant), x8: service the batches service (constant)]
  while [x1: batch, x3: item, x4: kept change, x5: adapter contract, x6: proposed change]
    status(x1) = `building`
    every [x2: task]
      of(x2, x1)
      scope
        status(x2) = `done`
    in(x3, x1)
    status(x3) = `in-batch`
    touch(subject: x4, object: x5)
    cite(subject: x4, object: x3)
    of(x6, x1)
    in(x4, x6)
  when
    request(e1, batches.submit, subject: x7, object: x1)
  response [x9: proposed change]
    of(x9, x1)
    in(x4, x9)
    keep(e2, subject: x8, object: x9)
```

## r22
From: b72 r22.

```reading
While a batch is `building` and every task of the batch is `done` and every item in the batch is `in-batch` and a review of the batch exists and a fix cites an item in the batch and a proposed change of the batch holds a kept change that conflicts with the fix and the workspace of a task of another item in the batch holds the fix, when the person submits the batch, the batches service shall keep a proposed change of the batch that holds the fix and set the status of the batch to `in-review`.
shall [x12: agent the person (constant), x13: service the batches service (constant)]
  while [x1: batch, x4: review, x5: fix, x6: item, x7: proposed change, x8: kept change, x9: task, x10: item, x11: workspace]
    status(x1) = `building`
    every [x2: task]
      of(x2, x1)
      scope
        status(x2) = `done`
    every [x3: item]
      in(x3, x1)
      scope
        status(x3) = `in-batch`
    of(x4, x1)
    exists(x4)
    in(x6, x1)
    cite(subject: x5, object: x6)
    of(x7, x1)
    conflict(subject: x8, with: x5)
    in(x8, x7)
    distinct(x10, x6)
    in(x10, x1)
    of(x9, x10)
    of(x11, x9)
    in(x5, x11)
  when
    request(e1, batches.submit, subject: x12, object: x1)
  response [x14: proposed change]
    of(x14, x1)
    in(x5, x14)
    keep(e2, subject: x13, object: x14)
    initiates(e3, subject: x13, status(x1) = `in-review`)
```

## r23
From: b1188 r23.

```reading
While a batch is `building` and every task of the batch is `done` and a scenario breaks in the workspace of the batch and every scenario that breaks in the workspace of the batch succeeds alone in the workspace of the batch, when the person submits the batch, the batches service shall keep a proposed change of the batch, set the status of the batch to `in-review` and name every scenario that succeeds alone in the workspace of the batch.
shall [x6: agent the person (constant), x7: service the batches service (constant)]
  while [x1: batch, x3: scenario, x4: workspace]
    status(x1) = `building`
    every [x2: task]
      of(x2, x1)
      scope
        status(x2) = `done`
    of(x4, x1)
    break#2(subject: x3, in: x4)
    every [x5: scenario]
      break#2(subject: x5, in: x4)
      scope
        succeed alone(subject: x5, in: x4)
  when
    request(e1, batches.submit, subject: x6, object: x1)
  response [x8: proposed change]
    of(x8, x1)
    keep(e2, subject: x7, object: x8)
    initiates(e3, subject: x7, status(x1) = `in-review`)
    every [x9: scenario]
      succeed alone(subject: x9, in: x4)
      scope
        name(e4, subject: x7, object: x9)
```

## r24
Retires: r3. From: i1270 r24.

```reading
While a task of a batch is not `done`, if the person submits the batch, then the batches service shall refuse the request and name the task and the `task not done` reason.
shall [x3: agent the person (constant), x4: service the batches service (constant), x5: request "the request the trigger makes" (indexical), x6: reason `task not done` (parameter)]
  while [x1: task, x2: batch]
    of(x1, x2)
    not
      status(x1) = `done`
  if
    request(e1, batches.submit, subject: x3, object: x2)
  response
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x1)
    name(e4, subject: x4, object: x6)
```

## r26
Retires: r8. From: i1270 r26.

```reading
While an item in a batch is `in-batch` and a kept change cites the item and another item in the batch is `in-batch` and the kept change conflicts with another kept change that cites the item and the kept change touches a file, if the person submits the batch, then the batches service shall refuse the request and name the file, the item, every item in the batch that a kept change that conflicts with the kept change cites and the `conflicting kept change` reason.
shall [x7: agent the person (constant), x8: service the batches service (constant), x9: request "the request the trigger makes" (indexical), x12: reason `conflicting kept change` (parameter)]
  while [x1: item, x2: batch, x3: kept change, x4: item, x5: kept change, x6: file]
    in(x1, x2)
    status(x1) = `in-batch`
    cite(subject: x3, object: x1)
    distinct(x4, x1)
    in(x4, x2)
    status(x4) = `in-batch`
    distinct(x5, x3)
    cite(subject: x5, object: x4)
    conflict(subject: x3, with: x5)
    touch(subject: x5, object: x6)
  if
    request(e1, batches.submit, subject: x7, object: x2)
  response
    refuse(e2, subject: x8, object: x9)
    name(e3, subject: x8, object: x6)
    name(e4, subject: x8, object: x4)
    every [x10: item, x11: kept change]
      in(x10, x2)
      conflict(subject: x11, with: x5)
      cite(subject: x11, object: x10)
      scope
        name(e5, subject: x8, object: x10)
    name(e6, subject: x8, object: x12)
```

## r27
Retires: r10. From: i1270 r27.

```reading
While a batch is `awaiting-merge` and the workspace of the batch holds no base merge, if the person submits the batch, then the batches service shall refuse the request and name the batch and the `batch with no base merge` reason.
shall [x4: agent the person (constant), x5: service the batches service (constant), x6: request "the request the trigger makes" (indexical), x7: reason `batch with no base merge` (parameter)]
  while [x1: batch, x2: workspace]
    status(x1) = `awaiting-merge`
    of(x2, x1)
    not [x3: base merge]
      in(x3, x2)
  if
    request(e1, batches.submit, subject: x4, object: x1)
  response
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x1)
    name(e4, subject: x5, object: x7)
```

## r28
Retires: r25. From: i1372 r28.

```reading
While a workspace of a task of a batch holds a kept change that cites no item in the batch, if the person submits the batch, then the batches service shall refuse the request and name the kept change and the `kept change citing no item` reason.
shall [x6: agent the person (constant), x7: service the batches service (constant), x8: request "the request the trigger makes" (indexical), x9: reason `kept change citing no item` (parameter)]
  while [x1: workspace, x2: task, x3: batch, x4: kept change]
    of(x2, x3)
    of(x1, x2)
    not [x5: item]
      in(x5, x3)
      cite(subject: x4, object: x5)
    in(x4, x1)
  if
    request(e1, batches.submit, subject: x6, object: x3)
  response
    refuse(e2, subject: x7, object: x8)
    name(e3, subject: x7, object: x4)
    name(e4, subject: x7, object: x9)
```

## r30
Retires: r29. From: i1418 r30.

```reading
While a batch is `building` and every task of the batch is `done` and a scenario breaks in the workspace of the batch and the scenario does not succeed alone in the workspace of the batch, if the person submits the batch, then the batches service shall refuse the request and name the scenario, the failure of the scenario, every scenario that succeeds alone in the workspace of the batch and the `breaking scenario` reason.
shall [x5: agent the person (constant), x6: service the batches service (constant), x7: request "the request the trigger makes" (indexical), x10: reason `breaking scenario` (parameter)]
  while [x1: batch, x3: scenario, x4: workspace]
    status(x1) = `building`
    every [x2: task]
      of(x2, x1)
      scope
        status(x2) = `done`
    of(x4, x1)
    break#2(subject: x3, in: x4)
    not
      succeed alone(subject: x3, in: x4)
  if
    request(e1, batches.submit, subject: x5, object: x1)
  response [x8: failure]
    refuse(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x3)
    of(x8, x3)
    name(e4, subject: x6, object: x8)
    every [x9: scenario]
      succeed alone(subject: x9, in: x4)
      scope
        name(e5, subject: x6, object: x9)
    name(e6, subject: x6, object: x10)
```

## r31
From: i1421 r31.

```reading
While a batch is `building` and every task of the batch is `done` and a test run of the batch is `parallel` and a scenario breaks in the workspace of the batch and every scenario that breaks in the workspace of the batch succeeds alone in the workspace of the batch, when the person submits the batch, the batches service shall keep a proposed change of the batch, set the status of the batch to `in-review` and name every scenario that succeeds alone in the workspace of the batch.
shall [x7: agent the person (constant), x8: service the batches service (constant)]
  while [x1: batch, x3: test run, x4: scenario, x5: workspace]
    status(x1) = `building`
    every [x2: task]
      of(x2, x1)
      scope
        status(x2) = `done`
    of(x3, x1)
    parallelism(x3) = `parallel`
    of(x5, x1)
    break#2(subject: x4, in: x5)
    every [x6: scenario]
      break#2(subject: x6, in: x5)
      scope
        succeed alone(subject: x6, in: x5)
  when
    request(e1, batches.submit, subject: x7, object: x1)
  response [x9: proposed change]
    of(x9, x1)
    keep(e2, subject: x8, object: x9)
    initiates(e3, subject: x8, status(x1) = `in-review`)
    every [x10: scenario]
      succeed alone(subject: x10, in: x5)
      scope
        name(e4, subject: x8, object: x10)
```

## r32
From: i1421 r32.

```reading
While a batch is `building` and every task of the batch is `done` and a test run of the batch is `parallel` and a scenario breaks in the workspace of the batch and the scenario breaks alone in the workspace of the batch, if the person submits the batch, then the batches service shall refuse the request and name the scenario, the failure of the scenario, every scenario that succeeds alone in the workspace of the batch and the `breaking scenario` reason.
shall [x6: agent the person (constant), x7: service the batches service (constant), x8: request "the request the trigger makes" (indexical), x11: reason `breaking scenario` (parameter)]
  while [x1: batch, x3: test run, x4: scenario, x5: workspace]
    status(x1) = `building`
    every [x2: task]
      of(x2, x1)
      scope
        status(x2) = `done`
    of(x3, x1)
    parallelism(x3) = `parallel`
    of(x5, x1)
    break#2(subject: x4, in: x5)
    break alone(subject: x4, in: x5)
  if
    request(e1, batches.submit, subject: x6, object: x1)
  response [x9: failure]
    refuse(e2, subject: x7, object: x8)
    name(e3, subject: x7, object: x4)
    of(x9, x4)
    name(e4, subject: x7, object: x9)
    every [x10: scenario]
      succeed alone(subject: x10, in: x5)
      scope
        name(e5, subject: x7, object: x10)
    name(e6, subject: x7, object: x11)
```

## r33
From: i1421 r33.

```reading
While a batch is `building` and every task of the batch is `done` and a scenario breaks in the workspace of the batch and the scenario does not succeed alone in the workspace of the batch and the scenario does not break alone in the workspace of the batch, if the person submits the batch, then the batches service shall refuse the request and name the scenario, the failure of the scenario and the `breaking scenario` reason.
shall [x5: agent the person (constant), x6: service the batches service (constant), x7: request "the request the trigger makes" (indexical), x9: reason `breaking scenario` (parameter)]
  while [x1: batch, x3: scenario, x4: workspace]
    status(x1) = `building`
    every [x2: task]
      of(x2, x1)
      scope
        status(x2) = `done`
    of(x4, x1)
    break#2(subject: x3, in: x4)
    not
      succeed alone(subject: x3, in: x4)
    not
      break alone(subject: x3, in: x4)
  if
    request(e1, batches.submit, subject: x5, object: x1)
  response [x8: failure]
    refuse(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x3)
    of(x8, x3)
    name(e4, subject: x6, object: x8)
    name(e5, subject: x6, object: x9)
```

## r34
From: i1434 r34.

```reading
While a batch is `building` and every task of the batch is `done` and the workspace of the batch holds an uncommitted change, when the person submits the batch, the batches service shall keep a proposed change of the batch that does not hold the uncommitted change and set the status of the batch to `in-review`.
shall [x5: agent the person (constant), x6: service the batches service (constant)]
  while [x1: batch, x3: workspace, x4: uncommitted change]
    status(x1) = `building`
    every [x2: task]
      of(x2, x1)
      scope
        status(x2) = `done`
    of(x3, x1)
    in(x4, x3)
  when
    request(e1, batches.submit, subject: x5, object: x1)
  response [x7: proposed change]
    of(x7, x1)
    not
      in(x4, x7)
    keep(e2, subject: x6, object: x7)
    initiates(e3, subject: x6, status(x1) = `in-review`)
```

## r37
Retires: r36. From: i1706 r37.

```reading
While a batch is `building` and every task of the batch is `done` and the specification of the workspace of the batch holds a violation of a rule, if the person submits the batch, then the batches service shall refuse the request and name the rule and the violation detail of the violation.
shall [x7: agent the person (constant), x8: service the batches service (constant), x9: request "the request the trigger makes" (indexical)]
  while [x1: batch, x3: workspace, x4: specification, x5: violation, x6: rule]
    status(x1) = `building`
    every [x2: task]
      of(x2, x1)
      scope
        status(x2) = `done`
    of(x3, x1)
    of(x4, x3)
    of(x5, x6)
    in(x5, x4)
  if
    request(e1, batches.submit, subject: x7, object: x1)
  response [x10: violation detail]
    refuse(e2, subject: x8, object: x9)
    name(e3, subject: x8, object: x6)
    of(x10, x5)
    name(e4, subject: x8, object: x10)
```

## r38
From: i1737 r38.

```reading
While a batch is `building` and another batch is `awaiting-merge`, if the person reopens the batch with a review finding, then the batches service shall refuse the request and name a batch whose status is `building` and the `batch being built` reason.
shall [x3: agent the person (constant), x5: service the batches service (constant), x6: request "the request the trigger makes" (indexical), x8: reason `batch being built` (parameter)]
  while [x1: batch, x2: batch]
    status(x1) = `building`
    distinct(x2, x1)
    status(x2) = `awaiting-merge`
  if [x4: review finding]
    request(e1, batches.reopen, subject: x3, object: x2)
    param(e1, review finding, x4)
  response [x7: batch]
    refuse(e2, subject: x5, object: x6)
    status(x7) = `building`
    name(e3, subject: x5, object: x7)
    name(e4, subject: x5, object: x8)
```

## r39
Retires: r35. From: i1777 r39.

```reading
While a batch is `building` and every task of the batch is `done` and the workspace of the batch holds a capability and a requirement of the capability violates `v_s3`, if the person submits the batch, then the batches service shall refuse the request and name the requirement and `v_s3`.
shall [x6: rule `v_s3` (parameter), x7: agent the person (constant), x8: service the batches service (constant), x9: request "the request the trigger makes" (indexical)]
  while [x1: batch, x3: workspace, x4: capability, x5: requirement]
    status(x1) = `building`
    every [x2: task]
      of(x2, x1)
      scope
        status(x2) = `done`
    of(x3, x1)
    in(x4, x3)
    of(x5, x4)
    violate(subject: x5, object: x6)
  if
    request(e1, batches.submit, subject: x7, object: x1)
  response
    refuse(e2, subject: x8, object: x9)
    name(e3, subject: x8, object: x5)
    name(e4, subject: x8, object: x6)
```

## r40
From: b1196 r40.

```reading
While a test run of a batch selects a test and the test breaks, if the batches service refuses the request to submit the batch with the `breaking scenario` reason, then the batches service shall keep a test failure of the batch that has the test, set the batch operation of the test failure to `submit` and keep the error line of the test failure and the kept change of the test failure.
shall [x4: service the batches service (constant)]
  while [x1: test run, x2: batch, x3: test]
    of(x1, x2)
    select(subject: x1, object: x3)
    break#2(subject: x3)
  if [x5: request]
    request(x5, batches.submit, object: x2)
    refuse(e1, subject: x4, object: x5)
    reason(x5, "breaking scenario")
  response [x6: test failure, x7: error line, x8: kept change]
    of(x6, x2)
    of(x3, x6)
    keep(e2, subject: x4, object: x6)
    initiates(e3, subject: x4, batch operation(x6) = `submit`)
    of(x7, x6)
    keep(e4, subject: x4, object: x7)
    of(x8, x6)
    keep(e5, subject: x4, object: x8)
```

## r41
From: b1196 r41.

```reading
While a test run of a batch selects a test and the test breaks, when the batches service completes the request to submit the batch, the batches service shall keep a test failure of the batch that has the test, set the batch operation of the test failure to `submit` and keep the error line of the test failure and the kept change of the test failure.
shall [x4: service the batches service (constant)]
  while [x1: test run, x2: batch, x3: test]
    of(x1, x2)
    select(subject: x1, object: x3)
    break#2(subject: x3)
  when [x5: request]
    request(x5, batches.submit, object: x2)
    complete(e1, subject: x4, object: x5)
  response [x6: test failure, x7: error line, x8: kept change]
    of(x6, x2)
    of(x3, x6)
    keep(e2, subject: x4, object: x6)
    initiates(e3, subject: x4, batch operation(x6) = `submit`)
    of(x7, x6)
    keep(e4, subject: x4, object: x7)
    of(x8, x6)
    keep(e5, subject: x4, object: x8)
```

## r42
From: b1196 r42.

```reading
While a batch has a test failure, when the batches service completes the request to submit the batch, the batches service shall keep the test failure.
shall [x3: service the batches service (constant)]
  while [x1: batch, x2: test failure]
    of(x2, x1)
  when [x4: request]
    request(x4, batches.submit, object: x1)
    complete(e1, subject: x3, object: x4)
  response
    keep(e2, subject: x3, object: x2)
```

## r43
From: b1198 r43.

```reading
While a batch is `building` and every task of the batch is `done` and a test run of the batch selects a test whose verdict is `passed`, when the person submits the batch, the batches service shall keep a check result for the head of the batch that the test has.
shall [x5: agent the person (constant), x6: service the batches service (constant)]
  while [x1: batch, x3: test run, x4: test]
    status(x1) = `building`
    every [x2: task]
      of(x2, x1)
      scope
        status(x2) = `done`
    of(x3, x1)
    verdict(x4) = `passed`
    select(subject: x3, object: x4)
  when
    request(e1, batches.submit, subject: x5, object: x1)
  response [x7: check result, x8: head]
    of(x8, x1)
    for(x7, x8)
    of(x7, x4)
    keep(e2, subject: x6, object: x7)
```

## r44
From: i1838 r44.

```reading
While the status of an item in a batch is `needs-input` and a kept change cites the item and the workspace of a task of the item holds the kept change and the workspace of the batch holds the kept change, when the person submits the batch, the batches service shall keep a workspace of the batch that does not hold the kept change and keep the branch of the workspace of the task.
shall [x7: agent the person (constant), x8: service the batches service (constant)]
  while [x1: item, x2: batch, x3: kept change, x4: task, x5: workspace, x6: workspace]
    in(x1, x2)
    status(x1) = `needs-input`
    cite(subject: x3, object: x1)
    of(x4, x1)
    of(x5, x4)
    in(x3, x5)
    of(x6, x2)
    in(x3, x6)
  when
    request(e1, batches.submit, subject: x7, object: x2)
  response [x9: workspace, x10: branch]
    of(x9, x2)
    not
      in(x3, x9)
    keep(e2, subject: x8, object: x9)
    of(x10, x5)
    keep(e3, subject: x8, object: x10)
```

## r45
From: i1838 r45.

```reading
While the status of an item in a batch is `needs-input` and a task of the item has a changelog entry and the workspace of the batch holds a changelog that holds the changelog entry, when the person submits the batch, the batches service shall keep a changelog that does not hold the changelog entry.
shall [x7: agent the person (constant), x8: service the batches service (constant)]
  while [x1: item, x2: batch, x3: task, x4: changelog entry, x5: workspace, x6: changelog]
    in(x1, x2)
    status(x1) = `needs-input`
    of(x3, x1)
    of(x4, x3)
    of(x5, x2)
    in(x4, x6)
    in(x6, x5)
  when
    request(e1, batches.submit, subject: x7, object: x2)
  response [x9: changelog]
    not
      in(x4, x9)
    keep(e2, subject: x8, object: x9)
```

## r46
From: i1838 r46.

```reading
While the status of an item in a batch is `needs-input` and a kept change cites the item and the workspace of the batch holds the kept change and another item in the batch is `in-batch` and another kept change cites the item and the workspace of the batch holds the kept change and no kept change conflicts with a kept change, when the person submits the batch, the batches service shall keep a workspace of the batch that holds the kept change.
shall [x9: agent the person (constant), x10: service the batches service (constant)]
  while [x1: item, x2: batch, x3: kept change, x4: workspace, x5: item, x6: kept change]
    in(x1, x2)
    status(x1) = `needs-input`
    cite(subject: x3, object: x1)
    of(x4, x2)
    in(x3, x4)
    distinct(x5, x1)
    in(x5, x2)
    status(x5) = `in-batch`
    distinct(x6, x3)
    cite(subject: x6, object: x5)
    in(x6, x4)
    not [x7: kept change, x8: kept change]
      conflict(subject: x7, with: x8)
  when
    request(e1, batches.submit, subject: x9, object: x2)
  response [x11: workspace]
    of(x11, x2)
    in(x6, x11)
    keep(e2, subject: x10, object: x11)
```

## r47
From: i1838 r47.

```reading
While an item in a batch is `in-batch` and a kept change cites the item and the workspace of the batch holds the kept change and the kept change conflicts with another kept change that the workspace of the batch holds and the kept change cites another item in the batch and the status of the item is `needs-input`, if the person submits the batch, then the batches service shall refuse the request and name the item, every item in the batch that a kept change that conflicts with the kept change cites and the `conflicting kept change` reason.
shall [x7: agent the person (constant), x8: service the batches service (constant), x9: request "the request the trigger makes" (indexical), x12: reason `conflicting kept change` (parameter)]
  while [x1: item, x2: batch, x3: kept change, x4: workspace, x5: kept change, x6: item]
    in(x1, x2)
    status(x1) = `in-batch`
    cite(subject: x3, object: x1)
    of(x4, x2)
    in(x3, x4)
    distinct(x5, x3)
    in(x5, x4)
    conflict(subject: x3, with: x5)
    distinct(x6, x1)
    in(x6, x2)
    cite(subject: x5, object: x6)
    status(x6) = `needs-input`
  if
    request(e1, batches.submit, subject: x7, object: x2)
  response
    refuse(e2, subject: x8, object: x9)
    name(e3, subject: x8, object: x6)
    every [x10: item, x11: kept change]
      in(x10, x2)
      conflict(subject: x11, with: x5)
      cite(subject: x11, object: x10)
      scope
        name(e4, subject: x8, object: x10)
    name(e5, subject: x8, object: x12)
```

## r48
From: i1840 r48.

```reading
While a batch is `building` and every task of the batch is `done` and a shop file holds a context folder that holds a settings file and the settings file holds a context check and a kept change in the workspace of the batch touches a file and the context check watches the file and no test of the context check breaks, when the person submits the batch, the batches service shall keep a test run of the batch that selects every test of the context check, keep a proposed change of the batch and set the status of the batch to `in-review`.
shall [x11: agent the person (constant), x12: service the batches service (constant)]
  while [x1: batch, x3: shop file, x4: context folder, x5: settings file, x6: context check, x7: kept change, x8: workspace, x9: file]
    status(x1) = `building`
    every [x2: task]
      of(x2, x1)
      scope
        status(x2) = `done`
    in(x5, x4)
    in(x4, x3)
    in(x6, x5)
    of(x8, x1)
    in(x7, x8)
    touch(subject: x7, object: x9)
    watch(subject: x6, object: x9)
    not [x10: test]
      of(x10, x6)
      break#2(subject: x10)
  when
    request(e1, batches.submit, subject: x11, object: x1)
  response [x13: test run, x15: proposed change]
    of(x13, x1)
    every [x14: test]
      of(x14, x6)
      scope
        select(subject: x13, object: x14)
    keep(e2, subject: x12, object: x13)
    of(x15, x1)
    keep(e3, subject: x12, object: x15)
    initiates(e4, subject: x12, status(x1) = `in-review`)
```

## r49
From: i1840 r49.

```reading
While a batch is `building` and every task of the batch is `done` and a shop file holds a context folder that holds a settings file and the settings file holds a context check and no kept change in the workspace of the batch touches a file that the context check watches, when the person submits the batch, the batches service shall not keep a test run of the batch that selects a test of the context check.
shall [x10: agent the person (constant), x11: service the batches service (constant)]
  while [x1: batch, x3: shop file, x4: context folder, x5: settings file, x6: context check]
    status(x1) = `building`
    every [x2: task]
      of(x2, x1)
      scope
        status(x2) = `done`
    in(x5, x4)
    in(x4, x3)
    in(x6, x5)
    not [x7: kept change, x8: workspace, x9: file]
      of(x8, x1)
      in(x7, x8)
      watch(subject: x6, object: x9)
      touch(subject: x7, object: x9)
  when
    request(e1, batches.submit, subject: x10, object: x1)
  response
    not [x12: test run, x13: test]
      of(x12, x1)
      of(x13, x6)
      select(subject: x12, object: x13)
      keep(e2, subject: x11, object: x12)
```

## r51
From: i1847 r51.

```reading
While a batch is `building` and every task of the batch is `done` and a shop file holds a context folder that holds a settings file and the settings file holds a context check and a kept change in the workspace of the batch touches a file and the context check watches the file and a test of the context check breaks and the test succeeds alone in the workspace of the batch and no test of the context check breaks alone in the workspace of the batch, when the person submits the batch, the batches service shall keep a test failure of the batch that has the test, keep a proposed change of the batch and set the status of the batch to `in-review`.
shall [x12: agent the person (constant), x13: service the batches service (constant)]
  while [x1: batch, x3: shop file, x4: context folder, x5: settings file, x6: context check, x7: kept change, x8: workspace, x9: file, x10: test]
    status(x1) = `building`
    every [x2: task]
      of(x2, x1)
      scope
        status(x2) = `done`
    in(x5, x4)
    in(x4, x3)
    in(x6, x5)
    of(x8, x1)
    in(x7, x8)
    touch(subject: x7, object: x9)
    watch(subject: x6, object: x9)
    of(x10, x6)
    break#2(subject: x10)
    succeed alone#2(subject: x10, in: x8)
    not [x11: test]
      of(x11, x6)
      break alone#2(subject: x11, in: x8)
  when
    request(e1, batches.submit, subject: x12, object: x1)
  response [x14: test failure, x15: proposed change]
    of(x14, x1)
    of(x10, x14)
    keep(e2, subject: x13, object: x14)
    of(x15, x1)
    keep(e3, subject: x13, object: x15)
    initiates(e4, subject: x13, status(x1) = `in-review`)
```

## r52
Retires: r50. From: i1847 r52.

```reading
While a batch is `building` and every task of the batch is `done` and a shop file holds a context folder that holds a settings file and the context folder has a context name and the settings file holds a context check and a kept change in the workspace of the batch touches a file and the context check watches the file and a test of the context check breaks and the test does not succeed alone in the workspace of the batch, if the person submits the batch, then the batches service shall refuse the request and name the context name, the test and the `breaking scenario` reason.
shall [x12: agent the person (constant), x13: service the batches service (constant), x14: request "the request the trigger makes" (indexical), x15: reason `breaking scenario` (parameter)]
  while [x1: batch, x3: shop file, x4: context folder, x5: settings file, x6: context name, x7: context check, x8: kept change, x9: workspace, x10: file, x11: test]
    status(x1) = `building`
    every [x2: task]
      of(x2, x1)
      scope
        status(x2) = `done`
    in(x5, x4)
    in(x4, x3)
    of(x6, x4)
    in(x7, x5)
    of(x9, x1)
    in(x8, x9)
    touch(subject: x8, object: x10)
    watch(subject: x7, object: x10)
    of(x11, x7)
    break#2(subject: x11)
    not
      succeed alone#2(subject: x11, in: x9)
  if
    request(e1, batches.submit, subject: x12, object: x1)
  response
    refuse(e2, subject: x13, object: x14)
    name(e3, subject: x13, object: x6)
    name(e4, subject: x13, object: x11)
    name(e5, subject: x13, object: x15)
```

## r53
From: i1847 r53.

```reading
While a batch is `awaiting-merge` and the workspace of the batch holds a base merge and a shop file holds a context folder that holds a settings file and the settings file holds a context check and a kept change in the workspace of the batch touches a file and the context check watches the file and no test of the context check breaks, when the person submits the batch, the batches service shall keep a test run of the batch that selects every test of the context check, keep a proposed change of the batch and set the status of the batch to `in-review`.
shall [x11: agent the person (constant), x12: service the batches service (constant)]
  while [x1: batch, x2: workspace, x3: base merge, x4: shop file, x5: context folder, x6: settings file, x7: context check, x8: kept change, x9: file]
    status(x1) = `awaiting-merge`
    of(x2, x1)
    in(x3, x2)
    in(x6, x5)
    in(x5, x4)
    in(x7, x6)
    in(x8, x2)
    touch(subject: x8, object: x9)
    watch(subject: x7, object: x9)
    not [x10: test]
      of(x10, x7)
      break#2(subject: x10)
  when
    request(e1, batches.submit, subject: x11, object: x1)
  response [x13: test run, x15: proposed change]
    of(x13, x1)
    every [x14: test]
      of(x14, x7)
      scope
        select(subject: x13, object: x14)
    keep(e2, subject: x12, object: x13)
    of(x15, x1)
    keep(e3, subject: x12, object: x15)
    initiates(e4, subject: x12, status(x1) = `in-review`)
```

## r54
From: i1847 r54.

```reading
While a batch is `awaiting-merge` and the workspace of the batch holds a base merge and a shop file holds a context folder that holds a settings file and the context folder has a context name and the settings file holds a context check and a kept change in the workspace of the batch touches a file and the context check watches the file and a test of the context check breaks and the test does not succeed alone in the workspace of the batch, if the person submits the batch, then the batches service shall refuse the request and name the context name, the test and the `breaking scenario` reason.
shall [x12: agent the person (constant), x13: service the batches service (constant), x14: request "the request the trigger makes" (indexical), x15: reason `breaking scenario` (parameter)]
  while [x1: batch, x2: workspace, x3: base merge, x4: shop file, x5: context folder, x6: settings file, x7: context name, x8: context check, x9: kept change, x10: file, x11: test]
    status(x1) = `awaiting-merge`
    of(x2, x1)
    in(x3, x2)
    in(x6, x5)
    in(x5, x4)
    of(x7, x5)
    in(x8, x6)
    in(x9, x2)
    touch(subject: x9, object: x10)
    watch(subject: x8, object: x10)
    of(x11, x8)
    break#2(subject: x11)
    not
      succeed alone#2(subject: x11, in: x2)
  if
    request(e1, batches.submit, subject: x12, object: x1)
  response
    refuse(e2, subject: x13, object: x14)
    name(e3, subject: x13, object: x7)
    name(e4, subject: x13, object: x11)
    name(e5, subject: x13, object: x15)
```
