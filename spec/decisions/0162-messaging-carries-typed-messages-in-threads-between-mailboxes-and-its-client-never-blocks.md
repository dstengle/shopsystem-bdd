---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/messaging-carries-typed-messages-in-threads-between-mailboxes-and-its-client-never-blocks
kind: design-decision
summary: "Messaging starts with mailboxes only: a typed message (request/response, question/answer, dispatch/result, notice) in a thread ordered by its replies, a client that never blocks the sender, the port list, search, read, send, reply and a notice of arrival; telemetry goes as notices to observation's mailbox; waiting is the graph's."
date: 2026-12-02
status: accepted
tier: judgement
source: [quote-144, quote-145, quote-146, quote-147, quote-148, quote-150]
---

# 0162. Messaging carries typed messages in threads between mailboxes, and its client never blocks

## Context

The person (quote-144, quote-145, quote-146, quote-147, quote-148, quote-150): messaging is designed in tandem with graph execution, the focus on the port contracts between the two, starting with the simplest adapter that validates the requirements; messages are durable; whether a sender waits is the sender's and so the graph system's, which may keep its context or not; the messaging client never blocks the sender; a conversation is kept as a thread, the main place of ordering, like an email chain; messages are typed so their purpose and next step need no working out; mailboxes only to start, telemetry to observation's mailbox; the port has list and search, filter and sort later. Messaging carries what is in motion, not the state of the whole system.

## Decision

A participant (the person, an activity of a running graph, a session, another context) has a mailbox. A message is durable and immutable once sent, belongs to one thread (the first message opens it, each other names the message it replies to) and is of one type, which fixes its purpose and the reply it expects: a request expects a response, a question an answer, a dispatch a result, and a notice none. Order is kept within a thread. The messaging port: send (returns a receipt of the message and its thread at once, never blocking), reply, list (a mailbox's threads), search, read (a thread in order), and a notice of arrival a watcher is given. Filter and sort, queues and topics come later. Telemetry is sent as notices to observation's mailbox. Waiting for a reply is the execution engine's: a node awaiting a reply is kept warm or saves a continuation it is resumed from. The first adapter keeps a thread as a folder and a message as a file in the repository; GitHub issues become a second adapter carrying requests between contexts.

## Alternatives

Channels, topics and queues from the start: ordering and delivery rules nothing needs yet. A sender that waits on its reply inside the client: the graph cannot choose to keep or save its context. Untyped messages: every recipient must work out what a message wants.
