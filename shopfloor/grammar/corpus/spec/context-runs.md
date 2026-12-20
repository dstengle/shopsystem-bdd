# context-runs: every live line with its intended reading

## r1
From: i1688 r1.

```reading
When the context service runs a transaction, the context service shall answer the transaction with the status `accepted`.
shall [x1: service the context service (constant)]
  when [x2: transaction]
    request(e1, context.run, subject: x1, object: x2)
  response
    request(e2, transactions.answer, subject: x1, object: x2)
    param(e2, status, `accepted`)
```

## r3
From: i1688 r3.

```reading
If the transactions service refuses the request to answer a transaction, then the context service shall refuse the request to run the transaction and name the transaction.
shall [x1: service the transactions service (constant), x4: service the context service (constant)]
  if [x2: request, x3: transaction]
    request(x2, transactions.answer, object: x3)
    refuse(e1, subject: x1, object: x2)
  response [x5: request]
    request(x5, context.run, object: x3)
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x3)
```

## r5
From: i1688 r5.

```reading
If the designers service fails the request to design a transaction, then the context service shall refuse the request to run the transaction and name the transaction.
shall [x1: service the designers service (constant), x4: service the context service (constant)]
  if [x2: request, x3: transaction]
    request(x2, designers.design, object: x3)
    fail(e1, subject: x1, object: x2)
  response [x5: request]
    request(x5, context.run, object: x3)
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x3)
```

## r6
From: i1688 r6.

```reading
When the shapers service completes the request to shape a transaction, the context service shall open a batch.
shall [x1: service the shapers service (constant), x4: service the context service (constant)]
  when [x2: request, x3: transaction]
    request(x2, shapers.shape, object: x3)
    complete(e1, subject: x1, object: x2)
  response [x5: batch]
    request(e2, batches.open, subject: x4, object: x5)
```

## r7
From: i1688 r7.

```reading
If the shapers service fails the request to shape a transaction, then the context service shall refuse the request to run the transaction and name the transaction.
shall [x1: service the shapers service (constant), x4: service the context service (constant)]
  if [x2: request, x3: transaction]
    request(x2, shapers.shape, object: x3)
    fail(e1, subject: x1, object: x2)
  response [x5: request]
    request(x5, context.run, object: x3)
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x3)
```

## r8
From: i1688 r8.

```reading
When the batches service completes the request to open a batch, the context service shall run the batch.
shall [x1: service the batches service (constant), x4: service the context service (constant)]
  when [x2: request, x3: batch]
    request(x2, batches.open, object: x3)
    complete(e1, subject: x1, object: x2)
  response
    request(e2, batches.run, subject: x4, object: x3)
```

## r9
From: i1688 r9.

```reading
While a transaction is `accepted`, if the batches service refuses the request to open a batch, then the context service shall refuse the request to run the transaction and name the transaction.
shall [x2: service the batches service (constant), x5: service the context service (constant)]
  while [x1: transaction]
    status(x1) = `accepted`
  if [x3: request, x4: batch]
    request(x3, batches.open, object: x4)
    refuse(e1, subject: x2, object: x3)
  response [x6: request]
    request(x6, context.run, object: x1)
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x1)
```

## r10
From: i1688 r10.

```reading
While a transaction is `accepted` and an item whose status is not `delivered` serves the transaction, when the batches service completes the request to run a batch, the context service shall open a batch.
shall [x3: service the batches service (constant), x6: service the context service (constant)]
  while [x1: transaction, x2: item]
    status(x1) = `accepted`
    not
      status(x2) = `delivered`
    serve#6(subject: x2, object: x1)
  when [x4: request, x5: batch]
    request(x4, batches.run, object: x5)
    complete(e1, subject: x3, object: x4)
  response [x7: batch]
    request(e2, batches.open, subject: x6, object: x7)
```

## r12
From: i1688 r12.

```reading
While a transaction is `accepted`, if the batches service refuses the request to run a batch, then the context service shall refuse the request to run the transaction and name the batch.
shall [x2: service the batches service (constant), x5: service the context service (constant)]
  while [x1: transaction]
    status(x1) = `accepted`
  if [x3: request, x4: batch]
    request(x3, batches.run, object: x4)
    refuse(e1, subject: x2, object: x3)
  response [x6: request]
    request(x6, context.run, object: x1)
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x4)
```

## r13
From: i1688 r13.

