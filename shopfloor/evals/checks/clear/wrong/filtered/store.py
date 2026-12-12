"""store: the note storage port's file store (spec/modules/note-storage.md). `store` keeps a note at its number in
notes.json, in the folder it is given, written whole to notes.json.new and renamed over notes.json, so a reader never
sees half a file; `fetch` returns every note kept there, none when there is no notes.json. notes.py asks nothing else
of it."""
import json
import os
from pathlib import Path


def fetch(root):
    try:
        return json.loads((Path(root) / "notes.json").read_text())
    except FileNotFoundError:
        return []


def store(root, number, note):
    notes = fetch(root)
    notes[number - 1:number] = [note]
    replace(root, notes)


def replace(root, notes):
    new = Path(root) / "notes.json.new"
    new.write_text(json.dumps(notes, indent=1) + "\n")
    os.replace(new, Path(root) / "notes.json")
