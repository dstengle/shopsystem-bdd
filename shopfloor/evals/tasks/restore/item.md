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

# A removed note is restored

## Notes

A note removed by mistake comes back as it was: its title, its tags and its number unchanged. `notes restore` takes the
note's number, as `notes remove` does; a refusal prints to standard error, says which note it refuses and exits 1,
storing nothing.

## Requirements

### notes

#### [g11] A removed note is restored and stored
- [r11] When the person restores a note whose status is `removed`, the notes service shall set the status of the note to `kept` and store the note.

#### [g12] A kept note is not restored
- [r12] If the person restores a note whose status is `kept`, then the notes service shall refuse the request.

### notes-cli model

```model
object note
  lifecycle status: kept → removed; removed → kept

service notes
  operation restore(note)  outcomes: done | refused
```

- **restore** (verb, action) → operation notes.restore. Forms: restores, restored. Frame: <actor> restores <note>.

### cli adapter

```toml
[operations."notes.restore"]
command = "notes restore"
[operations."notes.restore".parameters]
note = { positional = 1, example = "1" }
```
