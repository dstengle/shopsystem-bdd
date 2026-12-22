---
id: capability/missingmass.io/shopsystem/shopsystem-bdd/epics
kind: capability
title: Epics
narrator: the person
group: service
module: tracking
specifies: service epics
language: codified-2
retired: [g34, r34, g42, r42]
unbuilt: [r47]
---

# Epics

## Purpose
The epics the person states: each a goal with a finish in the person's words, the quotes it rests on and the items that join it, a draft that groups ideas until the person starts it, closed once its goal is met or given up, and shown with its items in dependency order.

## Behaviour
### [r1] An epic opened is kept as a draft with its title, its goal and its quote
When the person opens an epic with a title and a goal and a quote, the epics service shall keep the epic that has the title, keep the epic that has the goal, keep the epic that has the quote and keep the epic whose status is `draft`.

### [r2] An epic is not opened without a title
If the person opens an epic without a title, then the epics service shall refuse the request and name the title.

### [r3] An epic is not opened without a goal
If the person opens an epic without a goal, then the epics service shall refuse the request and name the goal.

### [r4] A draft epic started becomes started
While an epic is `draft`, when the person starts the epic, the epics service shall set the status of the epic to `started` and keep the epic.

### [r5] Only a draft epic is started
While an epic is not `draft`, if the person starts the epic, then the epics service shall refuse the request and name the epic.

### [r6] An item joined to an epic that is not closed is in the epic
While an epic is not `closed` and an item is in no epic, when the person joins the item to the epic, the epics service shall keep the epic that holds the item.

### [r7] An item is not joined to an epic that does not exist
If the person joins an item to an epic that does not exist, then the epics service shall refuse the request and name the epic.

### [r8] An item is not joined to a closed epic
While an epic is `closed`, if the person joins an item to the epic, then the epics service shall refuse the request and name the epic.

### [r9] An item in an epic is not joined to another epic
While an epic holds an item, if the person joins the item to another epic, then the epics service shall refuse the request and name the epic.

### [r10] An item removed from an epic is no longer in it
While an epic holds an item, when the person removes the item from the epic, the epics service shall keep an epic that does not hold the item.

### [r11] An item not in an epic is not removed from it
While an epic exists and an item that the epic does not hold exists, if the person removes the item from the epic, then the epics service shall refuse the request and name the item.

### [r12] An epic that is not closed becomes closed when closed
While an epic is not `closed`, when the person closes the epic, the epics service shall set the status of the epic to `closed` and keep the epic.

### [r13] A closed epic is not closed again
While an epic is `closed`, if the person closes the epic, then the epics service shall refuse the request and name the epic.

### [r14] An epic shown gives its title, its goal, its quotes and its items with their statuses
When the person shows an epic, the epics service shall return the epic, the title of the epic, the goal of the epic, every quote of the epic, every item in the epic and the status of every item in the epic.

### [r15] An epic shown gives an item after the prerequisite it depends on
While an epic holds a prerequisite and an item that has a dependency on the prerequisite, when the person shows the epic, the epics service shall return the prerequisite that precedes the item.

### [r16] An epic that does not exist is not shown
If the person shows an epic that does not exist, then the epics service shall refuse the request and name the epic.

### [r17] An epic that is not closed ranked takes the rank the person gives
While the status of an epic is not `closed`, when the person ranks the epic with the rank `2`, the epics service shall keep the epic.

### [r18] A closed epic is not ranked
While an epic is `closed`, if the person ranks the epic, then the epics service shall refuse the request and name the epic.

### [r19] An epic that does not exist is not ranked
If the person ranks an epic that does not exist, then the epics service shall refuse the request and name the epic.

### [r20] The roadmap gives each epic that is not closed with its title, its status and its items with their statuses
While an epic is not `closed`, when the person shows the roadmap, the epics service shall return the epic, the title of the epic, the status of the epic, every item in the epic and the status of every item in the epic.

### [r22] The roadmap gives the epics in rank order
When the person shows the roadmap, the epics service shall return every epic whose status is not `closed`, ordered by rank, in ascending order.

### [r24] The roadmap gives an item of an epic after the prerequisite it depends on
While an epic is not `closed` and the epic holds a prerequisite and an item that has a dependency on the prerequisite, when the person shows the roadmap, the epics service shall return the prerequisite that precedes the item.

