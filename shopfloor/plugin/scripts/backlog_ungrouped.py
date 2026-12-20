"""A requirement with its own title, in no group, on an item (drafting r155-r164, i1760): in the item's block of a
capability, as spec_read_ungrouped reads it in a capability file, one heading level down,

    #### [r<n>] <title>
    <its line>

and its given block, read and kept as a group of one whose id is the requirement's. `work line` writes a line so when
no group has a requirement of the capability, in spec/ or in the item's block (`stands`), so no capability holds both
forms: its `--group` is the requirement's title. A line that retires such a requirement keeps the title, when no
`--group` gives another, the jobs and the given block of the one it retires (`open_for`)."""
import spec_read
from spec_read_ungrouped import alone


def stands(cap, block):
    """Whether a line drafted into the capability `cap`, the item's block of it `block`, stands in no group."""
    return all(alone(g) for g in list(cap.groups) + list(block.groups))


def takes_line(blocks, line):
    """`line` written as the line of the requirement whose own heading was read last, when it has none yet."""
    group = blocks[-1].groups[-1] if blocks and blocks[-1].groups else None
    if group is None or not alone(group) or group.requirements or line.startswith("#"):
        return False
    group.requirements.append((group.id, line.strip()))
    return True


def _retired(root, ident):
    """The live requirement `<capability>#r<n>` that no group has, as spec_read reads it, or None."""
    from backlog_section import capability_file
    capability, rid = ident.split("#")
    return next((g for g in spec_read.capability(capability_file(root, capability)).groups if g.id == rid), None)


def _given(group):
    """The lines of a given block spec_read read, as backlog_section keeps them."""
    return tuple(x for step, data in group.given for x in (step, *("  " + d for d in (data.lines if data else ()))))


def _unused(title, block):
    """`title`, the item's, numbered when a requirement of the block has it: each requirement's title is its own."""
    held, n, found = {g.title for g in block.groups}, 1, title
    while found in held:
        n += 1
        found = "%s (%d)" % (title, n)
    return found


def open_for(root, blocks, block, rid, title, default, retires=None):
    """The requirement `rid` opened in the item's `block` of the capability, one of `blocks`, its line not written yet:
    its title `title`, else that of the requirement `retires` (`<capability>#r<n>`) whose jobs and given block it
    keeps, else the item's, `default`. The group of one."""
    from backlog_section import Group
    old = _retired(root, retires) if retires else None
    group = Group(rid, title or (old.title if old else _unused(default, block)), [], _given(old) if old else ())
    block.groups.append(group)
    if old is not None and old.serves:
        blocks[blocks.index(block)] = block._replace(serves=tuple(block.serves) + tuple((rid, j) for j in old.serves))
    return group
