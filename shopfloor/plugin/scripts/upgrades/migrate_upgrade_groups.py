"""The 0.85.0 upgrade step "requirement groups" (i1542, upgrades r71-r77): each group `### [g<n>] <title>` of a
codified capability, an adapter spec's too, written as its requirement under its own heading, the form
spec_read_ungrouped reads:

    ### [r<n>] <the group's title>
    <its line>
    Relied on by: ..., Restates: ..., serves: ..., graph: ...   (each a line, where the group has it)

and the group's given block. A group of several requirements gives each of them its lines and its given block, the
title of each after the first numbered (`<title> (2)`). The same is done, one heading level down, in each item's block
of a capability, and a group id its `serves:` and `graph:` lines name becomes the ids of the group's requirements: the
item's own group's, else the capability's. The group tags `@g<n>` go from the capability's feature with the groups, so
`spec check` finds no tag of a group that is gone.

A comment holding a 0.29 line (the 0.30.0 step's scaffold) is dropped, `spec/restated.json` holding the line. A
capability with a group that has no requirement, or text the new form has no place for, is left whole with the items'
blocks of it, and named: no file mixes the two forms. One with no group is unchanged, so the step can run again."""
import re
from collections import namedtuple
from pathlib import Path

import spec_read
from plumbing import layout

from upgrades.migrate_upgrade_adapters import folders
from upgrades.migrate_upgrade_ids import Changes

NAME = "requirement groups"
WHAT = ("write each requirement group of a capability, and of an item's block of one, as its requirement under its own "
        "heading, with the group's title, serves and graph lines and given block, and name each capability left as it is")
GROUP = re.compile(r"\[(g[1-9]\d*)\] (\S.*)$")
COMMENT = re.compile(r"(?ms)^<!-- \S*r[1-9]\d*@0\.29: .*?-->[ \t]*(?:\n|\Z)")
KEPT = ("Restates:", spec_read.SERVES, spec_read.GRAPH)     # a group's own lines, each of its requirements'
RELIED = "Relied on by:"
BLOCK = re.compile(r"^### (\S+)$")
PAIRS = re.compile(r"^(serves|graph): \[(.*)\]$")
Requirement = namedtuple("Requirement", "id words relied")


class Left(Exception):
    """Why a capability, or an item's block of one, is left in groups."""


def sections(lines, level):
    """`lines` cut before each heading of `level` that no given block holds: the text before the first, then each."""
    out, fenced = [[]], False
    for line in lines:
        if fenced:
            fenced = line.strip() != "```"
        elif line.strip() == "```given":
            fenced = True
        elif line.startswith(level + " "):
            out.append([])
        out[-1].append(line)
    return out


def written(section, level):
    """(the group's id, its requirements' ids, its requirements' lines) of one group's lines."""
    gid, title = GROUP.match(section[0][len(level) + 1:]).groups()
    found, own, given, fenced = [], [], [], False
    for line in COMMENT.sub("", "\n".join(section[1:])).split("\n"):
        requirement = spec_read.REQ.match(line)
        if fenced or line.strip() == "```given":
            fenced = not fenced or line.strip() != "```"
            given.append(line)
        elif requirement:
            found.append(Requirement(requirement.group(1), [requirement.group(2).strip()], []))
        elif line.startswith(KEPT):
            own.append(line)
        elif line.startswith(RELIED) and found:
            found[-1].relied.append(line)
        elif line.startswith("  ") and line.strip() and found:
            found[-1].words.append(line.strip())
        elif line.strip():
            raise Left("the group %s holds a line its requirement has no place for: %s" % (gid, line))
    if fenced:
        raise Left("the given block of the group %s is not closed" % gid)
    if not found:
        raise Left("the group %s has no requirement" % gid)
    own.sort(key=lambda line: next(n for n, head in enumerate(KEPT) if line.startswith(head)))
    out = []
    for n, r in enumerate(found, 1):
        out += ["%s [%s] %s" % (level, r.id, title if n == 1 else "%s (%d)" % (title, n)), " ".join(r.words)]
        out += r.relied + own + ([""] + given if given else []) + [""]
    return gid, [r.id for r in found], out


