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
unbuilt: [r47, r48, r51]
---

# Context runs

## Purpose
The run of a bounded context for each transaction it receives, a graph the graph runner runs: the transaction accepted, its design kept as a design-decision, the items that serve it shaped, batch runs until every such item is delivered, and the transaction delivered with the requirement ids and the version that hold its use case (decision 0219).

## Behaviour
### [g1] A transaction a context runs is accepted
graph: context.run
- [r1] When the context service runs a transaction, the context service shall answer the transaction with the status `accepted`.

### [g3] A transaction whose answer is refused ends its run, named
graph: context.run
- [r3] If the transactions service refuses the request to answer a transaction, then the context service shall refuse the request to run the transaction and name the transaction.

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

### [g12] A batch run refused ends the run of the transaction, naming the batch
graph: context.run
- [r12] While a transaction is `accepted`, if the batches service refuses the request to run a batch, then the context service shall refuse the request to run the transaction and name the batch.

### [g13] A transaction delivered ends its run
graph: context.run
- [r13] When the transactions service completes the request to deliver a transaction, the context service shall complete the request to run the transaction.

### [g14] A transaction whose delivery is refused ends its run, named
graph: context.run
- [r14] If the transactions service refuses the request to deliver a transaction, then the context service shall refuse the request to run the transaction and name the transaction.

### [g17] A transaction whose upstream use cases cannot be found ends its run, named
graph: context.run
- [r17] If the context service fails the request to find the upstream use cases of a transaction, then the context service shall refuse the request to run the transaction and name the transaction.

### [g18] A transaction that needs no upstream transaction has the items that serve it shaped from its design-decision
graph: context.run
- [r18] While a transaction needs no transaction, when the context service completes the request to find the upstream use cases of the transaction, the context service shall shape the transaction with the design-decision of the transaction.

### [g19] A transaction that needs upstream transactions has every one of them opened, one to each upstream context
graph: context.run
- [r19] While a transaction needs at least one transaction, when the context service completes the request to find the upstream use cases of the transaction, the context service shall open every transaction that the transaction needs.

### [g20] An upstream transaction opened has its state read
graph: context.run
- [r20] While a transaction needs a transaction, when the transactions service completes the request to open the transaction, the context service shall read the state of the transaction.

### [g21] An open upstream transaction has its state read again
graph: context.run
- [r21] While a transaction needs a transaction and the transaction is `open`, when the transactions service completes the request to read the state of the transaction, the context service shall read the state of the transaction.

### [g23] A countered upstream transaction has the transaction that needs it designed again
graph: context.run
- [r23] While a transaction needs a transaction and the transaction is `countered`, when the transactions service completes the request to read the state of the transaction, the context service shall design every transaction that needs the transaction.

### [g28] A batch run done once every item that serves a transaction needing no upstream transaction is delivered delivers the transaction with its resolution
graph: context.run
- [r28] While a transaction is `accepted` and the status of every item that serves the transaction is `delivered` and the transaction needs no transaction, when the batches service completes the request to run a batch, the context service shall deliver the transaction with a resolution.

### [g29] A batch run done once every item that serves a transaction needing upstream transactions is delivered has the state of each of them read
graph: context.run
- [r29] While a transaction is `accepted` and the status of every item that serves the transaction is `delivered` and the transaction needs at least one transaction whose status is not `delivered`, when the batches service completes the request to run a batch, the context service shall read the state of every transaction that the transaction needs.

### [g30] An accepted upstream transaction of a transaction whose items are built has its state read again
graph: context.run
- [r30] While a transaction needs a transaction and the transaction is `accepted` and the transaction has a test double, when the transactions service completes the request to read the state of the transaction, the context service shall read the state of the transaction.

### [g31] A transaction whose items are built is integrated once every upstream transaction it needs is delivered
graph: context.run
- [r31] While a transaction needs no transaction whose status is not `delivered` and the transaction needs a transaction and the transaction has a test double, when the transactions service completes the request to read the state of the transaction, the context service shall integrate every transaction that needs the transaction.

### [g32] An integrated transaction is delivered with its resolution
graph: context.run
- [r32] When the context service completes the request to integrate a transaction, the context service shall deliver the transaction with a resolution.