```reading
When the transactions service completes the request to deliver a transaction, the context service shall complete the request to run the transaction.
shall [x1: service the transactions service (constant), x4: service the context service (constant)]
  when [x2: request, x3: transaction]
    request(x2, transactions.deliver, object: x3)
    complete(e1, subject: x1, object: x2)
  response [x5: request]
    request(x5, context.run, object: x3)
    complete(e2, subject: x4, object: x5)
```

## r14
From: i1688 r14.

```reading
If the transactions service refuses the request to deliver a transaction, then the context service shall refuse the request to run the transaction and name the transaction.
shall [x1: service the transactions service (constant), x4: service the context service (constant)]
  if [x2: request, x3: transaction]
    request(x2, transactions.deliver, object: x3)
    refuse(e1, subject: x1, object: x2)
  response [x5: request]
    request(x5, context.run, object: x3)
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x3)
```

## r17
From: i1692 r17.

```reading
If the context service fails the request to find the upstream use cases of a transaction, then the context service shall refuse the request to run the transaction and name the transaction.
shall [x1: service the context service (constant)]
  if [x2: request, x3: transaction]
    request(x2, context.find upstream use cases, the upstream use cases of: x3)
    fail(e1, subject: x1, object: x2)
  response [x4: request]
    request(x4, context.run, object: x3)
    refuse(e2, subject: x1, object: x4)
    name(e3, subject: x1, object: x3)
```

## r18
From: i1692 r18.

```reading
While a transaction needs no transaction, when the context service completes the request to find the upstream use cases of the transaction, the context service shall shape the transaction with the design-decision of the transaction.
shall [x3: service the context service (constant)]
  while [x1: transaction]
    not [x2: transaction]
      need#2(subject: x1, object: x2)
  when [x4: request]
    request(x4, context.find upstream use cases, the upstream use cases of: x1)
    complete(e1, subject: x3, object: x4)
  response [x5: design-decision]
    of(x5, x1)
    request(e2, shapers.shape, subject: x3, object: x1)
    param(e2, design-decision, x5)
```

## r19
From: i1692 r19.

```reading
While a transaction needs at least one transaction, when the context service completes the request to find the upstream use cases of the transaction, the context service shall open every transaction that the transaction needs.
shall [x3: service the context service (constant)]
  while [x1: transaction]
    count at least 1 [x2: transaction]
      scope
        need#2(subject: x1, object: x2)
  when [x4: request]
    request(x4, context.find upstream use cases, the upstream use cases of: x1)
    complete(e1, subject: x3, object: x4)
  response
    every [x5: transaction]
      need#2(subject: x1, object: x5)
      scope
        request(e2, transactions.open, subject: x3, object: x5)
```

## r20
From: i1692 r20.

```reading
While a transaction needs a transaction, when the transactions service completes the request to open the transaction, the context service shall read the state of the transaction.
shall [x3: service the transactions service (constant), x5: service the context service (constant)]
  while [x1: transaction, x2: transaction]
    need#2(subject: x1, object: x2)
  when [x4: request]
    request(x4, transactions.open, object: x2)
    complete(e1, subject: x3, object: x4)
  response
    request(e2, transactions.read state, subject: x5, the state of: x2)
```

## r21
From: i1692 r21.

```reading
While a transaction needs a transaction and the transaction is `open`, when the transactions service completes the request to read the state of the transaction, the context service shall read the state of the transaction.
shall [x3: service the transactions service (constant), x5: service the context service (constant)]
  while [x1: transaction, x2: transaction]
    need#2(subject: x1, object: x2)
    status(x2) = `open`
  when [x4: request]
    request(x4, transactions.read state, the state of: x2)
    complete(e1, subject: x3, object: x4)
  response
    request(e2, transactions.read state, subject: x5, the state of: x2)
```

## r23
From: i1692 r23.

```reading
While a transaction needs a transaction and the transaction is `countered`, when the transactions service completes the request to read the state of the transaction, the context service shall design every transaction that needs the transaction.
shall [x3: service the transactions service (constant), x5: service the context service (constant)]
  while [x1: transaction, x2: transaction]
    need#2(subject: x1, object: x2)
    status(x2) = `countered`
  when [x4: request]
    request(x4, transactions.read state, the state of: x2)
    complete(e1, subject: x3, object: x4)
  response
    every [x6: transaction]
      need#2(subject: x6, object: x2)
      scope
        request(e2, designers.design, subject: x5, object: x6)
```

## r28
Retires: r11. From: i1693 r28.

