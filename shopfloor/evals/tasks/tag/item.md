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

# A note added without a tag is refused

## Notes

The refusal prints to standard error and exits 1, as the refusal of a note without a title does; nothing is stored. A note
added with neither a title nor a tag is refused too.

## Requirements

### notes

#### [g11] A note added without a tag is refused
- [r11] If the person adds a note without a tag, then the notes service shall refuse the request and name the tag.
