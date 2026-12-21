---
id: capability/example.org/acme/checklists/checklists
kind: capability
title: Checklists
narrator: a person keeping checklists
group: service
module: checklists
specifies: service checklists
language: codified-2
rests_on: []
retired: []
unbuilt: []
---
# Checklists

## Purpose
The person keeps notes in checklists and reads them back: one checklist, every checklist, a note's characters and
its length.

## Behaviour

### [r1] A checklist listed returns its notes
When the person lists a checklist, the checklists service shall return every note in the checklist.

### [r2] The checklists listed are returned
When the person lists the checklists, the checklists service shall return every checklist.

### [r3] A note's characters listed are returned
When the person lists the characters of a note, the checklists service shall return every character of the note.

### [r4] A note's length shown returns the note
When the person shows the length of a note, the checklists service shall return the note.

### [r5] A note shown is returned
When the person shows a note, the checklists service shall return the note.

## Dropped
