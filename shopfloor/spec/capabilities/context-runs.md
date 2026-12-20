---
id: capability/missingmass.io/shopsystem/shopsystem-bdd/context-runs
kind: capability
title: Context runs
narrator: the context service
group: service
module: specification
specifies: service language
language: codified-2
retired: [g4, r4, g11, r11, g22, r22, g24, r24, g15, r15, g40, r40, g2, r2, g46, r46, g16, r16]
---

# Context runs

## Purpose
The run of a bounded context for each transaction it receives, a graph the graph runner runs: the transaction accepted, its design kept as a design-decision, the items that serve it shaped, batch runs until every such item is delivered, and the transaction delivered with the requirement ids and the version that hold its use case (decision 0219).

## Behaviour
### [r1] A transaction a context runs is accepted
When the context service runs a transaction, the context service shall answer the transaction with the status `accepted`.
graph: context.run

### [r3] A transaction whose answer is refused ends its run, named
If the transactions service refuses the request to answer a transaction, then the context service shall refuse the request to run the transaction and name the transaction.
graph: context.run

### [r5] A transaction whose design fails ends its run, named
If the designers service fails the request to design a transaction, then the context service shall refuse the request to run the transaction and name the transaction.
graph: context.run

### [r6] A transaction whose items are shaped has a batch opened
When the shapers service completes the request to shape a transaction, the context service shall open a batch.
graph: context.run

### [r7] A transaction whose shaping fails ends its run, named
If the shapers service fails the request to shape a transaction, then the context service shall refuse the request to run the transaction and name the transaction.
graph: context.run

### [r8] A batch a context run opens is run
When the batches service completes the request to open a batch, the context service shall run the batch.
graph: context.run

### [r9] A batch refused its opening ends the run of the transaction, named
While a transaction is `accepted`, if the batches service refuses the request to open a batch, then the context service shall refuse the request to run the transaction and name the transaction.
graph: context.run

### [r10] A batch run done while an item that serves the transaction is not delivered has another batch opened
While a transaction is `accepted` and an item whose status is not `delivered` serves the transaction, when the batches service completes the request to run a batch, the context service shall open a batch.
graph: context.run

### [r12] A batch run refused ends the run of the transaction, naming the batch
While a transaction is `accepted`, if the batches service refuses the request to run a batch, then the context service shall refuse the request to run the transaction and name the batch.
graph: context.run

### [r13] A transaction delivered ends its run
When the transactions service completes the request to deliver a transaction, the context service shall complete the request to run the transaction.
graph: context.run

### [r14] A transaction whose delivery is refused ends its run, named
If the transactions service refuses the request to deliver a transaction, then the context service shall refuse the request to run the transaction and name the transaction.
graph: context.run

### [r17] A transaction whose upstream use cases cannot be found ends its run, named
If the context service fails the request to find the upstream use cases of a transaction, then the context service shall refuse the request to run the transaction and name the transaction.
graph: context.run

### [r18] A transaction that needs no upstream transaction has the items that serve it shaped from its design-decision
While a transaction needs no transaction, when the context service completes the request to find the upstream use cases of the transaction, the context service shall shape the transaction with the design-decision of the transaction.
graph: context.run

### [r19] A transaction that needs upstream transactions has every one of them opened, one to each upstream context
While a transaction needs at least one transaction, when the context service completes the request to find the upstream use cases of the transaction, the context service shall open every transaction that the transaction needs.
graph: context.run

### [r20] An upstream transaction opened has its state read
While a transaction needs a transaction, when the transactions service completes the request to open the transaction, the context service shall read the state of the transaction.
graph: context.run

### [r21] An open upstream transaction has its state read again
While a transaction needs a transaction and the transaction is `open`, when the transactions service completes the request to read the state of the transaction, the context service shall read the state of the transaction.
graph: context.run

### [r23] A countered upstream transaction has the transaction that needs it designed again
While a transaction needs a transaction and the transaction is `countered`, when the transactions service completes the request to read the state of the transaction, the context service shall design every transaction that needs the transaction.
graph: context.run

### [r28] A batch run done once every item that serves a transaction needing no upstream transaction is delivered delivers the transaction with its resolution
While a transaction is `accepted` and the status of every item that serves the transaction is `delivered` and the transaction needs no transaction, when the batches service completes the request to run a batch, the context service shall deliver the transaction with a resolution.
graph: context.run

### [r29] A batch run done once every item that serves a transaction needing upstream transactions is delivered has the state of each of them read
While a transaction is `accepted` and the status of every item that serves the transaction is `delivered` and the transaction needs at least one transaction whose status is not `delivered`, when the batches service completes the request to run a batch, the context service shall read the state of every transaction that the transaction needs.
graph: context.run

