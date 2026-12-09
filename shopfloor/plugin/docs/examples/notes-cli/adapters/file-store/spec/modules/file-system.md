---
id: module/example.org/notes/notes-cli/adapter/file-store/file-system
kind: port
imports: []
---

# The file system

## Purpose

The file system as the file store asks it, restated from its contract.

```model
object file
  attributes: content (text)

service file-system
  operation write(file)  outcomes: done
  operation read(file)  outcomes: returned → the content of the file | refused
```
