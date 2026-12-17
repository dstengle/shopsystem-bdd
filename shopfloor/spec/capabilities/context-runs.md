---
id: capability/missingmass.io/shopsystem/shopsystem-bdd/context-runs
kind: capability
title: Context runs
narrator: the context service
group: service
module: specification
specifies: service language
language: codified-2
retired: []
unbuilt: [r1, r2, r3, r4, r5, r6, r7, r8, r9, r10, r11, r12, r13, r14, r15]
---

# Context runs

## Purpose
The run of a bounded context for each transaction it receives, a graph the graph runner runs: the transaction accepted, its design kept as a design-decision, the items that serve it shaped, batch runs until every such item is delivered, and the transaction delivered with the requirement ids and the version that hold its use case (decision 0219).

## Behaviour
### [g1] A transaction a context runs is accepted
graph: context.run
- [r1] When the context service runs a transaction, the context service shall answer the transaction with the status `accepted`.

### [g2] An accepted transaction has its design kept as a design-decision
graph: context.run
- [r2] While a transaction is `accepted`, when the transactions service completes the request to answer the transaction, the context service shall design the transaction.

### [g3] A transaction whose answer is refused ends its run, named
graph: context.run
- [r3] If the transactions service refuses the request to answer a transaction, then the context service shall refuse the request to run the transaction and name the transaction.

### [g4] A designed transaction has the items that serve it shaped from its design-decision
graph: context.run
- [r4] When the designers service completes the request to design a transaction and returns a design-decision, the context service shall shape the transaction with the design-decision.

### [g5] A transaction whose design fails ends its run, named
graph: context.run
- [r5] If the designers service fails the request to design a transaction, then the context service shall refuse the request to run the transaction and name the transaction.

### [g6] A transaction whose items are shaped has a batch opened
graph: context.run
- [r6] When the shapers service completes the request to shape a transaction, the context service shall open a batch.

### [g7] A transaction whose shaping fails ends its run, named
graph: context.run
- [r7] If the shapers service fails the request to shape a transaction, then the context service shall refuse the request to run the transaction and name the transaction.

### [g8] A batch a context run opens is run
graph: context.run
- [r8] When the batches service completes the request to open a batch, the context service shall run the batch.

### [g9] A batch refused its opening ends the run of the transaction, named
graph: context.run
- [r9] While a transaction is `accepted`, if the batches service refuses the request to open a batch, then the context service shall refuse the request to run the transaction and name the transaction.

### [g10] A batch run done while an item that serves the transaction is not delivered has another batch opened
graph: context.run
- [r10] While a transaction is `accepted` and an item whose status is not `delivered` serves the transaction, when the batches service completes the request to run a batch, the context service shall open a batch.

### [g11] A batch run done once every item that serves the transaction is delivered delivers the transaction with its resolution
graph: context.run
- [r11] While a transaction is `accepted` and the status of every item that serves the transaction is `delivered`, when the batches service completes the request to run a batch, the context service shall deliver the transaction with a resolution.

### [g12] A batch run refused ends the run of the transaction, naming the batch
graph: context.run
- [r12] While a transaction is `accepted`, if the batches service refuses the request to run a batch, then the context service shall refuse the request to run the transaction and name the batch.

### [g13] A transaction delivered ends its run
graph: context.run
- [r13] When the transactions service completes the request to deliver a transaction, the context service shall complete the request to run the transaction.

### [g14] A transaction whose delivery is refused ends its run, named
graph: context.run
- [r14] If the transactions service refuses the request to deliver a transaction, then the context service shall refuse the request to run the transaction and name the transaction.

### [g15] A transaction a bounded context receives is run
- [r15] When the person receives a transaction, the context service shall run the transaction and complete the request.

