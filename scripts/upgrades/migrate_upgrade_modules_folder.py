"""The 0.47.0 upgrade step "the modules folder" (b931, b964, upgrades r56 and r57; decision 0155), planned after
the step "kinds":
- every tracked file of the old modules folder (spec_modules' `OLD`), its `.gitkeep` too, is moved with git to the same
  name under `spec/modules/`;
- the old folder's path is written as the new one in the prose of `spec/index.md`, with or without its last slash or as
  a relative link (in its frontmatter only where the prose holds none to write), and in the comments of the contracts
  under `spec/adapters/`, each such file named in a note;
- every other tracked file that mentions the old folder, by its path or by a relative link, is named with its lines in
  a note, unchanged, for a session to reword, but what is never edited: `.shop/` and `spec/decisions/` (records),
  `CHANGELOG.md`, `spec/capabilities/` and `features/` (a requirement and its given block) (`KEPT`), an adapter's
  `adr/` and `provider/` (`ADAPTER_KEPT`), and an adapter spec with an old modules folder of its own (`left`), which
  the 0.48.0 step migrate_upgrade_adapters writes and names; an adapter's folders are read off the context's layout
  and the adapter spec's own (`held`).
A repository with no file in the old modules folder is left alone."""
import posixpath
import re
from pathlib import Path

import model_forms
import spec_modules
from plumbing import layout
from plumbing.frontmatter import frontmatter
from plumbing.migrate_layout import tracked

from upgrades.migrate_upgrade_ids import Changes

NAME = "the modules folder"
OLD, NEW = spec_modules.OLD + "/", spec_modules.FOLDER + "/"
DEFAULT = layout.default()
KEPT = ("CHANGELOG.md",) + tuple(p.as_posix() + "/" for p in
                                 (DEFAULT.shop, DEFAULT.decisions, DEFAULT.capabilities, DEFAULT.features))
ADAPTER_KEPT = ("adr/", "provider/")     # of each folder of the adapters' folder
MENTION = re.compile(r"(?<![\w-])%s(?![\w-]|\.\w)" % re.escape(spec_modules.OLD))
OTHER = r"(?<![\w-])(?<![\w-]/)"     # no other path's end: this repository's own
OWN = re.compile(OTHER + re.escape(OLD))
BARE = re.compile(OTHER + MENTION.pattern)     # the folder's path with or without its last slash
LINK = re.compile(r"""(\]\(\s*<?|^ {0,3}\[[^\]\n]+\]:\s*<?|\b(?:href|src)=["'])([^\s<>()"'?#]+)""", re.MULTILINE)
TOML = re.compile(r'"""(?:\\.|[^\\])*?"""|\'\'\'.*?\'\'\'|"(?:\\.|[^"\\\n])*"|\'[^\'\n]*\'|(?P<comment>#[^\n]*)', re.DOTALL)


def _read(path):
    with open(path, newline="") as handle:
        return handle.read()


def relinked(folder, text):
    """`text`, of a file in `folder`, with each relative link through the old modules folder written through the new."""
    def target(m):
        if re.match(r"/|[A-Za-z][\w+.-]*:", m.group(2)):
            return m.group()
        parts = m.group(2).split("/")
        through = [part == spec_modules.OLD_NAME and posixpath.normpath(posixpath.join(folder, *parts[:n])) == spec_modules.OLD
                   for n, part in enumerate(parts, 1)]
        return m.group(1) + "/".join(spec_modules.NAME if old else part for old, part in zip(through, parts))
    return LINK.sub(target, text)


def index(text):
    """The index file's `text` with the modules folder's new path or link in its prose, or, where its prose holds
    none to write, in its frontmatter (upgrades r56)."""
    head = re.match(r"---\r?\n.*?\n---(?=\r?\n|\Z)", text, re.DOTALL)
    at = head.end() if head else 0
    front, prose = text[:at], text[at:]

    def anew(part):
        return relinked(DEFAULT.spec.as_posix(), BARE.sub(spec_modules.FOLDER, part))
    return front + anew(prose) if anew(prose) != prose else anew(front) + prose


def contract(text):
    """A contract's `text` with the modules folder's new path in its comments."""
    return TOML.sub(lambda m: OWN.sub(NEW, m.group()) if m.group("comment") else m.group(), text)


def mentions(root, rel, text=None):
    """The numbers of the lines of the file `rel` of `root` (of its `text` as rewritten) that mention the old modules
    folder, by its path or by a relative link; none of a binary file or a symbolic link."""
    path = root / rel
    if text is None:
        if path.is_symlink() or not path.is_file():
            return []
        data = path.read_bytes()
        text = "" if b"\0" in data else data.decode("utf-8", errors="replace")
    folder = posixpath.dirname(rel)
    return [n for n, line in enumerate(text.split("\n"), 1) if MENTION.search(line) or relinked(folder, line) != line]


def held(root, files):
    """(the folder `adapters/<name>/`, its own layout) of each folder of the adapters' folder of `root`'s layout that
    holds one of `files`, in the order of their names."""
    lay = layout.located(root)
    within = re.compile(re.escape(lay.relative(lay.adapters) + "/") + r"[^/]+/")
    found = sorted({m.group() for m in map(within.match, files) if m})
    return [(folder, layout.located(root / folder)) for folder in found]


def is_adapter_spec(folder, lay, files):
    """Whether the folder `folder` of layout `lay` is a tracked adapter spec: its index file one of `files`, saying
    `kind: adapter`."""
    return folder + lay.relative(lay.index) in files and lay.index.is_file() and frontmatter(
        lay.index.read_text(errors="replace"))[0].get("kind") == model_forms.ADAPTER


def left(root, files):
    """The folder `adapters/<name>/` of each adapter spec that holds one of `files` in its old modules folder, where
    its own layout puts it: the 0.48.0 step over it names its files."""
    def old(folder, lay):
        return folder + lay.relative(lay.spec / spec_modules.OLD_NAME) + "/"
    return tuple(folder for folder, lay in held(root, files)
                 if any(rel.startswith(old(folder, lay)) for rel in files) and is_adapter_spec(folder, lay, files))


def plan(root):
    root = Path(root)
    changes = Changes()
    changes.notes = []
    files = sorted(tracked(root))
    changes.moves = [(rel, NEW + rel[len(OLD):]) for rel in files if rel.startswith(OLD)]
    if not changes.moves:
        return changes
    lay = layout.located(root)
    contracts = re.compile(re.escape(lay.relative(lay.adapter_contracts)) + r"/.+\.toml")
    for rel in files:
        edit = index if rel == lay.relative(lay.index) else contract if contracts.fullmatch(rel) else None
        if edit and (root / rel).is_file() and not (root / rel).is_symlink():
            text = _read(root / rel)
            if edit(text) != text:
                changes.texts[rel] = edit(text)
                changes.notes.append("%s: %s: %s is written %s" % (NAME, rel, OLD, NEW))
    adapters = tuple(folder + kept for folder, _ in held(root, files) for kept in ADAPTER_KEPT)
    moved, kept = dict(changes.moves), KEPT + adapters + left(root, files)
    for rel in files:
        found = [] if rel.startswith(kept) else mentions(root, rel, changes.texts.get(rel))
        if found:
            changes.notes.append("%s: %s mentions %s, for a session to reword: line%s %s" % (
                NAME, moved.get(rel, rel), OLD, "s" if len(found) > 1 else "", ", ".join(map(str, found))))
    return changes