def ungrouped(lines, level):
    """(`lines` with each group written as its requirements, {group id: its requirements' ids}); `Left` when one
    cannot be."""
    first, *rest = sections(lines, level)
    out, ids = list(first), {}
    for section in rest:
        if GROUP.match(section[0][len(level) + 1:]):
            gid, ids[gid], section = written(section, level)
        out += section
    return out, ids


def within(text, title):
    """(the lines before the `## <title>` section's text, that text's lines, the lines after it)."""
    lines = text.split("\n")
    numbers = [n for n, _ in spec_read.numbered(text, title)]
    if not numbers:
        return lines, [], []
    return lines[:numbers[0] - 1], lines[numbers[0] - 1:numbers[-1]], lines[numbers[-1]:]


def joined(before, lines, after):
    """The file's text again, the blank lines at the section's end as many as a section has: one, or the file's end."""
    while lines and not lines[-1].strip():
        lines.pop()
    return "\n".join(before + lines + ([""] + after if any(x.strip() for x in after) else [""]))


def capability(text):
    """(a capability file's text with no group, {group id: its requirements' ids})."""
    before, lines, after = within(text, "Behaviour")
    new, ids = ungrouped(lines, "###")
    return (joined(before, new, after), ids) if ids else (text, {})


def untagged(text, ids):
    """A feature's text with the tag of each group of `ids` gone from its scenarios' tags."""
    return re.sub(r"(?m)^( *)@(g[1-9]\d*) (?=@r)", lambda m: m.group(1) if m.group(2) in ids else m.group(0), text)


def pairs(line, ids):
    """A `serves:` or `graph:` line of an item's block, each group `ids` knows under its requirements' ids."""
    found = PAIRS.match(line)
    if not found:
        return line
    out = []
    for pair in found.group(2).split(", "):
        gid, _, named = pair.partition(" ")
        out += ["%s %s" % (ident, named) for ident in ids.get(gid, [gid])]
    return "%s: [%s]" % (found.group(1), ", ".join(dict.fromkeys(out)))


def item(text, live, left):
    """(an item's text with no group in its blocks, why each block is left in groups): `live`, {capability: {group id:
    its requirements' ids}}, the capabilities' own groups; `left`, the capabilities left in groups."""
    before, lines, after = within(text, "Requirements")
    out, reasons = [], []
    for block in sections(lines, "###"):
        name = BLOCK.match(block[0]) if block else None
        if name and name.group(1) not in left:
            try:
                new, own = ungrouped(block, "####")
                first, *rest = sections(new, "####")
                ids = {**live.get(name.group(1), {}), **own}
                block = [pairs(line, ids) for line in first] + [line for section in rest for line in section]
            except Left as why:
                reasons.append("%s: %s" % (name.group(1), why))
        out += block
    return (joined(before, out, after) if out != lines else text), reasons


def plan(root):
    root, changes, live, left = Path(root), Changes(), {}, set()
    changes.notes = []
    for folder in ("", *folders(root)):
        for path in sorted(layout.located(root / folder).capabilities.glob("*.md")):
            rel = path.relative_to(root).as_posix()
            if not spec_read.codified(path):
                continue
            text = path.read_text()
            try:
                new, ids = capability(text)
            except Left as why:
                changes.notes.append("%s: %s is left in groups: %s" % (NAME, rel, why))
                left |= set() if folder else {path.stem}
                continue
            if not folder:
                live[path.stem] = ids
            if new == text:
                continue
            changes.texts[rel] = new
            feature = layout.located(root / folder).feature(path.stem)
            if feature.is_file():
                changes.texts[feature.relative_to(root).as_posix()] = untagged(feature.read_text(), ids)
    if changes.texts:
        changes.notes.append("%s: run shop features generate: a feature's scenarios have no group tag now, and come in "
                             "the order of their requirements' ids" % NAME)
    lay = layout.located(root)
    for path in sorted(lay.backlog.glob("*.md")):
        text = path.read_text()
        new, reasons = item(text, live, left)
        rel = path.relative_to(root).as_posix()
        changes.notes += ["%s: %s is left in groups: %s" % (NAME, rel, why) for why in reasons]
        if new != text:
            changes.texts[rel] = new
    return changes
