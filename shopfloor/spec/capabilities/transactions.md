---
id: capability/missingmass.io/shopsystem/shopsystem-bdd/transactions
kind: capability
title: Transactions
narrator: the product service
group: service
module: transactions
specifies: service transactions
language: codified-2
retired: []
unbuilt: [r1, r2]
---

# Transactions

## Purpose
The transactions one shop asks of another through a driven port: a transaction opened for a slice with the use case name it asks and the bounded context that holds the use case, and its state read, whichever adapter keeps it; the first adapter keeps each transaction as messaging keeps a thread, in messaging's file mailbox, so that no shop reads another's files.

## Behaviour
### [g1] A transaction opened for a slice is kept open
- [r1] When the product service opens a transaction for a slice, the transactions service shall keep the transaction whose status is `open` and complete the request.
Relied on by: product#r125

### [g2] The state of a transaction is read through the port alone
- [r2] When the product service reads the state of a transaction, the transactions service shall return the transaction.
Relied on by: product#r126, product#r127, product#r128

