# transactions: every live line with its intended reading

## r1
From: i1689 r1.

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