### [g33] An upstream transaction accepted or delivered before its port is stubbed has its port stubbed by a test double
graph: context.run
- [r33] While a transaction needs a transaction and the status of the transaction is not `open` and the status of the transaction is not `countered` and the transaction has no test double, when the transactions service completes the request to read the state of the transaction, the context service shall stub the upstream port of the transaction.

### [g34] A transaction whose every upstream port is stubbed has the items that serve it shaped from its design-decision
graph: context.run
- [r34] While a transaction needs no transaction that has no test double and the transaction needs a transaction, when the context service completes the request to stub the upstream port of the transaction, the context service shall shape every transaction that needs the transaction with the design-decision of the transaction.

### [g35] A batch run done once every item and every upstream transaction of a transaction is delivered has the transaction integrated
graph: context.run
- [r35] While a transaction is `accepted` and the status of every item that serves the transaction is `delivered` and the transaction needs at least one transaction and the transaction needs no transaction whose status is not `delivered`, when the batches service completes the request to run a batch, the context service shall integrate the transaction.

### [g36] A transaction whose integration fails naming an item has a defect reported in the item
graph: context.run
- [r36] If the context service refuses the request to integrate a transaction with an item, then the context service shall report a defect in the item.

### [g37] A delivered item with a defect reported by its integration is remedied by a new item that serves the same transaction
graph: context.run
- [r37] When the measurement service completes the request to report a defect in an item, the context service shall remedy the item.

### [g38] An item remedied has a batch opened
graph: context.run
- [r38] When the shapers service completes the request to remedy an item, the context service shall open a batch.

### [g39] An item whose remedy fails ends the run of the transaction it serves, naming the item
graph: context.run
- [r39] If the shapers service fails the request to remedy an item that serves a transaction, then the context service shall refuse the request to run the transaction and name the item.

### [g41] A transaction received while its context run is running is not run twice, named
- [r41] While a context run that holds a transaction is `running`, if the mailbox watcher receives the transaction, then the context service shall refuse the request and name the transaction.

### [g42] A transaction the mailbox watcher receives with no mode is run delegated
- [r42] When the mailbox watcher receives a transaction without a mode, the context service shall set the mode of the transaction to `delegated`, run the transaction and complete the request.

### [g43] A transaction the mailbox watcher receives involved is run involved
- [r43] When the mailbox watcher receives a transaction with the mode `involved`, the context service shall set the mode of the transaction to `involved`, run the transaction and complete the request.

### [g44] A context run changed to involved has its transaction involved
- [r44] When the person changes the mode of a transaction with the mode `involved`, the context service shall set the mode of the transaction to `involved` and complete the request.

### [g45] A context run changed to delegated has its transaction delegated
- [r45] When the person changes the mode of a transaction with the mode `delegated`, the context service shall set the mode of the transaction to `delegated` and complete the request.

### [g47] An accepted transaction, involved or delegated, has its technical design made and kept as a design-decision
graph: context.run
- [r47] While a transaction is `accepted`, when the transactions service completes the request to answer the transaction, the context service shall design the transaction.

### [g48] A designed transaction has its design-decision shown to the person without waiting
graph: context.run
- [r48] When the designers service completes the request to design a transaction and returns a design-decision, the context service shall tell the person about the transaction.

### [g49] A design-decision that names an external dependency its bounded context does not hold is put to the person, in a delegated run too
graph: context.run
- [r49] If the designers service completes the request to design a transaction and returns a design-decision that names an external dependency that the bounded context of the transaction does not hold, then the context service shall ask the person about the transaction.

### [g50] A transaction whose design the person answered has its upstream use cases found from their design-decision
graph: context.run
- [r50] When the questions service completes the request to ask the person about a transaction and returns a design-decision, the context service shall find the upstream use cases of the transaction with the design-decision.

### [g51] A transaction whose design-decision the person was told of has the use cases it needs of its upstream contexts found from it
graph: context.run
- [r51] When the questions service completes the request to tell the person about a transaction, the context service shall find the upstream use cases of the transaction with the design-decision of the transaction.

