---
id: capability/missingmass.io/shopsystem/shopsystem-bdd/handoffs
kind: capability
title: Handoffs
narrator: a session
group: service
module: tracking
specifies: service backlog
language: codified-2
retired: [g9, r9, g4, r4]
unbuilt: [r11]
---

# Handoffs

## Purpose
What a session hands off to the next: its summary and what is in flight, told to every session that starts until one takes it up.

## Behaviour
### [g1] A handoff handed off keeps the summary, the live directives' number and both plugins
- [r1] When a session hands off a handoff with a summary, the conversation service shall keep a handoff that holds the summary, the number of directives whose status is `live`, the plugin that the session runs and the installed plugin.

### [g2] A handoff holds every batch that is neither merged nor abandoned
- [r2] While the status of a batch is not `merged` and the status of the batch is not `abandoned`, when a session hands off a handoff, the conversation service shall keep a handoff that holds the batch.

### [g3] A handoff holds every item that waits on the person
- [r3] While the status of an item is `needs-input`, when a session hands off a handoff, the conversation service shall keep a handoff that holds the item.

### [g5] A newer handoff supersedes the open one
- [r5] While an earlier handoff is `open`, when a session hands off a handoff, the conversation service shall set the status of the earlier handoff to `superseded` and keep the handoff.

### [g6] A session that starts is told the open handoff
- [r6] While a handoff is `open`, when a session starts, the conversation service shall notify the session of the handoff.

### [g7] An open handoff taken up becomes taken
- [r7] When a session takes up a handoff whose status is `open`, the conversation service shall set the status of the handoff to `taken` and keep the handoff.

### [g8] A handoff that is not open is not taken up
- [r8] When a session takes up a handoff whose status is not `open`, the conversation service shall refuse the request and name the handoff.

### [g10] A handoff that does not exist is not taken up
- [r10] If a session takes up a handoff that does not exist, then the conversation service shall refuse the request and name the handoff.

### [g11] A handoff holds every started epic and its numbers of items not delivered and withdrawn
- [r11] While an epic is `started`, when a session hands off a handoff, the conversation service shall keep a handoff that holds the epic, the number of items in the epic whose status is not `delivered` and the number of items in the epic whose status is `withdrawn`.

