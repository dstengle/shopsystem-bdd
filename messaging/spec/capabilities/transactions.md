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
### [r1] A transaction opened for a work is kept in the recipient's mailbox with its opening message and is open
When a context opens a transaction for a work with a recipient, the transactions service shall keep a transaction in the mailbox of the recipient, keep a transaction message in the transaction, set the type of the transaction message to `opening`, set the state of the transaction to `open` and return the transaction that serves the work.

### [r2] A transaction opened with a key holds the key
When a context opens a transaction for a work with a recipient and a key, the transactions service shall keep a transaction in the mailbox of the recipient, set the state of the transaction to `open` and return the transaction that has the key.

### [r3] An open retried with the key of a transaction returns that transaction and opens no other
While a transaction has a key, if a context opens a transaction for a work with a recipient and the key, then the transactions service shall return the transaction and keep no transaction.

### [r4] An open with no recipient is refused
If a context opens a transaction for a work without a recipient, then the transactions service shall refuse the request and name the recipient.

### [r5] The recipient accepting an open transaction keeps an acceptance and makes it accepted
While a transaction is `open`, when the recipient of the transaction accepts the transaction, the transactions service shall keep a transaction message in the transaction, set the type of the transaction message to `acceptance` and set the state of the transaction to `accepted`.

### [r6] Accepting a countered transaction keeps an acceptance and makes it accepted
While a transaction is `countered`, when a context accepts the transaction, the transactions service shall keep a transaction message in the transaction, set the type of the transaction message to `acceptance` and set the state of the transaction to `accepted`.

### [r7] The recipient countering an open transaction keeps a counter-offer and makes it countered
While a transaction is `open`, when the recipient of the transaction counters the transaction with a message, the transactions service shall keep a transaction message in the transaction, set the type of the transaction message to `counter-offer` and set the state of the transaction to `countered`.

### [r8] The recipient delivering an accepted transaction keeps a delivery and makes it delivered
While a transaction is `accepted`, when the recipient of the transaction delivers the transaction with a message, the transactions service shall keep a transaction message in the transaction, set the type of the transaction message to `delivery` and set the state of the transaction to `delivered`.

### [r9] Delivering a transaction that is not accepted is refused
While a transaction is not `accepted`, if a context delivers the transaction, then the transactions service shall refuse the request and name the transaction.

### [r10] Withdrawing a transaction not delivered keeps a withdrawal and makes it withdrawn
While a transaction is not `delivered`, when a context withdraws the transaction, the transactions service shall keep a transaction message in the transaction, set the type of the transaction message to `withdrawal` and set the state of the transaction to `withdrawn`.

### [r11] Cancelling a work withdraws every transaction that serves it and is not delivered
While a transaction that serves a work is not `delivered`, when a context cancels the work, the transactions service shall set the state of the transaction to `withdrawn`.

### [r12] Listing the transactions of a work returns each with its state
When a context lists the transactions of a work, the transactions service shall return every transaction that serves the work and the state of every transaction that serves the work.

### [r13] A transaction opened in the mail client is shown as a conversation with its state
When the person opens the conversation of a transaction in a mail client, the mail client service shall return every transaction message in the transaction and the state of the transaction.

### [r14] Accepting a transaction that is neither open nor countered is refused
While a transaction is not `open` and the transaction is not `countered`, if a context accepts the transaction, then the transactions service shall refuse the request and name the transaction.

### [r15] Countering a transaction that is not open is refused
While a transaction is not `open`, if a context counters the transaction with a message, then the transactions service shall refuse the request and name the transaction.
