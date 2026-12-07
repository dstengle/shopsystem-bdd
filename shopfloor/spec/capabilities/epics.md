---
id: capability/missingmass.io/shopsystem/shopsystem-bdd/epics
kind: capability
title: Epics
narrator: the person
group: service
module: tracking
specifies: service epics
language: codified-2
retired: []
unbuilt: [r1, r2, r3, r4, r5, r6, r7, r8, r9, r10, r11, r12, r13, r14, r15, r16]
---

# Epics

## Purpose
The epics the person states: each a goal with a finish in the person's words, the quotes it rests on and the items that join it, a draft that groups ideas until the person starts it, closed once its goal is met or given up, and shown with its items in dependency order.

## Behaviour
### [g1] An epic opened is kept as a draft with its title, its goal and its quote
- [r1] When the person opens an epic with a title and a goal and a quote, the epics service shall keep the epic that has the title, keep the epic that has the goal, keep the epic that has the quote and keep the epic whose status is `draft`.

### [g2] An epic is not opened without a title
- [r2] If the person opens an epic without a title, then the epics service shall refuse the request and name the title.

### [g3] An epic is not opened without a goal
- [r3] If the person opens an epic without a goal, then the epics service shall refuse the request and name the goal.

### [g4] A draft epic started becomes started
- [r4] While an epic is `draft`, when the person starts the epic, the epics service shall set the status of the epic to `started` and keep the epic.

### [g5] Only a draft epic is started
- [r5] While an epic is not `draft`, if the person starts the epic, then the epics service shall refuse the request and name the epic.

### [g6] An item joined to an epic that is not closed is in the epic
- [r6] While an epic is not `closed` and an item is in no epic, when the person joins the item to the epic, the epics service shall keep the epic that holds the item.

### [g7] An item is not joined to an epic that does not exist
- [r7] If the person joins an item to an epic that does not exist, then the epics service shall refuse the request and name the epic.

### [g8] An item is not joined to a closed epic
- [r8] While an epic is `closed`, if the person joins an item to the epic, then the epics service shall refuse the request and name the epic.

### [g9] An item in an epic is not joined to another epic
- [r9] While an epic holds an item, if the person joins the item to another epic, then the epics service shall refuse the request and name the epic.

### [g10] An item removed from an epic is no longer in it
- [r10] While an epic holds an item, when the person removes the item from the epic, the epics service shall keep an epic that does not hold the item.

### [g11] An item not in an epic is not removed from it
- [r11] While an epic exists and an item that the epic does not hold exists, if the person removes the item from the epic, then the epics service shall refuse the request and name the item.

### [g12] An epic that is not closed becomes closed when closed
- [r12] While an epic is not `closed`, when the person closes the epic, the epics service shall set the status of the epic to `closed` and keep the epic.

### [g13] A closed epic is not closed again
- [r13] While an epic is `closed`, if the person closes the epic, then the epics service shall refuse the request and name the epic.

### [g14] An epic shown gives its title, its goal, its quotes and its items with their statuses
- [r14] When the person shows an epic, the epics service shall return the epic, the title of the epic, the goal of the epic, every quote of the epic, every item in the epic and the status of every item in the epic.

### [g15] An epic shown gives an item after the prerequisite it depends on
- [r15] While an epic holds a prerequisite and an item that has a dependency on the prerequisite, when the person shows the epic, the epics service shall return the prerequisite that precedes the item.

### [g16] An epic that does not exist is not shown
- [r16] If the person shows an epic that does not exist, then the epics service shall refuse the request and name the epic.

