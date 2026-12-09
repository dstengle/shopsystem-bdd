---
id: module/example.org/notes/notes-cli/adapter/file-store/note-storage
kind: module
imports: [file-system]
---

# Note storage

## Purpose

The notes service's note storage port, as the file store reads it from its parent's spec: the operations it answers.

```model
object note

service notes

service note-storage
  operation store(note)  outcomes: done
  operation fetch()  outcomes: returned → every note
```
