---
id: bounded-context/example.org/notes/notes-cli/adapter/file-store
kind: adapter
title: the file store
language: codified-2
imports: [request]
realises: [note-storage#r1, note-storage#r2]
providers: [bounded-context/example.org/notes/file-system@2017]
uses:
  - note-storage.store → file-system.read
  - note-storage.store → file-system.write
  - note-storage.fetch → file-system.read
---

# the file store

## Purpose

The adapter that answers the notes service's note storage port with the machine's file system: every note kept in
one file, `notes.json`, read whole and written whole.
