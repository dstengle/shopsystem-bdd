---
id: module/example.org/notes/notes-cli/note-storage
kind: port
imports: [notes-cli]
---

# Note storage

## Purpose

Storing and fetching the notes the notes service keeps.

```model
service note-storage
  operation store(note)  outcomes: done
  operation fetch()  outcomes: returned → every note
```
