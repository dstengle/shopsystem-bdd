# transactions: every live line with its intended reading

## r2
From: i1689 r2.

```reading
When the product service reads the state of a transaction, the transactions service shall return the transaction.
shall [x1: service the product service (constant), x3: service the transactions service (constant)]
  when [x2: transaction]
    request(e1, transactions.read state, subject: x1, the state of: x2)
  response
    return(e2, subject: x3, object: x2)
```

## r3
From: i1688 r3.

```reading
While a transaction is `open`, when the context service answers the transaction with the status `accepted`, the transactions service shall set the status of the transaction to `accepted` and complete the request.
shall [x2: service the context service (constant), x3: service the transactions service (constant), x4: request "the request the trigger makes" (indexical)]
  while [x1: transaction]
    status(x1) = `open`
  when
    request(e1, transactions.answer, subject: x2, object: x1)
    param(e1, status, `accepted`)
  response
    initiates(e2, subject: x3, status(x1) = `accepted`)
    complete(e3, subject: x3, object: x4)
```

## r4
From: i1688 r4.

```reading
While a transaction is `open`, when the context service answers the transaction with a reason and the status `countered`, the transactions service shall set the status of the transaction to `countered`, keep the reason of the transaction and complete the request.
shall [x2: service the context service (constant), x4: service the transactions service (constant), x6: request "the request the trigger makes" (indexical)]
  while [x1: transaction]
    status(x1) = `open`
  when [x3: reason]
    request(e1, transactions.answer, subject: x2, object: x1)
    param(e1, reason, x3)
    param(e1, status, `countered`)
  response [x5: reason]
    initiates(e2, subject: x4, status(x1) = `countered`)
    of(x5, x1)
    keep(e3, subject: x4, object: x5)
    complete(e4, subject: x4, object: x6)
```

## r5
From: i1688 r5.

```reading
If the context service answers a transaction with the status `countered` and without a reason, then the transactions service shall refuse the request and name the reason.
shall [x1: service the context service (constant), x3: service the transactions service (constant), x4: request "the request the trigger makes" (indexical)]
  if [x2: transaction]
    request(e1, transactions.answer, subject: x1, object: x2)
    param(e1, status, `countered`)
    noparam(e1, reason)
  response [x5: reason]
    refuse(e2, subject: x3, object: x4)
    of(x5, x2)
    name(e3, subject: x3, object: x5)
```

## r6
From: i1688 r6.

```reading
While the status of a transaction is not `open`, if the context service answers the transaction, then the transactions service shall refuse the request and name the transaction and the status of the transaction.
shall [x2: service the context service (constant), x3: service the transactions service (constant), x4: request "the request the trigger makes" (indexical)]
  while [x1: transaction]
    not
      status(x1) = `open`
  if
    request(e1, transactions.answer, subject: x2, object: x1)
  response [x5: status]
    refuse(e2, subject: x3, object: x4)
    name(e3, subject: x3, object: x1)
    status(x1) = x5
    name(e4, subject: x3, object: x5)
```

## r7
From: i1688 r7.

```reading
While a transaction is `accepted`, when the context service delivers the transaction with a resolution, the transactions service shall set the status of the transaction to `delivered`, keep the resolution of the transaction and complete the request.
shall [x2: service the context service (constant), x4: service the transactions service (constant), x6: request "the request the trigger makes" (indexical)]
  while [x1: transaction]
    status(x1) = `accepted`
  when [x3: resolution]
    request(e1, transactions.deliver, subject: x2, object: x1)
    param(e1, resolution, x3)
  response [x5: resolution]
    initiates(e2, subject: x4, status(x1) = `delivered`)
    of(x5, x1)
    keep(e3, subject: x4, object: x5)
    complete(e4, subject: x4, object: x6)
```

## r8
From: i1688 r8.

```reading
While the status of a transaction is not `accepted`, if the context service delivers the transaction, then the transactions service shall refuse the request and name the transaction and the status of the transaction.
shall [x2: service the context service (constant), x3: service the transactions service (constant), x4: request "the request the trigger makes" (indexical)]
  while [x1: transaction]
    not
      status(x1) = `accepted`
  if
    request(e1, transactions.deliver, subject: x2, object: x1)
  response [x5: status]
    refuse(e2, subject: x3, object: x4)
    name(e3, subject: x3, object: x1)
    status(x1) = x5
    name(e4, subject: x3, object: x5)
```

## r9
Retires: r1. From: i1694 r9.

```reading
When the product service opens a transaction for a slice, the transactions service shall keep the transaction whose status is `open` and complete the request.
shall [x1: service the product service (constant), x4: service the transactions service (constant), x5: request "the request the trigger makes" (indexical)]
  when [x2: transaction, x3: slice]
    for(x2, x3)
    request(e1, transactions.open, subject: x1, object: x2)
  response
    status(x2) = `open`
    keep(e2, subject: x4, object: x2)
    complete(e3, subject: x4, object: x5)
```
