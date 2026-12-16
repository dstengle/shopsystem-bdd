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

# A note is marked urgent

## Notes

`notes add --title "Pay rent" --tag home --urgent` marks the note it adds urgent; a note added without `--urgent` is a usual
one. `notes list` prints a `!` between the number and the title of an urgent note, `3 ! Pay rent #home`, and every other
line as today.

## Requirements

### notes

#### [g11] A note added with the urgent mark is urgent
- [r11] When the person adds a note with a title and the urgent mark, the notes service shall set the urgency of the note to `urgent`.

### notes-cli model

```model
object note
  attributes: urgency: usual | urgent

service notes
  operation add(title, tag, urgent mark (flag))  outcomes: done → the note | refused: no title
```

- **urgency** (attribute) → attribute note.urgency. Whether a note is urgent or a usual one.
- **usual** (adjective) → value note.urgency usual.
- **urgent** (adjective) → value note.urgency urgent.

### cli adapter

```toml
[operations."notes.add"]
command = "notes add"
[operations."notes.add".parameters]
title = { option = "--title", example = "Buy milk" }
tag = { option = "--tag", repeat = true }
"urgent mark" = { option = "--urgent", flag = true }
```
