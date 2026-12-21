---
id: capability/missingmass.io/shopsystem/shopsystem-bdd/transactions
kind: capability
title: Transactions
narrator: the product service
group: service
module: transactions
specifies: service transactions
language: codified-2
retired: [g1, r1]
unbuilt: []
---

# Transactions

## Purpose
The transactions one shop asks of another through a driven port: a transaction opened for a slice with the use case name it asks and the bounded context that holds the use case, and its state read, whichever adapter keeps it; the first adapter keeps each transaction as messaging keeps a thread, in messaging's file mailbox, so that no shop reads another's files.

## Behaviour
### [r2] The state of a transaction is read through the port alone
When the product service reads the state of a transaction, the transactions service shall return the transaction.
Relied on by: product#r126, product#r127, product#r128

### [r3] An open transaction answered with an acceptance is accepted
While a transaction is `open`, when the context service answers the transaction with the status `accepted`, the transactions service shall set the status of the transaction to `accepted` and complete the request.
Relied on by: context-runs#r1

### [r4] An open transaction answered with a counter is countered and keeps its reason
While a transaction is `open`, when the context service answers the transaction with a reason and the status `countered`, the transactions service shall set the status of the transaction to `countered`, keep the reason of the transaction and complete the request.
Relied on by: context-runs#r1

### [r5] A counter without a reason is refused, naming the reason
If the context service answers a transaction with the status `countered` and without a reason, then the transactions service shall refuse the request and name the reason.
Relied on by: context-runs#r1

### [r6] A transaction answered once is not answered again
While the status of a transaction is not `open`, if the context service answers the transaction, then the transactions service shall refuse the request and name the transaction and the status of the transaction.
Relied on by: context-runs#r1

### [r7] An accepted transaction delivered is delivered and keeps its resolution
While a transaction is `accepted`, when the context service delivers the transaction with a resolution, the transactions service shall set the status of the transaction to `delivered`, keep the resolution of the transaction and complete the request.
Relied on by: context-runs#r28, context-runs#r32

### [r8] A transaction not accepted is not delivered
While the status of a transaction is not `accepted`, if the context service delivers the transaction, then the transactions service shall refuse the request and name the transaction and the status of the transaction.
Relied on by: context-runs#r28, context-runs#r32

### [r9] A transaction opened for a slice is kept open
When the product service opens a transaction for a slice, the transactions service shall keep the transaction whose status is `open` and complete the request.
Relied on by: product#r160
