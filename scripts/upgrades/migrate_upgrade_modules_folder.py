"""The 0.47.0 upgrade step "the modules folder" (b931, b964, upgrades r56 and r57; decision 0155), planned after the step "kinds":
- every tracked file of the old modules folder (spec_modules' `OLD`), its `.gitkeep` too, is moved with git to the same
  name under `spec/modules/`;
- the old folder's path is written as the new one in the prose of `spec/index.md`, with or without its last slash (in
  its frontmatter only where the prose holds none to write), and in the comments of the contracts under
  `spec/adapters/`, each such file named in a note;
- every other tracked file that mentions the old folder is named with its lines in a note, unchanged, for a session to
  reword, but what is never edited: `.shop/` and `spec/decisions/` (records), `CHANGELOG.md`, `spec/capabilities/` and
  `features/` (a requirement and its given block) (`KEPT`).
A repository with no file in the old modules folder is left alone."""
import re
from pathlib import Path

import spec_modules
from plumbing.migrate_layout import tracked

from upgrades.migrate_upgrade_ids import Changes

NAME = "the modules folder"
OLD, NEW = spec_modules.OLD + "/", spec_modules.FOLDER + "/"
KEPT = (".shop/", "spec/decisions/", "CHANGELOG.md", "spec/capabilities/", "features/")
MENTION = re.compile(r"(?<![\w-])%s(?![\w-]|\.\w)" % re.escape(spec_modules.OLD))
OTHER = r"(?<![\w-])(?<![\w-]/)"     # no other path's end: this repository's own
OWN = re.compile(OTHER + re.escape(OLD))
BARE = re.compile(OTHER + MENTION.pattern)     # the folder's path with or without its last slash
TOML = re.compile(r'"""(?:\\.|[^\\])*?"""|\'\'\'.*?\'\'\'|"(?:\\.|[^"\\\n])*"|\'[^\'\n]*\'|(?P<comment>#[^\n]*)', re.DOTALL)


def _read(path):
    with open(path, newline="") as handle:
        return handle.read()


def index(text):
    """The index file's `text` with the modules folder's new path in its prose, or, where its prose holds no path to
    write, in its frontmatter (upgrades r56)."""
    head = re.match(r"---\r?\n.*?\n---(?=\r?\n|\Z)", text, re.DOTALL)
    at = head.end() if head else 0
    front, prose = text[:at], text[at:]
    written = BARE.sub(spec_modules.FOLDER, prose)
    return front + written if written != prose else BARE.sub(spec_modules.FOLDER, front) + prose


def contract(text):
    """A contract's `text` with the modules folder's new path in its comments."""
    return TOML.sub(lambda m: OWN.sub(NEW, m.group()) if m.group("comment") else m.group(), text)


def mentions(path, text=None):
    """The numbers of the lines of the file at `path` (of its `text` as rewritten) that mention the old modules folder;
    none of a binary file or a link."""
    if text is None:
        if path.is_symlink() or not path.is_file():
            return []
        data = path.read_bytes()
        text = "" if b"\0" in data else data.decode("utf-8", errors="replace")
    return [n for n, line in enumerate(text.split("\n"), 1) if MENTION.search(line)]


def plan(root):
    root = Path(root)
    changes = Changes()
    changes.notes = []
    files = sorted(tracked(root))
    changes.moves = [(rel, NEW + rel[len(OLD):]) for rel in files if rel.startswith(OLD)]
    if not changes.moves:
        return changes
    for rel in files:
        edit = index if rel == "spec/index.md" else contract if re.fullmatch(r"spec/adapters/.+\.toml", rel) else None
        if edit and (root / rel).is_file() and not (root / rel).is_symlink():
            text = _read(root / rel)
            if edit(text) != text:
                changes.texts[rel] = edit(text)
                changes.notes.append("%s: %s: %s is written %s" % (NAME, rel, OLD, NEW))
    moved = dict(changes.moves)
    for rel in files:
        found = [] if rel.startswith(KEPT) else mentions(root / rel, changes.texts.get(rel))
        if found:
            changes.notes.append("%s: %s mentions %s, for a session to reword: line%s %s" % (
                NAME, moved.get(rel, rel), OLD, "s" if len(found) > 1 else "", ", ".join(map(str, found))))
    return changes
