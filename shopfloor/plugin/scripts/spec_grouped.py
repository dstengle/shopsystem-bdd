"""The refusal of a specification with a capability still in requirement groups (i1769; checking r239, items r177,
batches r523): `spec check`, `work ready` and `work batch start` take only requirements with their own title, and
`shop migrate upgrade` writes a group as its requirements (upgrades.migrate_upgrade_groups, which alone rewrites the
form). A capability not in codified-2 is not this refusal's: v_p0 names it."""
import spec_read
from plumbing import layout
from plumbing.shop_refused import Refused


class Grouped(Refused):
    """The refusal of the capabilities `names`, each still in requirement groups."""

    def __init__(self, names, command):
        super().__init__("%s: still in requirement groups: {names}; run `shop migrate upgrade`, which writes each group "
                         "as its requirements; where no upgrade step is pending, or it left a capability as it is, "
                         "write each `### [g<n>] <title>` as `### [r<n>] <title>`, its line below, by hand" % command,
                         reason="capability in requirement groups", names=["capability:%s" % n for n in names])


def found(root):
    """The names of the codified capabilities of the context at `root` with a requirement group's heading, in order."""
    return [path.stem for path in sorted(layout.located(root).capabilities.glob("*.md")) if spec_read.codified(path, (spec_read.MARKER4,))
            and any(spec_read.GROUP.match(line) for _, line in spec_read.numbered(path.read_text(), "Behaviour"))]


def refuse(root, command):
    """`Grouped` raised, said by `command`, where a capability of the context at `root` is still in groups."""
    names = found(root)
    if names:
        raise Grouped(names, command)
