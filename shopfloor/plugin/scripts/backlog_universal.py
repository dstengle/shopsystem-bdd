"""`work line --recodify universal` and `work line --universal --retires universal#U<n>` (capability readiness, b220):
spec/universal.md switched to the new language on an item, and a new universal condition that replaces a live one
(design-decision/requirements-retired-never-edited), each written into the item's `### universal` block
(backlog_section): its `language: codified-2` line, and the old U id under its `retired:` line.

Laid over a spec (`lay`), spec/universal.md's frontmatter says `language: codified-2`, and each retired condition is
taken out of its `## Behaviour` and its id put into its `retired:`."""
import re
from pathlib import Path

import backlog_recodify
import backlog_retires
import spec_read
from backlog_items import Refused, label
from backlog_section import SECTION, UNIVERSAL, read, render, takes
from plumbing import layout

IDENT = re.compile(r"^universal#(U[1-9]\d*)$")


def rel(root):
    """The path of the universal conditions of `root`, as text from its context folder (b1043)."""
    lay = layout.of(root)
    return lay.relative(lay.universal)


def _line(uid):
    """A universal condition `- [U<n>] ...` with its continuation lines, and the line break after it."""
    return r"(?m)^- \[%s\] .*(?:\n  .*)*(?:\n|\Z)" % re.escape(uid)


def check_recodify(root, item):
    """Refused unless the item takes lines, spec/universal.md is there in the old language, and the item does not
    switch it already."""
    takes(item)
    path = Path(root) / rel(root)
    if not path.is_file():
        raise Refused("work line: there is no %s to recodify" % rel(root))
    if not spec_read.codified(path, (backlog_recodify.OLD,)):
        raise Refused("work line: %s does not say `language: %s`" % (rel(root), backlog_recodify.OLD))
    if read(item, "the item %s" % item.name).universal_language:
        raise Refused("work line: %s recodifies %s already" % (label(item), UNIVERSAL))


def with_language(item):
    """The item's universal block given the marker; nothing is committed."""
    blocks = read(item, "the item %s" % item.name)
    blocks.universal_language = backlog_recodify.MARKER
    item.sections[SECTION] = render(blocks)


def check_retires(root, item, ident):
    """The U<n> of `universal#U<n>`, the live universal condition the item's new one retires; refused, naming it, when
    spec/universal.md holds no live condition of that id, or the item retires it already."""
    takes(item)
    found = IDENT.match(ident or "")
    if not found:
        raise Refused("work line: --retires with --universal takes `universal#U<n>`, not %s" % ident)
    uid = found.group(1)
    held = spec_read.read_universal(root)
    if uid not in {u.id for u in held.conditions}:
        raise Refused("work line: %s is nonexistent: %s holds no live universal condition %s" % (ident, rel(root), uid))
    if uid in read(item, "the item %s" % item.name).universal_retired:
        raise Refused("work line: %s retires %s already" % (label(item), ident))
    return uid


def lay(into, blocks, files):
    """The universal block's marker and retired conditions laid onto the universal conditions of `into`; its path added to
    `files` when it changed."""
    if not (blocks.universal_language or blocks.universal_retired):
        return
    name = rel(into)
    path = Path(into) / name
    if not path.is_file():
        return
    text = was = path.read_text()
    for uid in blocks.universal_retired:
        found = re.search(_line(uid), text)
        if found is None:
            raise Refused("universal#%s is nonexistent: %s holds no live universal condition %s" % (uid, name, uid))
        text = text[:found.start()] + text[found.end():]
    text = backlog_retires._listed(text, blocks.universal_retired)
    text = backlog_recodify.lay(text) if blocks.universal_language else text
    _write(path, name, text, was, files)


def _write(path, name, text, was, files):
    if text != was:
        path.write_text(text)
        if name not in files:
            files.append(name)
