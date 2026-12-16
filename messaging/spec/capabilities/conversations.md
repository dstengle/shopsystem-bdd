---
id: capability/missingmass.io/shopsystem/messaging/conversations
kind: capability
title: Conversations
narrator: the person
group: service
module: conversations
specifies: service conversations
language: codified-2
retired: []
unbuilt: [r1, r2, r3, r4, r5]
---

# Conversations

## Purpose
The person holds a conversation on one topic with an agent: starts it with a subject, writes in it and has the agent's answer kept in it, and lists and opens the conversations kept to carry one on where it stopped.

## Behaviour
### [g1] Starting a conversation with a subject keeps it
- [r1] When the person starts a conversation with a subject, the conversations service shall keep the conversation and return the conversation.

### [g2] A conversation started without a subject is refused
- [r2] If the person starts a conversation without a subject, then the conversations service shall refuse the request and name the subject.

### [g3] Writing a message keeps it and the answer that follows it in the conversation
- [r3] When the person writes a message in a conversation, the conversations service shall keep the message in the conversation, return an answer that follows the message and keep the answer.

### [g4] Listing the conversations returns the subject of each
- [r4] When the person lists the conversations, the conversations service shall return the subject of every conversation.

### [g5] Opening a conversation returns it whole
- [r5] When the person opens a conversation, the conversations service shall return the conversation and every message in the conversation.