```reading
While a transaction is `accepted` and the status of every item that serves the transaction is `delivered` and the transaction needs no transaction, when the batches service completes the request to run a batch, the context service shall deliver the transaction with a resolution.
shall [x4: service the batches service (constant), x7: service the context service (constant)]
  while [x1: transaction]
    status(x1) = `accepted`
    every [x2: item]
      serve#6(subject: x2, object: x1)
      scope
        status(x2) = `delivered`
    not [x3: transaction]
      need#2(subject: x1, object: x3)
  when [x5: request, x6: batch]
    request(x5, batches.run, object: x6)
    complete(e1, subject: x4, object: x5)
  response [x8: resolution]
    request(e2, transactions.deliver, subject: x7, object: x1)
    param(e2, resolution, x8)
```

## r29
From: i1693 r29.

```reading
While a transaction is `accepted` and the status of every item that serves the transaction is `delivered` and the transaction needs at least one transaction whose status is not `delivered`, when the batches service completes the request to run a batch, the context service shall read the state of every transaction that the transaction needs.
shall [x4: service the batches service (constant), x7: service the context service (constant)]
  while [x1: transaction]
    status(x1) = `accepted`
    every [x2: item]
      serve#6(subject: x2, object: x1)
      scope
        status(x2) = `delivered`
    count at least 1 [x3: transaction]
      not
        status(x3) = `delivered`
      scope
        need#2(subject: x1, object: x3)
  when [x5: request, x6: batch]
    request(x5, batches.run, object: x6)
    complete(e1, subject: x4, object: x5)
  response
    every [x8: transaction]
      need#2(subject: x1, object: x8)
      scope
        request(e2, transactions.read state, subject: x7, the state of: x8)
```

## r30
Retires: r22. From: i1693 r30.

```reading
While a transaction needs a transaction and the transaction is `accepted` and the transaction has a test double, when the transactions service completes the request to read the state of the transaction, the context service shall read the state of the transaction.
shall [x4: service the transactions service (constant), x6: service the context service (constant)]
  while [x1: transaction, x2: transaction, x3: test double]
    need#2(subject: x1, object: x2)
    status(x2) = `accepted`
    of(x3, x2)
  when [x5: request]
    request(x5, transactions.read state, the state of: x2)
    complete(e1, subject: x4, object: x5)
  response
    request(e2, transactions.read state, subject: x6, the state of: x2)
```

## r31
Retires: r24. From: i1693 r31.

```reading
While a transaction needs no transaction whose status is not `delivered` and the transaction needs a transaction and the transaction has a test double, when the transactions service completes the request to read the state of the transaction, the context service shall integrate every transaction that needs the transaction.
shall [x5: service the transactions service (constant), x7: service the context service (constant)]
  while [x1: transaction, x3: transaction, x4: test double]
    not [x2: transaction]
      not
        status(x2) = `delivered`
      need#2(subject: x1, object: x2)
    need#2(subject: x1, object: x3)
    of(x4, x3)
  when [x6: request]
    request(x6, transactions.read state, the state of: x3)
    complete(e1, subject: x5, object: x6)
  response
    every [x8: transaction]
      need#2(subject: x8, object: x3)
      scope
        request(e2, context.integrate, subject: x7, object: x8)
```

## r32
From: i1693 r32.

```reading
When the context service completes the request to integrate a transaction, the context service shall deliver the transaction with a resolution.
shall [x1: service the context service (constant)]
  when [x2: request, x3: transaction]
    request(x2, context.integrate, object: x3)
    complete(e1, subject: x1, object: x2)
  response [x4: resolution]
    request(e2, transactions.deliver, subject: x1, object: x3)
    param(e2, resolution, x4)
```

## r33
From: i1693 r33.

```reading
While a transaction needs a transaction and the status of the transaction is not `open` and the status of the transaction is not `countered` and the transaction has no test double, when the transactions service completes the request to read the state of the transaction, the context service shall stub the upstream port of the transaction.
shall [x4: service the transactions service (constant), x6: service the context service (constant)]
  while [x1: transaction, x2: transaction]
    need#2(subject: x1, object: x2)
    not
      status(x2) = `open`
    not
      status(x2) = `countered`
    not [x3: test double]
      of(x3, x2)
  when [x5: request]
    request(x5, transactions.read state, the state of: x2)
    complete(e1, subject: x4, object: x5)
  response
    request(e2, context.stub upstream port, subject: x6, the upstream port of: x2)
```

## r34
From: i1693 r34.

