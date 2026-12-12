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

# The removed notes are cleared out of the file

## Notes

A removed note stays in notes.json for ever, its title and its tags with it. `notes clear` takes the removed notes out for
good: nothing the person wrote in one is left in the file. People write a note's number down beside their work, so a
number means one note and never another, whatever is cleared or added after. A number whose note was cleared is refused as
a removed note is. A clear that finds no removed note exits 0 and changes nothing. notes.json stays one JSON list, and
the files people have today go on being read.

## Requirements

### notes

#### [g11] Clearing the notes keeps the kept ones alone
- [r11] When the person clears the notes, the notes service shall keep every note whose status is `kept` and keep no note whose status is `removed`.

### notes-cli model

```model
service notes
  operation clear()  outcomes: done
```

- **clear** (verb, action) → operation notes.clear. Forms: clears, cleared. Frame: <actor> clears the notes.

### cli adapter

```toml
[operations."notes.clear"]
command = "notes clear"
```
