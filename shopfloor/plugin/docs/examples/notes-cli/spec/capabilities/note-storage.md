---
id: capability/example.org/notes/notes-cli/note-storage
kind: capability
title: Note storage
narrator: the notes service
group: service
module: note-storage
specifies: service note-storage
language: codified-2
retired: []
unbuilt: []
---

# Note storage

## Purpose

Storing and fetching the notes the notes service keeps.

## Behaviour

### [g1] Storing a note keeps it
- [r1] When the notes service stores a note, the note storage service shall keep the note.
Relied on by: notes#r6, notes#r8

### [g2] Fetching the notes returns every note
- [r2] When the notes service fetches the notes, the note storage service shall return every note.
Relied on by: notes#r7
