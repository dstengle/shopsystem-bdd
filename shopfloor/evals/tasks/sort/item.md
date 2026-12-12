---
id: item/example.org/notes/notes-cli/i3
kind: item
status: ready
provenance: own
value:
urgency:
size:
depends_on: []
---

# The notes are sorted by title

## Notes

`notes sort` puts the kept notes in the order of their titles, whatever the case of the letters, and the removed notes after
them in the order they had. The notes are then numbered anew from 1 in that order. Titles that differ in case alone count
as equal, and notes of equal titles keep the order they had. Nothing else of a note changes. It prints nothing and exits 0,
with no note too.

## Requirements

### notes

#### [g11] Sorting the notes stores every one
- [r11] When the person sorts the notes, the notes service shall store every note.

### notes-cli model

```model
service notes
  operation sort()  outcomes: done
```

- **sort** (verb, action) → operation notes.sort. Forms: sorts, sorted. Frame: <actor> sorts the notes.

### cli adapter

```toml
[operations."notes.sort"]
command = "notes sort"
```
