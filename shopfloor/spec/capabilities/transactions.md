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
unbuilt: [r9]
---

# Transactions

## Purpose
The transactions one shop asks of another through a driven port: a transaction opened for a slice with the use case name it asks and the bounded context that holds the use case, and its state read, whichever adapter keeps it; the first adapter keeps each transaction as messaging keeps a thread, in messaging's file mailbox, so that no shop reads another's files.

## Behaviour
### [g2] The state of a transaction is read through the port alone
- [r2] When the product service reads the state of a transaction, the transactions service shall return the transaction.
Relied on by: product#r126, product#r127, product#r128

### [g3] An open transaction answered with an acceptance is accepted
- [r3] While a transaction is `open`, when the context service answers the transaction with the status `accepted`, the transactions service shall set the status of the transaction to `accepted` and complete the request.
Relied on by: context-runs#r1

### [g4] An open transaction answered with a counter is countered and keeps its reason
- [r4] While a transaction is `open`, when the context service answers the transaction with a reason and the status `countered`, the transactions service shall set the status of the transaction to `countered`, keep the reason of the transaction and complete the request.
Relied on by: context-runs#r1

### [g5] A counter without a reason is refused, naming the reason
- [r5] If the context service answers a transaction with the status `countered` and without a reason, then the transactions service shall refuse the request and name the reason.
Relied on by: context-runs#r1

### [g6] A transaction answered once is not answered again
- [r6] While the status of a transaction is not `open`, if the context service answers the transaction, then the transactions service shall refuse the request and name the transaction and the status of the transaction.
Relied on by: context-runs#r1

### [g7] An accepted transaction delivered is delivered and keeps its resolution
- [r7] While a transaction is `accepted`, when the context service delivers the transaction with a resolution, the transactions service shall set the status of the transaction to `delivered`, keep the resolution of the transaction and complete the request.
Relied on by: context-runs#r28, context-runs#r32

### [g8] A transaction not accepted is not delivered
- [r8] While the status of a transaction is not `accepted`, if the context service delivers the transaction, then the transactions service shall refuse the request and name the transaction and the status of the transaction.
Relied on by: context-runs#r28, context-runs#r32

### [g9] A transaction opened for a slice is kept open
- [r9] When the product service opens a transaction for a slice, the transactions service shall keep the transaction whose status is `open` and complete the request.
Relied on by: product#r160