```reading
While a transaction needs no transaction that has no test double and the transaction needs a transaction, when the context service completes the request to stub the upstream port of the transaction, the context service shall shape every transaction that needs the transaction with the design-decision of the transaction.
shall [x5: service the context service (constant)]
  while [x1: transaction, x4: transaction]
    not [x2: transaction]
      not [x3: test double]
        of(x3, x2)
      need#2(subject: x1, object: x2)
    need#2(subject: x1, object: x4)
  when [x6: request]
    request(x6, context.stub upstream port, the upstream port of: x4)
    complete(e1, subject: x5, object: x6)
  response
    every [x7: transaction]
      need#2(subject: x7, object: x4)
      scope [x8: design-decision]
        of(x8, x7)
        request(e2, shapers.shape, subject: x5, object: x7)
        param(e2, design-decision, x8)
```

## r35
From: i1693 r35.

```reading
While a transaction is `accepted` and the status of every item that serves the transaction is `delivered` and the transaction needs at least one transaction and the transaction needs no transaction whose status is not `delivered`, when the batches service completes the request to run a batch, the context service shall integrate the transaction.
shall [x5: service the batches service (constant), x8: service the context service (constant)]
  while [x1: transaction]
    status(x1) = `accepted`
    every [x2: item]
      serve#6(subject: x2, object: x1)
      scope
        status(x2) = `delivered`
    count at least 1 [x3: transaction]
      scope
        need#2(subject: x1, object: x3)
    not [x4: transaction]
      not
        status(x4) = `delivered`
      need#2(subject: x1, object: x4)
  when [x6: request, x7: batch]
    request(x6, batches.run, object: x7)
    complete(e1, subject: x5, object: x6)
  response
    request(e2, context.integrate, subject: x8, object: x1)
```

## r36
From: i1693 r36.

```reading
If the context service refuses the request to integrate a transaction with an item, then the context service shall report a defect in the item.
shall [x1: service the context service (constant)]
  if [x2: request, x3: transaction, x4: item]
    request(x2, context.integrate, object: x3)
    refuse(e1, subject: x1, object: x2)
    result(x2, x4)
  response [x5: defect]
    request(e2, measurement.report, subject: x1, object: x5, in: x4)
```

## r37
From: i1693 r37.

```reading
When the measurement service completes the request to report a defect in an item, the context service shall remedy the item.
shall [x1: service the measurement service (constant), x5: service the context service (constant)]
  when [x2: request, x3: defect, x4: item]
    request(x2, measurement.report, object: x3, in: x4)
    complete(e1, subject: x1, object: x2)
  response
    request(e2, shapers.remedy, subject: x5, object: x4)
```

## r38
From: i1693 r38.

```reading
When the shapers service completes the request to remedy an item, the context service shall open a batch.
shall [x1: service the shapers service (constant), x4: service the context service (constant)]
  when [x2: request, x3: item]
    request(x2, shapers.remedy, object: x3)
    complete(e1, subject: x1, object: x2)
  response [x5: batch]
    request(e2, batches.open, subject: x4, object: x5)
```

## r39
From: i1693 r39.

```reading
If the shapers service fails the request to remedy an item that serves a transaction, then the context service shall refuse the request to run the transaction and name the item.
shall [x1: service the shapers service (constant), x5: service the context service (constant)]
  if [x2: request, x3: item, x4: transaction]
    serve#6(subject: x3, object: x4)
    request(x2, shapers.remedy, object: x3)
    fail(e1, subject: x1, object: x2)
  response [x6: request]
    request(x6, context.run, object: x4)
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x3)
```

## r41
From: i1705 r41.

```reading
While a context run that holds a transaction is `running`, if the mailbox watcher receives the transaction, then the context service shall refuse the request and name the transaction.
shall [x3: agent the mailbox watcher (constant), x4: service the context service (constant), x5: request "the request the trigger makes" (indexical)]
  while [x1: context run, x2: transaction]
    in(x2, x1)
    status(x1) = `running`
  if
    request(e1, context.receive, subject: x3, object: x2)
  response
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x2)
```

## r42
Retires: r40. From: i1716 r42.

```reading
When the mailbox watcher receives a transaction without a mode, the context service shall set the mode of the transaction to `delegated`, run the transaction and complete the request.
shall [x1: agent the mailbox watcher (constant), x3: service the context service (constant), x4: request "the request the trigger makes" (indexical)]
  when [x2: transaction]
    request(e1, context.receive, subject: x1, object: x2)
    noparam(e1, mode)
  response
    initiates(e2, subject: x3, mode(x2) = `delegated`)
    request(e3, context.run, subject: x3, object: x2)
    complete(e4, subject: x3, object: x4)
```

## r43
From: i1716 r43.

