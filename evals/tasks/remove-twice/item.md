---
id: item/example.org/notes/notes-cli/i4
kind: item
status: ready
provenance: own
value:
urgency:
size:
depends_on: []
---

# Removing a note that is removed already is accepted

## Notes

People remove notes from a script that may run twice, and today the second run stops with an error. `notes remove N` of a
note that is removed already is accepted quietly: it exits 0, prints nothing and stores nothing.

## Chore

Files:
- notes.py
- tests/

Check: `python3 -m pytest -q tests`
