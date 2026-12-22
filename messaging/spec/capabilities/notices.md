---
id: capability/missingmass.io/shopsystem/messaging/notices
kind: capability
title: Notices
narrator: the person
group: service
module: conversations
specifies: service notices
language: codified-2
retired: []
unbuilt: []
---

# Notices

## Purpose
Participants follow milestones of the work (a slice closed, a batch merged, a pull request ready, a transaction answered or delivered): a participant subscribes to the milestones it follows, a milestone a context announces is kept as a notice in the mailbox of every participant that follows it, and a notice announced twice with its key is kept once.

## Behaviour
### [r1] Subscribing to a milestone keeps a subscription to it in the participant's mailbox
When a participant subscribes to a milestone, the notices service shall keep a subscription in the mailbox of the participant and return the subscription to the milestone.

### [r2] A milestone announced is kept as a notice in the mailbox of each participant that follows it
While the mailbox of a participant holds a subscription to a milestone, when a context announces the milestone, the notices service shall keep a notice in the mailbox and return the notice for the milestone.

### [r3] A milestone announced is not kept in the mailbox of a participant that does not follow it
While the mailbox of a participant holds no subscription, when a context announces a milestone, the notices service shall keep no notice in the mailbox.

### [r4] A milestone announced with a key is kept as a notice that has the key
While the mailbox of a participant holds a subscription to a milestone, when a context announces the milestone with a key, the notices service shall keep a notice in the mailbox and return the notice that has the key.

### [r5] A milestone announced again with the key of a notice is kept once
While the mailbox of a participant holds a notice that has a key, if a context announces a milestone with the key, then the notices service shall keep no notice in the mailbox.
