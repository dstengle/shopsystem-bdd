---
id: module/missingmass.io/shopsystem/shopsystem-bdd/transactions
kind: port
imports: [specification, tracking, execution, upgrades]
---

# Transactions

## Purpose

The transactions one shop asks of another through a driven port: a transaction opened for a slice with the use case name it asks and the bounded context that holds the use case, and its state read, whichever adapter keeps it; the first adapter keeps each transaction as messaging keeps a thread, in messaging's file mailbox, so that no shop reads another's files.

```model
service transactions
  operation open(transaction, asker, slice, use case name, bounded context)  outcomes: done → the transaction
  operation read state(transaction)  outcomes: returned → the transaction
  operation answer(transaction, status: accepted | countered, reason)  outcomes: done → the transaction | refused: transaction not open, no reason
  operation deliver(transaction, resolution)  outcomes: done → the transaction | refused: transaction not accepted

object transaction
  attributes: status: open | accepted | countered | delivered | withdrawn; asker (text)
  lifecycle status: open → accepted; open → countered; open → withdrawn; accepted → delivered; accepted → withdrawn
  relations: for → slice (one); has → use case name (one); has → bounded context (one); has → resolution (one, optional)
  relations: has → reason (one, optional)
  relations: needs → transaction (many)
  relations: has → design-decision (one, optional)
  relations: has → test double (one, optional)
  attributes: mode: involved | delegated

object test double

service questions
  operation ask about slice(slice)  outcomes: done → the design-decision
  operation ask about transaction(transaction)  outcomes: done → the design-decision
  operation tell about transaction(transaction)  outcomes: done
```
