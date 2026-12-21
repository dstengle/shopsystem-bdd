"""A requirement of an item that acts in an operation's graph and joins no graph (items r182, r183, i1426): the
readiness bar refuses an item whose requirement, laid on its copy, has no `graph:` line while it replies to an
operation a member requirement of a graph declaration requests (a routing decision of that graph, r182), or completes,
returns, refuses or fails the request of an operation that has a graph declaration (an exit of that graph, r183),
naming the requirement, the member whose request it replies to, the graph declaration (`graph <service>.<operation>`)
and `work line --graph`, which joins it (`unjoined`)."""
import backlog_lines
import domain_model
import spec_graph
import spec_read


def unjoined(copy, blocks):
    """A reason for each requirement of the item that joins no operation and acts on a node of a declared graph."""
    model = domain_model.load(copy)
    if not model.graphs:
        return []
    requested = {}      # {operation a member requests: [(graph operation, the member)]}
    for operation in model.graphs:
        for line in spec_graph.lines(copy, held=spec_graph.members(copy, operation)):
            for op in line.requests:
                requested.setdefault(op, []).append((operation, line.ident))
    reasons = []
    for block in blocks:
        path = backlog_lines.capability_file(copy, block.capability)
        if not block.groups or not path.is_file():
            continue
        free = {"%s#%s" % (block.capability, r.id) for g in spec_read.capability(path).groups if not g.graphs
                for r in g.requirements}
        for ident in ("%s#%s" % (block.capability, r.id) for r in block.groups):
            if ident not in free:
                continue
            graphs = {}      # {graph operation: [a member requirement whose request the line replies to]}
            for line in spec_graph.lines(copy, held={ident}):
                for operation, member in requested.get(line.replied, []) if line.replied else []:
                    graphs.setdefault(operation, []).append(member)
                for operation in (op for op, _ in line.reaches if op in model.graphs):
                    graphs.setdefault(operation, [])
            for operation, asked in graphs.items():
                reasons.append("%s: the requirement joins no graph, yet its line acts in the graph declaration graph %s%s: "
                               "join the requirement to %s with `shop work line --graph`" % (
                                   ident, operation, " (it replies to the request of %s)" % ", ".join(asked)
                                   if asked else "", operation))
    return reasons
