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
retired: [r1, r3]
unbuilt: []
---

# Notes

## Purpose

Adding, listing and removing notes.

## Behaviour

### [r2] A note added without a title is refused
If the person adds a note without a title, then the notes service shall refuse the request and name the title.
serves: keep-notes

### [r4] Removing a note sets its status to removed
When the person removes a note, the notes service shall set the status of the note to `removed`.
serves: clear-notes

### [r5] A removed note is not removed again
If the person removes a note whose status is `removed`, then the notes service shall refuse the request.
serves: clear-notes

### [r6] A note added with a title and a tag is stored
When the person adds a note with a title and a tag, the notes service shall store the note under the tag.
serves: keep-notes

### [r7] Listing the notes fetches them
When the person lists the notes, the notes service shall fetch the notes.
serves: find-notes

### [r8] Removing a kept note stores it
When the person removes a note whose status is `kept`, the notes service shall store the note.
serves: clear-notes

### [r9] A stored note is kept
When the note storage service completes the request to store a note, the notes service shall keep the note.
serves: keep-notes

### [r10] The fetched notes are returned
When the note storage service returns the request to fetch the notes, the notes service shall return every note.
serves: find-notes

## Dropped
