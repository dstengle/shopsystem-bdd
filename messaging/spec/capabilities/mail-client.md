---
id: capability/missingmass.io/shopsystem/messaging/mail-client
kind: capability
title: Mail client
narrator: the person
group: service
module: conversations
specifies: service conversations
language: codified-2
retired: [g1, r1]
unbuilt: [r6, r7, r8, r9]
---

# Mail client

## Purpose
The person holds conversations with an agent in a text interface shaped like a mail client: starting it lists the conversations kept by subject, a conversation started there with a subject is kept and shown, a message written in it is shown with the agent's answer in the same conversation, and a conversation opened there is shown whole so the person carries it on.

## Behaviour
### [g2] A conversation started in the mail client is kept and returned
- [r2] When the person starts a conversation in a mail client with a subject, the mail client service shall keep the conversation and return the conversation.

### [g3] A conversation started in the mail client without a subject is refused
- [r3] If the person starts a conversation in a mail client without a subject, then the mail client service shall refuse the request and name the subject.

### [g4] A message written in the mail client is kept in the conversation it shows with the answer that follows it
- [r4] While a mail client shows a conversation, when the person writes a message in the mail client, the mail client service shall keep the message in the conversation, return an answer that follows the message and keep the answer.

### [g5] A conversation opened in the mail client is returned whole
- [r5] When the person opens a conversation in a mail client, the mail client service shall return the subject of the conversation and every message in the conversation.

### [g6] Starting the mail client returns the subject, the last message and the status of every conversation
- [r6] When the person starts a mail client, the mail client service shall return the subject of every conversation, the last message of every conversation and the status of every conversation.

### [g7] An answer that lands in a conversation the mail client does not show is kept there and marks the conversation unread
- [r7] While a mail client shows a conversation, when an agent answers a message in another conversation, the mail client service shall keep an answer that follows the message in the conversation and set the status of the conversation to `unread`.

### [g8] An answer that lands in the conversation the mail client shows is kept and returned
- [r8] While a mail client shows a conversation, when an agent answers a message in the conversation, the mail client service shall keep an answer that follows the message in the conversation and return the answer.

### [g9] Opening an unread conversation in the mail client marks it read
- [r9] While a conversation is `unread`, when the person opens the conversation in a mail client, the mail client service shall set the status of the conversation to `read`.