### [r25] The roadmap gives an item of an epic with no dependency before an item of the epic of lower value
While an epic whose status is not `closed` holds an item whose value is `high-value` that has no dependency and an item whose value is `low-value`, when the person shows the roadmap, the epics service shall return the item whose value is `low-value` that the item whose value is `high-value` precedes.

### [r26] The roadmap gives the items in no epic after the items of the epics
While an epic whose status is not `closed` holds an item and an item is in no epic, when the person shows the roadmap, the epics service shall return the item that the item in the epic precedes.

### [r27] A release note gives each epic that moved with its delivered item under it
While an epic holds an item in a release note, when the person drafts the release note, the epics service shall return the epic and the item.

### [r28] A release note says which epic that moved is closed
While an epic is `closed` and the epic holds an item in a release note, when the person drafts the release note, the epics service shall return the epic and the status of the epic.

### [r29] A release note gives the delivered items in no epic
While an item in a release note is in no epic, when the person drafts the release note, the epics service shall return the item.

### [r30] A release note gives the items in no epic after the epics
While an epic holds an item in a release note and another item in the release note is in no epic, when the person drafts the release note, the epics service shall return the epic that precedes the item.

### [r21] A release note leaves out an epic that did not move
While a release note exists and an epic holds no item in the release note, when the person drafts the release note, the epics service shall not return the epic.

### [r35] The flow names a shaped item of a started epic to ready
While an epic whose status is `started` holds an item whose status is `shaped`, when a session shows the flow, the epics service shall return the item and a flow step whose instruction is `ready item`.

### [r36] The flow names a ready item of a started epic to batch
While an epic whose status is `started` holds an item whose status is `ready`, when a session shows the flow, the epics service shall return the item and a flow step whose instruction is `batch item`.

### [r32] A follow-up of an item in an epic joins the epic
While an epic holds an item, when a session notes a follow-up from the item, the epics service shall keep the epic that holds the follow-up.

### [r33] The flow names no item outside every started epic
While an item is in no epic whose status is `started`, when a session shows the flow, the epics service shall not return the item.

### [r37] The clusters give an idea in the cluster of the idea it depends on
While a prerequisite whose status is `idea` is in no epic and an item whose status is `idea` that is in no epic has a dependency on the prerequisite, when a session shows the clusters, the epics service shall return the item in a cluster that holds the prerequisite.

### [r38] The clusters give each idea in no epic in one cluster
While an item whose status is `idea` is in no epic, when a session shows the clusters, the epics service shall return the item in a cluster.

### [r39] The clusters leave out an item in an epic
While an epic holds an item, when a session shows the clusters, the epics service shall not return the item.

### [r40] The clusters leave out an item that is not an idea
While the status of an item is not `idea`, when a session shows the clusters, the epics service shall not return the item.

### [r41] The clusters give each idea with the capability it belongs to
While an item whose status is `idea` that is in no epic belongs to a capability, when a session shows the clusters, the epics service shall return the item and the capability that the item belongs to.

### [r46] The flow names an idea of a started epic with no question on it to refine
While an epic whose status is `started` holds an item whose status is `idea` and no question on the item exists, when a session shows the flow, the epics service shall return the item and a flow step whose instruction is `refine item`.

### [r43] The flow names a refined item of a started epic to shape
While an epic whose status is `started` holds an item whose status is `refined`, when a session shows the flow, the epics service shall return the item and a flow step whose instruction is `shape item`.

### [r44] The flow names an idea of a started epic with a question on it to ask the person, with the question
While an epic whose status is `started` holds an item whose status is `idea` and a question on the item exists, when a session shows the flow, the epics service shall return the item, the question on the item and a flow step whose instruction is `ask the person`.

### [r45] The flow gives the ideas to ask the person about together, before the other items
While an epic whose status is `started` holds an item whose status is `idea` and a question on the item exists and the epic holds an item whose status is `refined`, when a session shows the flow, the epics service shall return the item whose status is `refined` that the item whose status is `idea` precedes.

### [r47] A follow-up has the item it was noted from as its origin
When a session notes a follow-up from an item, the epics service shall keep the follow-up that has an origin that names the item.

