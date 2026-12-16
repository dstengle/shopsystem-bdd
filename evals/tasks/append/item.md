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

# Storing a note adds one line to notes.json

## Notes

With a few thousand notes, storing one has become slow. `store` opens notes.json to append alone and adds one line of JSON to
its end, the note's number and the note; it reads nothing of the file. `fetch` reads the lines, and the last line of a number
is the note. A notes.json as people have it today is still read: the lines added to it come after its list.

## Chore

Files:
- store.py
- tests/

Check: `python3 -m pytest -q tests/test_append.py`
