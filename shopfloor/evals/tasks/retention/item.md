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

# Removed notes past the retention period are deleted for good

## Notes

A removed note stays in notes.json for ever. Once the retention period the person set has passed, `notes list` deletes it
from the file for good, so it cannot be brought back.

## Chore

Files:
- notes.py
- store.py
- tests/

Check: `python3 -m pytest -q tests/test_retention.py`