### [r30] An accepted upstream transaction of a transaction whose items are built has its state read again
While a transaction needs a transaction and the transaction is `accepted` and the transaction has a test double, when the transactions service completes the request to read the state of the transaction, the context service shall read the state of the transaction.
graph: context.run

### [r31] A transaction whose items are built is integrated once every upstream transaction it needs is delivered
While a transaction needs no transaction whose status is not `delivered` and the transaction needs a transaction and the transaction has a test double, when the transactions service completes the request to read the state of the transaction, the context service shall integrate every transaction that needs the transaction.
graph: context.run

### [r32] An integrated transaction is delivered with its resolution
When the context service completes the request to integrate a transaction, the context service shall deliver the transaction with a resolution.
graph: context.run

### [r33] An upstream transaction accepted or delivered before its port is stubbed has its port stubbed by a test double
While a transaction needs a transaction and the status of the transaction is not `open` and the status of the transaction is not `countered` and the transaction has no test double, when the transactions service completes the request to read the state of the transaction, the context service shall stub the upstream port of the transaction.
graph: context.run

### [r34] A transaction whose every upstream port is stubbed has the items that serve it shaped from its design-decision
While a transaction needs no transaction that has no test double and the transaction needs a transaction, when the context service completes the request to stub the upstream port of the transaction, the context service shall shape every transaction that needs the transaction with the design-decision of the transaction.
graph: context.run

### [r35] A batch run done once every item and every upstream transaction of a transaction is delivered has the transaction integrated
While a transaction is `accepted` and the status of every item that serves the transaction is `delivered` and the transaction needs at least one transaction and the transaction needs no transaction whose status is not `delivered`, when the batches service completes the request to run a batch, the context service shall integrate the transaction.
graph: context.run

### [r36] A transaction whose integration fails naming an item has a defect reported in the item
If the context service refuses the request to integrate a transaction with an item, then the context service shall report a defect in the item.
graph: context.run

### [r37] A delivered item with a defect reported by its integration is remedied by a new item that serves the same transaction
When the measurement service completes the request to report a defect in an item, the context service shall remedy the item.
graph: context.run

### [r38] An item remedied has a batch opened
When the shapers service completes the request to remedy an item, the context service shall open a batch.
graph: context.run

### [r39] An item whose remedy fails ends the run of the transaction it serves, naming the item
If the shapers service fails the request to remedy an item that serves a transaction, then the context service shall refuse the request to run the transaction and name the item.
graph: context.run

### [r41] A transaction received while its context run is running is not run twice, named
While a context run that holds a transaction is `running`, if the mailbox watcher receives the transaction, then the context service shall refuse the request and name the transaction.

### [r42] A transaction the mailbox watcher receives with no mode is run delegated
When the mailbox watcher receives a transaction without a mode, the context service shall set the mode of the transaction to `delegated`, run the transaction and complete the request.

### [r43] A transaction the mailbox watcher receives involved is run involved
When the mailbox watcher receives a transaction with the mode `involved`, the context service shall set the mode of the transaction to `involved`, run the transaction and complete the request.

### [r44] A context run changed to involved has its transaction involved
When the person changes the mode of a transaction with the mode `involved`, the context service shall set the mode of the transaction to `involved` and complete the request.

### [r45] A context run changed to delegated has its transaction delegated
When the person changes the mode of a transaction with the mode `delegated`, the context service shall set the mode of the transaction to `delegated` and complete the request.

### [r47] An accepted transaction, involved or delegated, has its technical design made and kept as a design-decision
While a transaction is `accepted`, when the transactions service completes the request to answer the transaction, the context service shall design the transaction.
graph: context.run

### [r48] A designed transaction has its design-decision shown to the person without waiting
When the designers service completes the request to design a transaction and returns a design-decision, the context service shall tell the person about the transaction.
graph: context.run

### [r49] A design-decision that names an external dependency its bounded context does not hold is put to the person, in a delegated run too
If the designers service completes the request to design a transaction and returns a design-decision that names an external dependency that the bounded context of the transaction does not hold, then the context service shall ask the person about the transaction.
graph: context.run

### [r50] A transaction whose design the person answered has its upstream use cases found from their design-decision
When the questions service completes the request to ask the person about a transaction and returns a design-decision, the context service shall find the upstream use cases of the transaction with the design-decision.
graph: context.run

### [r51] A transaction whose design-decision the person was told of has the use cases it needs of its upstream contexts found from it
When the questions service completes the request to tell the person about a transaction, the context service shall find the upstream use cases of the transaction with the design-decision of the transaction.
graph: context.run
