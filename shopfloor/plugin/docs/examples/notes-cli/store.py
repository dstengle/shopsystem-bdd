"""store: the note storage port's file store (spec/modules/note-storage.md). `store` keeps a note at its number in
notes.json, in the folder it is given, and `fetch` returns every note kept there; notes.py asks nothing else of it."""
import json
from pathlib import Path


def fetch(root):
    path = Path(root) / "notes.json"
    return json.loads(path.read_text()) if path.is_file() else []


def store(root, number, note):
    notes = fetch(root)
    notes[number - 1:number] = [note]
    (Path(root) / "notes.json").write_text(json.dumps(notes, indent=1) + "\n")
