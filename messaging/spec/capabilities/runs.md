---
id: capability/missingmass.io/shopsystem/messaging/runs
kind: capability
title: Runs
narrator: the person
group: service
module: conversations
specifies: service runs
language: codified-2
retired: []
unbuilt: [r1, r2, r3, r4, r6, r7, r8, r9]
---

# Runs

## Purpose
A conversation is taken forward by a run of a graph: a message written to a participant is kept in the participant's mailbox and the participant notified, the watcher starts a run on a conversation that holds a message no answer follows, a node of the run answers in the conversation, the run keeps its own state and its nodes' responses in its log and never in the conversation, and a run whose state is lost is started again from the conversation and its branch.

## Behaviour
### [g1] A message written to a participant in the mail client is kept in its mailbox and the participant is notified
- [r1] While a mail client shows a conversation with a participant, when the person writes a message in the mail client, the mail client service shall keep the conversation in the mailbox of the participant and notify the participant of the message.

### [g2] The watcher starts a running run on a conversation that holds a message no answer follows
- [r2] While a conversation holds a message that no answer follows, when the watcher starts a run on the conversation, the runs service shall keep a run on the conversation and set the status of the run to `running`.

### [g3] A second run on a conversation a run is running on is refused, so a message is answered once
- [r3] While a run on a conversation is `running`, if the watcher starts a run on the conversation, then the runs service shall refuse the request and name the run.

### [g4] A node's response goes to the log of its run
- [r4] When a node of a run answers a message in a conversation, the runs service shall keep a node response in the log of the run.

### [g6] A run started again after a lost run reads the conversation and its branch and retires the lost run's effects
- [r6] While a run on a conversation is `lost`, when the watcher starts a run on the conversation, the runs service shall return the first message of the conversation, the last message of the conversation and the branch of the conversation, return no node response and set the status of every effect of the run to `retired`.

### [g7] A run on a conversation with the shop runs in the shop's repository with its skills and live directives
- [r7] When the watcher starts a run on a conversation with the shop, the runs service shall keep a run in the repository of the shop and return every skill of the shop and every directive of the shop whose status is `live`.

### [g8] No run state is kept in a conversation
- [r8] The runs service shall not keep a run state in a conversation.

### [g9] No node response is kept in a conversation
- [r9] The runs service shall not keep a node response in a conversation.

