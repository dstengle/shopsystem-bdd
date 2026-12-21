---
id: capability/example.org/notes/notes-cli/adapter/file-store/file-store
kind: capability
title: The file store
narrator: the notes service
group: service
module: note-storage
specifies: service note-storage
language: codified-2
retired: []
unbuilt: []
---

# The file store

## Purpose

How the file store answers each operation of the note storage port with the file system's: every note kept in one
file, read whole and written whole.

## Behaviour

### [r1] Storing a note reads the file and writes it whole
When the notes service stores a note, the note storage service shall read a file and write the file.

### [r2] A file written keeps every note
When the file system completes the request to write a file, the note storage service shall keep every note.

### [r3] Fetching the notes reads the file
When the notes service fetches the notes, the note storage service shall read a file.

### [r4] A file read returns every note
When the file system returns the request to read a file, the note storage service shall return every note.

### [r5] A file the file system does not hold is no note
If the file system refuses the request to read a file, then the note storage service shall return no note.
