---
id: capability/missingmass.io/shopsystem/messaging/threads
kind: capability
title: Threads
narrator: the person
group: service
module: conversations
specifies: service threads
language: codified-2
retired: []
unbuilt: [r1, r2, r3, r4, r5, r6]
---

# Threads

## Purpose
A participant finds a thread again across every mailbox: lists the threads it is in, searches them by subject, by correspondent or by a phrase of their messages, and reads one; a thread a listing does not hold is found by search, never taken for removed.

## Behaviour
### [g1] Listing the threads returns a listing of every conversation the participant is in, with each subject
- [r1] When a participant lists the threads, the threads service shall return a listing of the participant that holds every conversation with the participant and the subject of every conversation with the participant.

### [g2] Searching the threads by a subject returns every conversation the participant is in that has the subject
- [r2] When a participant searches the threads with a subject, the threads service shall return every conversation with the participant that has the subject.

### [g3] Searching the threads by a correspondent returns every conversation with the correspondent in the participant's mailbox
- [r3] While a mailbox holds a conversation with a correspondent, when a participant that has the mailbox searches the threads with the correspondent, the threads service shall return the conversation.

### [g4] Searching the threads by a phrase returns every conversation the participant is in whose messages contain the phrase
- [r4] When a participant searches the threads with a phrase, the threads service shall return every conversation with the participant that holds a message that contains the phrase.

### [g5] Reading a thread returns the conversation and every message in it
- [r5] When a participant reads a conversation, the threads service shall return the conversation and every message in the conversation.

### [g6] A conversation a listing does not hold is found by search and kept, never taken for removed
- [r6] While a mailbox holds a conversation with a participant and a listing of the participant does not hold the conversation, when the participant searches the threads with the subject of the conversation, the threads service shall return the conversation and keep the conversation in the mailbox.

