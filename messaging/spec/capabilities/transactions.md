---
id: capability/missingmass.io/shopsystem/messaging/transactions
kind: capability
title: Transactions
narrator: the person
group: service
module: conversations
specifies: service transactions
language: codified-2
retired: []
unbuilt: []
---

# Transactions

## Purpose
Work passes between contexts as a transaction of typed messages on the backbone conversations are kept on: a context opens a transaction with the work it serves and a recipient, once for a key however often the open is retried, the recipient accepts, counters or delivers it and the asker withdraws it, each step a typed message kept in the transaction's conversation, cancelling the work withdraws every transaction that serves it, and the person views a transaction as a conversation like any other.

## Behaviour
### [g1] A transaction opened for a work is kept in the recipient's mailbox with its opening message and is open
- [r1] When a context opens a transaction for a work with a recipient, the transactions service shall keep a transaction in the mailbox of the recipient, keep a transaction message in the transaction, set the type of the transaction message to `opening`, set the state of the transaction to `open` and return the transaction that serves the work.

### [g2] A transaction opened with a key holds the key
- [r2] When a context opens a transaction for a work with a recipient and a key, the transactions service shall keep a transaction in the mailbox of the recipient, set the state of the transaction to `open` and return the transaction that has the key.

### [g3] An open retried with the key of a transaction returns that transaction and opens no other
- [r3] While a transaction has a key, if a context opens a transaction for a work with a recipient and the key, then the transactions service shall return the transaction and keep no transaction.

### [g4] An open with no recipient is refused
- [r4] If a context opens a transaction for a work without a recipient, then the transactions service shall refuse the request and name the recipient.

### [g5] The recipient accepting an open transaction keeps an acceptance and makes it accepted
- [r5] While a transaction is `open`, when the recipient of the transaction accepts the transaction, the transactions service shall keep a transaction message in the transaction, set the type of the transaction message to `acceptance` and set the state of the transaction to `accepted`.

### [g6] Accepting a countered transaction keeps an acceptance and makes it accepted
- [r6] While a transaction is `countered`, when a context accepts the transaction, the transactions service shall keep a transaction message in the transaction, set the type of the transaction message to `acceptance` and set the state of the transaction to `accepted`.

### [g7] The recipient countering an open transaction keeps a counter-offer and makes it countered
- [r7] While a transaction is `open`, when the recipient of the transaction counters the transaction with a message, the transactions service shall keep a transaction message in the transaction, set the type of the transaction message to `counter-offer` and set the state of the transaction to `countered`.

### [g8] The recipient delivering an accepted transaction keeps a delivery and makes it delivered
- [r8] While a transaction is `accepted`, when the recipient of the transaction delivers the transaction with a message, the transactions service shall keep a transaction message in the transaction, set the type of the transaction message to `delivery` and set the state of the transaction to `delivered`.

### [g9] Delivering a transaction that is not accepted is refused
- [r9] While a transaction is not `accepted`, if a context delivers the transaction, then the transactions service shall refuse the request and name the transaction.

### [g10] Withdrawing a transaction not delivered keeps a withdrawal and makes it withdrawn
- [r10] While a transaction is not `delivered`, when a context withdraws the transaction, the transactions service shall keep a transaction message in the transaction, set the type of the transaction message to `withdrawal` and set the state of the transaction to `withdrawn`.

### [g11] Cancelling a work withdraws every transaction that serves it and is not delivered
- [r11] While a transaction that serves a work is not `delivered`, when a context cancels the work, the transactions service shall set the state of the transaction to `withdrawn`.

### [g12] Listing the transactions of a work returns each with its state
- [r12] When a context lists the transactions of a work, the transactions service shall return every transaction that serves the work and the state of every transaction that serves the work.

### [g13] A transaction opened in the mail client is shown as a conversation with its state
- [r13] When the person opens the conversation of a transaction in a mail client, the mail client service shall return every transaction message in the transaction and the state of the transaction.

### [g14] Accepting a transaction that is neither open nor countered is refused
- [r14] While a transaction is not `open` and the transaction is not `countered`, if a context accepts the transaction, then the transactions service shall refuse the request and name the transaction.

### [g15] Countering a transaction that is not open is refused
- [r15] While a transaction is not `open`, if a context counters the transaction with a message, then the transactions service shall refuse the request and name the transaction.

