"""store: the note storage port's file store (spec/modules/note-storage.md). `store` adds one line to the end of notes.json,
in the folder it is given: the note's number and the note. `fetch` returns every note kept there, the last line of a number
being the note, none when there is no notes.json; a list written before the lines is read as it is."""
import json
from pathlib import Path


def fetch(root):
    try:
        text = (Path(root) / "notes.json").read_text()
    except FileNotFoundError:
        return []
    notes = []
    if text.startswith("["):
        notes, end = json.JSONDecoder().raw_decode(text)
        text = text[end:]
    for line in text.splitlines():
        if line.strip():
            number, note = json.loads(line)
            notes[number - 1:number] = [note]
    return notes


def store(root, number, note):
    with open(Path(root) / "notes.json", "a") as file:
        file.write(json.dumps([number, note]) + "\n")
