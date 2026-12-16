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

# A removed note removed again is refused, naming its title

## Notes

The person removes notes by number and cannot tell from a number which note was refused. The refusal prints the note's title
as it was given, to standard error, and exits 1. Removing a kept note answers as it does today.

## Requirements

### notes

retired: [r5]
retires: [r11 r5]

#### [g11] A removed note removed again is refused, naming its title
- [r11] If the person removes a note whose status is `removed`, then the notes service shall refuse the request and name the title of the note.
