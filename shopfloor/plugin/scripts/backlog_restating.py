"""`work line --retires <cap>#r<n>@0.29 <line>` (i1665, drafting r148): a line drafted with the 0.29 id that a group of
the capability restates, a group with no requirement yet (a scaffold group of the 1.0.0 upgrade, its `Restates:` the
id and the old line an HTML comment), goes into that group. The item's block for the capability holds a group of the
scaffold group's id and title with the line; no id goes under the block's `retired:`, the 0.29 id being no live
requirement.

Laid over a spec (`fill`), such a group's lines go into the scaffold group where it stands, after its `Restates:` line
and its comments, not at the end of `## Behaviour`; `filling` tells the group ids of an item that fill a scaffold
group, which renumbering keeps."""
import re

import spec_read
from backlog_section import capability_file

OLD = re.compile(r"^([a-z0-9]+(?:-[a-z0-9]+)*)#r([1-9]\d*)@0\.29$")
GROUP = r"(?ms)^### \[%s\] [^\n]*\n.*?(?=^### |^## |\Z)"


def recodifies(blocks, capability):
    """Whether the item's `blocks` recodify `capability` (its block says `language:`)."""
    return any(b.capability == capability and b.language for b in blocks)


def read(root, capability, blocks=()):
    """The capability as spec/ holds it; its file read as codified when it has no `language:` and the item's
    `blocks` recodify it (i1665), refused otherwise as backlog_section's `capability_file` refuses."""
    bare = recodifies(blocks, capability)
    return spec_read.capability(capability_file(root, capability, bare), (*spec_read.MARKERS, "") if bare else
                                spec_read.MARKERS)


def restating(root, ident, blocks=()):
    """(capability, its group with no requirement that restates the 0.29 id) of `<cap>#r<n>@0.29`, or None when
    `ident` is no 0.29 id or no such group restates it."""
    found = OLD.match(ident or "")
    if not found:
        return None
    capability, n = found.group(1), int(found.group(2))
    cap = read(root, capability, blocks)
    group = next((g for g in cap.groups if not g.requirements and (capability, n) in g.restates), None)
    return None if group is None else (capability, group)


def filling(cap):
    """The ids of the capability's groups that hold no requirement: an item's group of one of them fills it."""
    return {g.id for g in cap.groups if not g.requirements}


def fill(text, groups):
    """The capability file's text with each of `groups` (backlog_section's Group) whose id is a group of it with no
    requirement written into that group, after its last line; the groups left (one with a given block or `Relied on
    by:` lines too), to be laid at the end."""
    left = []
    for group in groups:
        chunk = re.search(GROUP % re.escape(group.id), text)
        if chunk is None or group.given or group.relied or re.search(r"(?m)^- \[r[1-9]\d*\] ", chunk.group(0)):
            left.append(group)
            continue
        body = chunk.group(0).rstrip("\n")
        lines = "\n".join("- [%s] %s" % (rid, line) for rid, line in group.requirements)
        text = text[:chunk.start()] + body + "\n" + lines + "\n\n" + text[chunk.end():].lstrip("\n")
    return text, left
