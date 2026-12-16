---
id: capability/missingmass.io/shopsystem/messaging/mail-client
kind: capability
title: Mail client
narrator: the person
group: service
module: conversations
specifies: service conversations
language: codified-2
retired: []
unbuilt: [r1, r2, r3, r4, r5]
---

# Mail client

## Purpose
The person holds conversations with an agent in a text interface shaped like a mail client: starting it lists the conversations kept by subject, a conversation started there with a subject is kept and shown, a message written in it is shown with the agent's answer in the same conversation, and a conversation opened there is shown whole so the person carries it on.

## Behaviour
### [g1] Starting the mail client returns the subject of every conversation kept
- [r1] When the person starts a mail client, the mail client service shall return the subject of every conversation.

### [g2] A conversation started in the mail client is kept and returned
- [r2] When the person starts a conversation in a mail client with a subject, the mail client service shall keep the conversation and return the conversation.

### [g3] A conversation started in the mail client without a subject is refused
- [r3] If the person starts a conversation in a mail client without a subject, then the mail client service shall refuse the request and name the subject.

### [g4] A message written in the mail client is kept in the conversation it shows with the answer that follows it
- [r4] While a mail client shows a conversation, when the person writes a message in the mail client, the mail client service shall keep the message in the conversation, return an answer that follows the message and keep the answer.

### [g5] A conversation opened in the mail client is returned whole
- [r5] When the person opens a conversation in a mail client, the mail client service shall return the subject of the conversation and every message in the conversation.

