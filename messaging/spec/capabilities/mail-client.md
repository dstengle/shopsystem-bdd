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
unbuilt: []
---

# Mail client

## Purpose
The person holds conversations with an agent in a text interface shaped like a mail client: starting it lists the conversations kept by subject, a conversation started there with a subject is kept and shown, a message written in it is shown with the agent's answer in the same conversation, and a conversation opened there is shown whole so the person carries it on.

## Behaviour
### [r2] A conversation started in the mail client is kept and returned
When the person starts a conversation in a mail client with a subject, the mail client service shall keep the conversation and return the conversation.

### [r3] A conversation started in the mail client without a subject is refused
If the person starts a conversation in a mail client without a subject, then the mail client service shall refuse the request and name the subject.

### [r7] An answer that lands in a conversation the mail client does not show is kept there and marks the conversation unread
While a mail client shows a conversation, when an agent answers a message in another conversation, the mail client service shall keep an answer that follows the message in the conversation and set the status of the conversation to `unread`.

### [r8] An answer that lands in the conversation the mail client shows is kept and returned
While a mail client shows a conversation, when an agent answers a message in the conversation, the mail client service shall keep an answer that follows the message in the conversation and return the answer.

### [r9] Opening an unread conversation in the mail client marks it read
While a conversation is `unread`, when the person opens the conversation in a mail client, the mail client service shall set the status of the conversation to `read`.

### [r10] A message written in the mail client is kept and the answer to it is shown on its way
While a mail client shows a conversation, when the person writes a message in the mail client, the mail client service shall keep the message in the conversation, set the progress of the conversation to `answering` and return the progress of the conversation.

### [r11] A conversation opened in the mail client is returned whole with the progress of every conversation
When the person opens a conversation in a mail client, the mail client service shall return the subject of the conversation, every message in the conversation and the progress of every conversation.

### [r12] Starting the mail client returns the subject, the last message, the status and the progress of every conversation
When the person starts a mail client, the mail client service shall return the subject of every conversation, the last message of every conversation, the status of every conversation and the progress of every conversation.

### [r13] An answer that lands in a conversation ends the answer on its way
While the progress of a conversation is `answering`, when an agent answers a message in the conversation, the mail client service shall set the progress of the conversation to `idle`.

### [r14] An agent program that fails on a message ends the answer on its way and is named
If the agent program fails on a message in a conversation, then the mail client service shall set the progress of the conversation to `idle` and name the agent program.

### [r15] An answer that lands in a conversation no mail client shows is kept there and marks the conversation unread
When an agent answers a message in a conversation that no mail client shows, the mail client service shall keep an answer that follows the message in the conversation and set the status of the conversation to `unread`.

### [r16] A conversation filed in a folder in the mail client is kept in the folder
When the person files a conversation in a mail client with a folder, the mail client service shall keep the conversation in the folder.

### [r17] A conversation filed again in another folder is moved to that folder
While a conversation is in a folder, when the person files the conversation in a mail client with another folder, the mail client service shall keep the conversation in the folder.

### [r18] Filing a conversation without a folder is refused
If the person files a conversation in a mail client without a folder, then the mail client service shall refuse the request and name the folder.

### [r20] Listing a folder that holds no conversation returns none
When the person lists the conversations in a mail client with a folder that holds no conversation, the mail client service shall return no conversation.

### [r22] Listing a folder returns every conversation in it and no conversation of another
While a folder holds a conversation, when the person lists the conversations in a mail client with the folder, the mail client service shall return the subject of every conversation in the folder, the last message of every conversation in the folder, the status of every conversation in the folder and the progress of every conversation in the folder and return no conversation that is not in the folder.

### [r23] Listing the inbox returns every conversation in no folder and no conversation filed in a folder
When the person lists the conversations in a mail client without a folder, the mail client service shall return the subject of every conversation that is in no folder, the last message of every conversation that is in no folder, the status of every conversation that is in no folder and the progress of every conversation that is in no folder and return no conversation that is in a folder.

### [r24] Starting a new conversation in the mail client returns an empty conversation until it has a subject
When the person starts a new conversation in a mail client, the mail client service shall return the new conversation and return no message.

### [r25] Listing the folders in the mail client returns every folder a conversation is filed in
When the person lists the folders in a mail client, the mail client service shall return every folder that holds a conversation.

### [r26] A conversation started with the shop in the mail client is kept in the shop's mailbox
When the person starts a conversation in a mail client with a subject and the shop, the mail client service shall keep the conversation in the mailbox of the shop and return the conversation.

### [r27] A message written in the mail client over several lines is kept with its line breaks
While a mail client shows a conversation, when the person writes a message that holds a line break in the mail client, the mail client service shall keep the message in the conversation and keep every line break in the message.

### [r28] A conversation opened in the mail client shows each message with its line breaks
While a message in a conversation holds a line break, when the person opens the conversation in a mail client, the mail client service shall return the message and every line break in the message.
