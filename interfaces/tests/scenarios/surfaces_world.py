"""What the surfaces scenarios run against: a shop of its own in a scratch folder, whose context `notes` keeps a small
domain model and whose context `interfaces` keeps the surface, and the program run on it.

The model is read by the real shop program, the one the pytest plugin `work_items` comes from."""
import os
import pathlib
import subprocess
import sys

import shop_plugin

PROGRAM = pathlib.Path(__file__).resolve().parents[2] / "scripts" / "surfaces.py"
SURFACE = "note-list"
CONTEXT = "notes"

INDEX = """---
id: bounded-context/example.org/sample/notes
kind: bounded-context
title: notes
language: codified-2
imports: [base, request]
---

# notes

## Purpose

Keeps notes.

## Composition

| module | kind | capabilities |
|---|---|---|
| notes | module | |
"""

MODULE = """---
id: module/example.org/sample/notes/notes
kind: module
imports: []
---

# Notes

## Purpose

The notes.

```model
actor the person kind of agent

service notes
  operation list()  outcomes: returned
  operation remove(note)  outcomes: done | refused: note already removed

object note
  attributes: status: kept | removed
```
"""

# What a scenario that names more than one object or attribute adds to the model.
MORE = """
object tag
  attributes: length: short | long

object folder
  attributes: size: small | large

object link
  attributes: target: near | far
"""

VOCABULARY = """---
id: vocabulary/example.org/sample/notes/notes
kind: vocabulary
module: notes
---

# The words of notes

## Terms

- **the person** (proper noun) → actor the person. The human the context works for.
- **the notes service** (proper noun) → service notes. What keeps the notes.
- **note** (noun) → object note. A text the person keeps.
- **status** (attribute) → attribute note.status. Where a note stands.
- **kept** (adjective) → value note.status kept. Said of a note that is held.
- **removed** (adjective) → value note.status removed. Said of a note that is no longer held.
"""

MORE_TERMS = """- **tag** (noun) → object tag. A word a note is found by.
- **folder** (noun) → object folder. What holds notes.
- **link** (noun) → object link. What leads from a note to another.
- **length** (attribute) → attribute tag.length. How long a tag is.
- **size** (attribute) → attribute folder.size. How much a folder holds.
- **target** (attribute) → attribute link.target. How far off what a link leads to is.
"""


def plugin():
    """The folder of the plugin the tests run with."""
    return shop_plugin.scripts().parent


class World:
    def __init__(self, folder):
        self.shop = folder
        self.root = folder / "interfaces"
        self.root.mkdir()
        self.spec = folder / CONTEXT / "spec"
        self.write(folder / "shop.toml", '[contexts]\nnotes = "notes"\ninterfaces = "interfaces"\n')
        self.write(self.spec / "index.md", INDEX)
        self.write(self.spec / "modules" / "notes.md", MODULE)
        self.write(self.spec / "vocabulary" / "notes.md", VOCABULARY)
        self.exists = True
        self.states = [
            {"kind": "filled", "shows": ["note", "note.status"], "offers": ["notes.list", "notes.remove"]},
            {"kind": "empty", "offers": ["notes.list"]},
            {"kind": "refused", "concerns": "notes.remove", "shows": ["note"]},
        ]
        self.named = {}     # what a scenario's names (s2, o1, b1) stand for
        self.run = None

    @staticmethod
    def write(path, text):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)

    def hold_more(self):
        """The domain model holds the objects and attributes of MORE too, by the words of MORE_TERMS."""
        self.write(self.spec / "modules" / "notes.md", MODULE.removesuffix("```\n") + MORE + "```\n")
        self.write(self.spec / "vocabulary" / "notes.md", VOCABULARY + MORE_TERMS)

    @property
    def file(self):
        return self.root / "surfaces" / (SURFACE + ".toml")

    def state(self, kind):
        return next(s for s in self.states if s["kind"] == kind)

    def drop(self, kind):
        self.states = [s for s in self.states if s["kind"] != kind]

    def surface(self):
        """The surface's file, as its states now say."""
        out = ['context = "%s"' % CONTEXT, 'purpose = "Shows the notes the person keeps."']
        for state in self.states:
            out += ["", "[[states]]"] + ["%s = %s" % (key, toml(value)) for key, value in state.items()]
        return "\n".join(out) + "\n"

    def check(self):
        if self.exists:
            self.write(self.file, self.surface())
        self.run = run(self.root, SURFACE)
        return self.run

    def faults(self):
        """The lines of the faults a failed check gives."""
        return [line for line in self.run.stdout.splitlines() if line.startswith("- ")]


def toml(value):
    if isinstance(value, bool):
        return str(value).lower()
    if isinstance(value, list):
        return "[%s]" % ", ".join(toml(v) for v in value)
    return '"%s"' % value


def run(root, surface, **env):
    return subprocess.run([sys.executable, str(PROGRAM), "--root", str(root), "check", "--surface", surface],
                          capture_output=True, text=True,
                          env={**os.environ, "CLAUDE_PLUGIN_ROOT": str(plugin()), **env})
