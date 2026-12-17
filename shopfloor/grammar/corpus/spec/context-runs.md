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

## r2
From: i1688 r2.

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

## r4
From: i1688 r4.

```reading
When the designers service completes the request to design a transaction and returns a design-decision, the context service shall shape the transaction with the design-decision.
shall [x1: service the designers service (constant), x5: service the context service (constant)]
  when [x2: request, x3: transaction, x4: design-decision]
    request(x2, designers.design, object: x3)
    complete(e1, subject: x1, object: x2)
    result(x2, x4)
  response
    request(e2, shapers.shape, subject: x5, object: x3)
    param(e2, design-decision, x4)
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
    serve#4(subject: x2, object: x1)
  when [x4: request, x5: batch]
    request(x4, batches.run, object: x5)
    complete(e1, subject: x3, object: x4)
  response [x7: batch]
    request(e2, batches.open, subject: x6, object: x7)
```

## r11
From: i1688 r11.

```reading
While a transaction is `accepted` and the status of every item that serves the transaction is `delivered`, when the batches service completes the request to run a batch, the context service shall deliver the transaction with a resolution.
shall [x3: service the batches service (constant), x6: service the context service (constant)]
  while [x1: transaction]
    status(x1) = `accepted`
    every [x2: item]
      serve#4(subject: x2, object: x1)
      scope
        status(x2) = `delivered`
  when [x4: request, x5: batch]
    request(x4, batches.run, object: x5)
    complete(e1, subject: x3, object: x4)
  response [x7: resolution]
    request(e2, transactions.deliver, subject: x6, object: x1)
    param(e2, resolution, x7)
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

## r15
From: i1688 r15.

```reading
When the person receives a transaction, the context service shall run the transaction and complete the request.
shall [x1: agent the person (constant), x3: service the context service (constant), x4: request "the request the trigger makes" (indexical)]
  when [x2: transaction]
    request(e1, context.receive, subject: x1, object: x2)
  response
    request(e2, context.run, subject: x3, object: x2)
    complete(e3, subject: x3, object: x4)
```
