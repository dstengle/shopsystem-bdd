---
id: capability/missingmass.io/shopsystem/messaging/mail-client
kind: capability
title: Mail client
narrator: the person
group: service
module: conversations
specifies: service conversations
language: codified-2
retired: [g1, r1, g4, r4, g5, r5, g6, r6, g19, r19, g21, r21]
unbuilt: [r27, r28]
---

# Mail client

## Purpose
The person holds conversations with an agent in a text interface shaped like a mail client: starting it lists the conversations kept by subject, a conversation started there with a subject is kept and shown, a message written in it is shown with the agent's answer in the same conversation, and a conversation opened there is shown whole so the person carries it on.

## Behaviour
### [g2] A conversation started in the mail client is kept and returned
- [r2] When the person starts a conversation in a mail client with a subject, the mail client service shall keep the conversation and return the conversation.

### [g3] A conversation started in the mail client without a subject is refused
- [r3] If the person starts a conversation in a mail client without a subject, then the mail client service shall refuse the request and name the subject.

### [g7] An answer that lands in a conversation the mail client does not show is kept there and marks the conversation unread
- [r7] While a mail client shows a conversation, when an agent answers a message in another conversation, the mail client service shall keep an answer that follows the message in the conversation and set the status of the conversation to `unread`.

### [g8] An answer that lands in the conversation the mail client shows is kept and returned
- [r8] While a mail client shows a conversation, when an agent answers a message in the conversation, the mail client service shall keep an answer that follows the message in the conversation and return the answer.

### [g9] Opening an unread conversation in the mail client marks it read
- [r9] While a conversation is `unread`, when the person opens the conversation in a mail client, the mail client service shall set the status of the conversation to `read`.

### [g10] A message written in the mail client is kept and the answer to it is shown on its way
- [r10] While a mail client shows a conversation, when the person writes a message in the mail client, the mail client service shall keep the message in the conversation, set the progress of the conversation to `answering` and return the progress of the conversation.

### [g11] A conversation opened in the mail client is returned whole with the progress of every conversation
- [r11] When the person opens a conversation in a mail client, the mail client service shall return the subject of the conversation, every message in the conversation and the progress of every conversation.

### [g12] Starting the mail client returns the subject, the last message, the status and the progress of every conversation
- [r12] When the person starts a mail client, the mail client service shall return the subject of every conversation, the last message of every conversation, the status of every conversation and the progress of every conversation.

### [g13] An answer that lands in a conversation ends the answer on its way
- [r13] While the progress of a conversation is `answering`, when an agent answers a message in the conversation, the mail client service shall set the progress of the conversation to `idle`.

### [g14] An agent program that fails on a message ends the answer on its way and is named
- [r14] If the agent program fails on a message in a conversation, then the mail client service shall set the progress of the conversation to `idle` and name the agent program.

### [g15] An answer that lands in a conversation no mail client shows is kept there and marks the conversation unread
- [r15] When an agent answers a message in a conversation that no mail client shows, the mail client service shall keep an answer that follows the message in the conversation and set the status of the conversation to `unread`.

### [g16] A conversation filed in a folder in the mail client is kept in the folder
- [r16] When the person files a conversation in a mail client with a folder, the mail client service shall keep the conversation in the folder.

### [g17] A conversation filed again in another folder is moved to that folder
- [r17] While a conversation is in a folder, when the person files the conversation in a mail client with another folder, the mail client service shall keep the conversation in the folder.

### [g18] Filing a conversation without a folder is refused
- [r18] If the person files a conversation in a mail client without a folder, then the mail client service shall refuse the request and name the folder.

### [g20] Listing a folder that holds no conversation returns none
- [r20] When the person lists the conversations in a mail client with a folder that holds no conversation, the mail client service shall return no conversation.

### [g22] Listing a folder returns every conversation in it and no conversation of another
- [r22] While a folder holds a conversation, when the person lists the conversations in a mail client with the folder, the mail client service shall return the subject of every conversation in the folder, the last message of every conversation in the folder, the status of every conversation in the folder and the progress of every conversation in the folder and return no conversation that is not in the folder.

### [g23] Listing the inbox returns every conversation in no folder and no conversation filed in a folder
- [r23] When the person lists the conversations in a mail client without a folder, the mail client service shall return the subject of every conversation that is in no folder, the last message of every conversation that is in no folder, the status of every conversation that is in no folder and the progress of every conversation that is in no folder and return no conversation that is in a folder.

### [g24] Starting a new conversation in the mail client returns an empty conversation until it has a subject
- [r24] When the person starts a new conversation in a mail client, the mail client service shall return the new conversation and return no message.

### [g25] Listing the folders in the mail client returns every folder a conversation is filed in
- [r25] When the person lists the folders in a mail client, the mail client service shall return every folder that holds a conversation.

### [g26] A conversation started with the shop in the mail client is kept in the shop's mailbox
- [r26] When the person starts a conversation in a mail client with a subject and the shop, the mail client service shall keep the conversation in the mailbox of the shop and return the conversation.

### [g27] A message written in the mail client over several lines is kept with its line breaks
- [r27] While a mail client shows a conversation, when the person writes a message that holds a line break in the mail client, the mail client service shall keep the message in the conversation and keep every line break in the message.

### [g28] A conversation opened in the mail client shows each message with its line breaks
- [r28] While a message in a conversation holds a line break, when the person opens the conversation in a mail client, the mail client service shall return the message and every line break in the message.