```reading
When the mailbox watcher receives a transaction with the mode `involved`, the context service shall set the mode of the transaction to `involved`, run the transaction and complete the request.
shall [x1: agent the mailbox watcher (constant), x3: service the context service (constant), x4: request "the request the trigger makes" (indexical)]
  when [x2: transaction]
    request(e1, context.receive, subject: x1, object: x2)
    param(e1, mode, `involved`)
  response
    initiates(e2, subject: x3, mode(x2) = `involved`)
    request(e3, context.run, subject: x3, object: x2)
    complete(e4, subject: x3, object: x4)
```

## r44
From: i1716 r44.

```reading
When the person changes the mode of a transaction with the mode `involved`, the context service shall set the mode of the transaction to `involved` and complete the request.
shall [x1: agent the person (constant), x3: service the context service (constant), x4: request "the request the trigger makes" (indexical)]
  when [x2: transaction]
    request(e1, context.change mode, subject: x1, the mode of: x2)
    param(e1, mode, `involved`)
  response
    initiates(e2, subject: x3, mode(x2) = `involved`)
    complete(e3, subject: x3, object: x4)
```

## r45
From: i1716 r45.

```reading
When the person changes the mode of a transaction with the mode `delegated`, the context service shall set the mode of the transaction to `delegated` and complete the request.
shall [x1: agent the person (constant), x3: service the context service (constant), x4: request "the request the trigger makes" (indexical)]
  when [x2: transaction]
    request(e1, context.change mode, subject: x1, the mode of: x2)
    param(e1, mode, `delegated`)
  response
    initiates(e2, subject: x3, mode(x2) = `delegated`)
    complete(e3, subject: x3, object: x4)
```

## r47
Retires: r46. From: i1720 r47.

```reading
While a transaction is `accepted`, when the transactions service completes the request to answer the transaction, the context service shall design the transaction.
shall [x2: service the transactions service (constant), x4: service the context service (constant)]
  while [x1: transaction]
    status(x1) = `accepted`
  when [x3: request]
    request(x3, transactions.answer, object: x1)
    complete(e1, subject: x2, object: x3)
  response
    request(e2, designers.design, subject: x4, object: x1)
```

## r48
From: i1720 r48.

```reading
When the designers service completes the request to design a transaction and returns a design-decision, the context service shall tell the person about the transaction.
shall [x1: service the designers service (constant), x5: service the context service (constant)]
  when [x2: request, x3: transaction, x4: design-decision]
    request(x2, designers.design, object: x3)
    complete(e1, subject: x1, object: x2)
    result(x2, x4)
  response
    request(e2, questions.tell about transaction, subject: x5, the person about: x3)
```

## r49
From: i1720 r49.

```reading
If the designers service completes the request to design a transaction and returns a design-decision that names an external dependency that the bounded context of the transaction does not hold, then the context service shall ask the person about the transaction.
shall [x1: service the designers service (constant), x7: service the context service (constant)]
  if [x2: request, x3: transaction, x4: design-decision, x5: external dependency, x6: bounded context]
    request(x2, designers.design, object: x3)
    complete(e1, subject: x1, object: x2)
    of(x6, x3)
    not
      in(x5, x6)
    name#2(subject: x4, object: x5)
    result(x2, x4)
  response
    request(e2, questions.ask about transaction, subject: x7, the person about: x3)
```

## r50
From: i1720 r50.

```reading
When the questions service completes the request to ask the person about a transaction and returns a design-decision, the context service shall find the upstream use cases of the transaction with the design-decision.
shall [x1: service the questions service (constant), x5: service the context service (constant)]
  when [x2: request, x3: transaction, x4: design-decision]
    request(x2, questions.ask about transaction, the person about: x3)
    complete(e1, subject: x1, object: x2)
    result(x2, x4)
  response
    request(e2, context.find upstream use cases, subject: x5, the upstream use cases of: x3)
    param(e2, design-decision, x4)
```

## r51
Retires: r16. From: i1720 r51.

```reading
When the questions service completes the request to tell the person about a transaction, the context service shall find the upstream use cases of the transaction with the design-decision of the transaction.
shall [x1: service the questions service (constant), x4: service the context service (constant)]
  when [x2: request, x3: transaction]
    request(x2, questions.tell about transaction, the person about: x3)
    complete(e1, subject: x1, object: x2)
  response [x5: design-decision]
    of(x5, x3)
    request(e2, context.find upstream use cases, subject: x4, the upstream use cases of: x3)
    param(e2, design-decision, x5)
```
