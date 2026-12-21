"""A capability the 1.0.0 upgrade left with no `language:` read for an item that recodifies it, and the scaffold groups
(each with no requirement, its `Restates:` the 0.29 id and the old line an HTML comment) an item's group may fill
(i1665). `work line` writes no group (i1769), so only an item written before does.

Laid over a spec (`fill`), such a group's lines go into the scaffold group where it stands, after its `Restates:` line
and its comments, not at the end of `## Behaviour`; `filling` tells the group ids of an item that fill a scaffold
group, which renumbering keeps."""
import re

import spec_read
from backlog_section import capability_file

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
