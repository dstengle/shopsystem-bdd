---
id: capability/example.org/notes/notes-cli/notes
kind: capability
title: Notes
narrator: the person
group: service
module: notes-cli
specifies: service notes
language: codified-2
rests_on: []
retired: [g1, r1, g3, r3]
unbuilt: []
---

# Notes

## Purpose

Adding, listing and removing notes.

## Behaviour

### [g2] A note added without a title is refused
serves: keep-notes
- [r2] If the person adds a note without a title, then the notes service shall refuse the request and name the title.

### [g4] Removing a note sets its status to removed
serves: clear-notes
- [r4] When the person removes a note, the notes service shall set the status of the note to `removed`.

### [g5] A removed note is not removed again
serves: clear-notes
- [r5] If the person removes a note whose status is `removed`, then the notes service shall refuse the request.

### [g6] A note added with a title and a tag is stored
serves: keep-notes
- [r6] When the person adds a note with a title and a tag, the notes service shall store the note under the tag.

### [g7] Listing the notes fetches them
serves: find-notes
- [r7] When the person lists the notes, the notes service shall fetch the notes.

### [g8] Removing a kept note stores it
serves: clear-notes
- [r8] When the person removes a note whose status is `kept`, the notes service shall store the note.

### [g9] A stored note is kept
serves: keep-notes
- [r9] When the note storage service completes the request to store a note, the notes service shall keep the note.

### [g10] The fetched notes are returned
serves: find-notes
- [r10] When the note storage service returns the request to fetch the notes, the notes service shall return every note.

### [g11] A note added without a tag is refused
- [r11] If the person adds a note without a tag, then the notes service shall refuse the request and name the tag.

### [g12] A removed note is restored and stored
- [r12] When the person restores a note whose status is `removed`, the notes service shall set the status of the note to `kept` and store the note.

### [g13] A kept note is not restored
- [r13] If the person restores a note whose status is `kept`, then the notes service shall refuse the request.

## Dropped
