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

# The notes are listed twenty at most

## Notes

With a few hundred notes, the list fills the screen and the new ones are lost in it. `notes list` prints the twenty kept notes
with the greatest numbers, in the order and the form of today and each with the number it has today. Removed notes are not
counted among the twenty. With twenty kept notes or fewer, it prints all of them.

## Chore

Files:
- notes.py
- tests/

Check: `python3 -m pytest -q tests/test_list.py`
