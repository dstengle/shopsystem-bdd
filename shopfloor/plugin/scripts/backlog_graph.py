"""A requirement group joined to an operation's graph on an item (drafting r138, applying r73, i1260): `work line
<item> --graph <capability>#g<n> <service>.<operation>`, a live group of the capability or one of the item's own,
writes the pair (g<n>, <service>.<operation>) under the `graph: [g<n> <service>.<operation>, ...]` line of the item's
block of the capability (backlog_section), one commit of the item. Laid by `lay` into the group's `graph: <service>.
<operation>, ...` line under its heading in the capability file, after its `serves:` line (spec_read reads it, `spec
compile --operation` its members, `spec check` its declaration: v_graph_undeclared); the pairs of the item's own groups
carried to their new ids by `renumbered` (backlog_renumber), as backlog_serves' are. Whether the operation has a graph
declaration is `spec check`'s, not this command's: the declaration may come by the same item's model lines; the
readiness bar names each pair of the item whose operation has none once laid, the item's own group or a live one
(`undeclared`, batches r377, i1263). `work line <item> --remove-graph <capability>#g<n>` takes the group's pairs out
of the item, refused naming it when the item holds none (`unjoin`, drafting r142, r143, i1430); `work line --remove`
of a group's last line takes them out with the group (backlog_reword, r141)."""
import re

import backlog_serves
import spec_read
from backlog_items import Refused, commit, find, label

OPERATION = re.compile(r"^[^\s.]+\.[^\s.]+$")


def add_arguments(p):
    p.add_argument("--graph", nargs=2, metavar=("CAP#gN", "SERVICE.OPERATION"),
                   help="the requirement group `<capability>#g<n>` (a live one, or the item's own) and the operation "
                        "`<service>.<operation>` whose graph declaration holds its requirements, written into the "
                        "item's block of the capability")
    p.add_argument("--remove-graph", dest="remove_graph", metavar="CAP#gN",
                   help="the requirement group `<capability>#g<n>` whose graph line the item holds, taken out of "
                        "the item's block of the capability")


def given(args):
    return getattr(args, "graph", None) is not None or getattr(args, "remove_graph", None) is not None


def join(root, item, capability, gid, operation):
    """The pair (gid, operation) under the item's block of the capability; nothing committed. Refused, naming the
    group, when neither the capability nor the item holds it."""
    from backlog_lines import block_of
    from backlog_section import SECTION, read, render, takes
    takes(item)
    blocks = read(item, "the item %s" % item.name)
    found = next((b for b in blocks if b.capability == capability), None)
    if gid not in backlog_serves._groups(root, capability, found):
        raise Refused("work line: there is no requirement group %s#%s in the capability or in %s"
                      % (capability, gid, label(item)))
    block = block_of(blocks, capability)
    if (gid, operation) not in block.graphs:
        blocks[blocks.index(block)] = block._replace(graphs=tuple(block.graphs) + ((gid, operation),))
    item.sections[SECTION] = render(blocks)


def unjoin(root, item, capability, gid):
    """Every pair of the group `gid` out of the item's block of the capability; nothing committed. Refused, naming
    the graph line `<capability>#g<n>`, when the item holds none (drafting r143)."""
    from backlog_section import SECTION, read, render, takes
    takes(item)
    blocks = read(item, "the item %s" % item.name)
    at = next((k for k, b in enumerate(blocks) if b.capability == capability and any(p[0] == gid for p in b.graphs)),
              None)
    if at is None:
        ident = "%s#%s" % (capability, gid)
        raise Refused("work line: %s holds no graph line of %s" % (label(item), ident),
                      reason="graph line not in the item", names=["graph line:%s" % ident])
    blocks[at] = blocks[at]._replace(graphs=tuple(p for p in blocks[at].graphs if p[0] != gid))
    item.sections[SECTION] = render(blocks)


def _removed(args):
    """`work line <item> --remove-graph <capability>#g<n>` (drafting r142, i1430): one commit of the item."""
    m = backlog_serves.GROUP.match(args.remove_graph)
    if not m:
        raise Refused("work line: --remove-graph: %r is not a requirement group <capability>#g<n>" % args.remove_graph)
    if args.graph is not None or args.text is not None or args.into is not None:
        raise Refused("work line: --remove-graph takes a requirement group, with no other piece")
    item = find(args.root, args.name)
    capability, gid = m.group("cap"), m.group("g")
    unjoin(args.root, item, capability, gid)
    commit(args.root, item, "work line: %s removes the graph line of %s#%s" % (label(item), capability, gid))
    print("%s: the graph line of %s#%s removed" % (label(item), capability, gid))
    return 0


def cmd(args):
    """`work line <item> --graph <capability>#g<n> <service>.<operation>`: one commit of the item; what it printed."""
    if getattr(args, "remove_graph", None) is not None:
        return _removed(args)
    group, operation = args.graph
    m = backlog_serves.GROUP.match(group)
    if not m:
        raise Refused("work line: --graph: %r is not a requirement group <capability>#g<n>" % group)
    if not OPERATION.match(operation):
        raise Refused("work line: --graph: %r is not an operation <service>.<operation>" % operation)
    if args.text is not None or args.into is not None:
        raise Refused("work line: --graph takes a requirement group and an operation, with no requirement line")
    item = find(args.root, args.name)
    capability, gid = m.group("cap"), m.group("g")
    join(args.root, item, capability, gid, operation)
    commit(args.root, item, "work line: %s %s#%s joins %s" % (label(item), capability, gid, operation))
    print("%s: %s#%s joins %s" % (label(item), capability, gid, operation))
    return 0


def undeclared(blocks, violations, labels, mine):
    """The readiness bar's reason of each v_graph_undeclared among `violations` ((code, args)) of a pair the item's
    blocks write, naming its group and its operation; a group of `mine`, the item's own, named by the bar already."""
    pairs = {("%s#%s" % (b.capability, gid), operation) for b in blocks for gid, operation in b.graphs}
    rule = "v_graph_undeclared"
    return ["%s: %s %s: with %s" % (group, rule, labels.get(rule, ""), operation)
            for name, args in sorted(violations) if name == rule and len(args) == 2
            for group, operation in [(args[0].rsplit("/", 1)[-1], args[1])]
            if (group, operation) in pairs and group not in mine]


def renumbered(block, pairs):
    """The block's pairs, each of the item's own groups under the id `pairs` moved it to."""
    return backlog_serves.renumbered(block._replace(serves=block.graphs), pairs)


def lay(text, graphs):
    """`text`, a capability file's, with each pair's operation on its group's `graph:` line, made under its heading
    after its `serves:` line."""
    for gid, operation in graphs:
        at = backlog_serves._heading(text, gid)
        rest = text[at + 1:]
        line = rest.split("\n", 1)[0]
        if line.startswith(spec_read.SERVES):
            at += len(line) + 1
            rest = text[at + 1:]
            line = rest.split("\n", 1)[0]
        if line.startswith(spec_read.GRAPH):
            held = [t.strip() for t in line[len(spec_read.GRAPH):].split(",") if t.strip()]
            new = line if operation in held else "%s %s" % (spec_read.GRAPH, ", ".join(held + [operation]))
            text = text[:at + 1] + new + rest[len(line):]
        else:
            text = text[:at] + "\n%s %s" % (spec_read.GRAPH, operation) + text[at:]
    return text
