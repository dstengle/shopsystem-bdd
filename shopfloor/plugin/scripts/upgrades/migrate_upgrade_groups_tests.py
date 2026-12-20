"""The test modules of the 0.85.0 upgrade step "requirement groups" (i1771, upgrades r82, r83, r85, r86): once the
step writes each group of a capability as its requirement, a feature generated again tags each scenario with its
requirement's id alone, so each group id a test module names, a quoted key `"g<n>"` and a tag `@g<n>`, is written as
the id of the group's one requirement.

A Python file under the context's tests folder binds a capability's feature when its name is the capability's handler
files' (`<capability>_handlers*.py`, a hyphen written `_`) or its text names the feature (`<capability>.feature`). A
group id of a capability left in groups is kept (r85). A group id that no capability the module binds has is named, the
module and the id, for a session to reword, and the module is left as it is (r83); one whose group has several
requirements is named and kept, the module's other group ids written as their requirements' (r86)."""
import re

from plumbing import layout

HELD = re.compile(r"""(?<=["'])g[1-9]\d*(?=["'])|(?<=@)g[1-9]\d*\b""")
HEADING = re.compile(r"^### \[(g[1-9]\d*)\] ", re.MULTILINE)
UNMAPPED = "no group of a capability it binds has it"


def binds(path, text, name):
    """True when the module at `path`, of `text`, binds the feature of the capability `name`."""
    return (path.name.startswith(name.replace("-", "_") + "_handlers")
            or re.search(r"(?<![\w-])%s\.feature\b" % re.escape(name), text) is not None)


def groups(root, left):
    """{capability left in groups: its group ids}."""
    lay = layout.located(root)
    return {name: set(HEADING.findall(lay.capability(name).read_text())) for name in left}


def mapped(gid, bound, live, kept):
    """(the requirement id `gid` becomes, or None when it is kept, or why it cannot be)."""
    if any(gid in kept.get(name, ()) for name in bound):
        return None, None
    found = {tuple(live[name][gid]) for name in bound if gid in live.get(name, {})}
    if not found:
        return None, UNMAPPED
    if len(found) > 1 or len(next(iter(found))) != 1:
        return None, "its group has no one requirement"
    return next(iter(found))[0], None


def noted(name, rel, why, whole):
    """The note of the group ids `why` names of the module `rel`, left whole or kept in it."""
    return "%s: %s %s the group id%s %s: reword %s" % (
        name, rel, "is left as it is: it holds" if whole else "keeps", "s" if len(why) > 1 else "", ", ".join(why),
        "them" if len(why) > 1 else "it")


def rewritten(root, live, left, name):
    """({path from the context folder: new text} of the test modules, [the note of each group id left]): `live`,
    {capability: {group id: its requirements' ids}}; `left`, the capabilities left in groups, for any cause (r85);
    `name`, the step's, each note's head."""
    lay, kept, texts, notes = layout.located(root), groups(root, left), {}, []
    capabilities = set(live) | set(left)
    for path in sorted(lay.tests.rglob("*.py")) if lay.tests.is_dir() else []:
        text = path.read_text()
        held = sorted(set(HELD.findall(text)), key=lambda g: int(g[1:]))
        if not held:
            continue
        bound = [c for c in sorted(capabilities) if binds(path, text, c)]
        ids, why = {}, []
        for gid in held:
            ids[gid], reason = mapped(gid, bound, live, kept)
            if reason:
                why.append((reason, "%s (%s)" % (gid, reason)))
        rel = lay.relative(path)
        whole = [said for reason, said in why if reason == UNMAPPED]
        if whole:
            notes.append(noted(name, rel, whole, True))
            continue
        if why:
            notes.append(noted(name, rel, [said for _, said in why], False))
        new = HELD.sub(lambda m, ids=ids: ids[m.group(0)] or m.group(0), text)
        if new != text:
            texts[rel] = new
    return texts, notes
