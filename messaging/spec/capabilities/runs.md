---
id: capability/missingmass.io/shopsystem/messaging/runs
kind: capability
title: Runs
narrator: the person
group: service
module: conversations
specifies: service runs
language: codified-2
retired: [g6, r6, g4, r4, g7, r7]
unbuilt: [r23, r24]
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

### [g8] No run state is kept in a conversation
- [r8] The runs service shall not keep a run state in a conversation.

### [g9] No node response is kept in a conversation
- [r9] The runs service shall not keep a node response in a conversation.

### [g10] A run started again after a lost run reads a handoff of the conversation, its branch and the checkpoints on it, and retires the lost run's effects
- [r10] While a run on a conversation is `lost`, when the watcher starts a run on the conversation, the runs service shall return a handoff of the conversation that fits the budget of the conversation, the branch of the conversation and every checkpoint on the branch, return no node response and set the status of every effect of the run to `retired`.

### [g11] A handoff holds the first message of its conversation
- [r11] A handoff of a conversation always holds every first message of the conversation.

### [g12] A handoff holds the latest turns of its conversation
- [r12] A handoff of a conversation always holds every latest turn of the conversation.

### [g13] A handoff holds the partial work of an interrupted turn
- [r13] A handoff of a conversation always holds the partial work of every turn in the conversation whose status is `interrupted`.

### [g14] A handoff holds the key outcomes of its conversation
- [r14] A handoff of a conversation always holds every key outcome of the conversation.

### [g16] A message a handoff references is read on demand
- [r16] While a handoff of a conversation references a message, when a node of a run on the conversation reads the message, the runs service shall return the message.

### [g17] A node's response goes to the log of its run and a checkpoint marks where the run stands on the branch
- [r17] When a node of a run answers a message in a conversation, the runs service shall keep a node response in the log of the run and keep a checkpoint on the branch of the conversation.

### [g18] A checkpoint is never kept in a commit
- [r18] The runs service shall not keep a checkpoint in a commit.

### [g21] A run on a conversation with the shop runs in the shop's repository with its skills and live directives, and the shop agent answers its last message
- [r21] When the watcher starts a run on a conversation with the shop, the runs service shall keep a run in the repository of the shop, return every skill of the shop and every directive of the shop whose status is `live` and answer the last message of the conversation through the shop agent.

### [g22] The shop agent's answer to the last message of a conversation with the shop is kept in the conversation
- [r22] When the shop agent completes the request to answer the last message of a conversation through the shop agent, the runs service shall keep an answer in the conversation that follows the last message.

### [g23] A run on a conversation with the shop that has no registered repository runs in the context folder of the record context of the shop file that lists this bounded context
- [r23] While a shop file lists this bounded context and the shop has no registered repository, when the watcher starts a run on a conversation with the shop, the runs service shall keep a run in the context folder of the record context of the shop file.

### [g24] A run on a conversation with the shop that has a registered repository runs in the registered repository
- [r24] While the shop has a registered repository, when the watcher starts a run on a conversation with the shop, the runs service shall keep a run in the registered repository of the shop.

