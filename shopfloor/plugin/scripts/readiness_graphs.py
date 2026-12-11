"""A group of an item that acts in an operation's graph and joins no graph (items r131, r132, i1426): the readiness
bar refuses an item whose group, laid on its copy, has no `graph:` line while a line of it replies to an operation a
member requirement of a graph declaration requests (a routing decision of that graph, r131), or completes, returns,
refuses or fails the request of an operation that has a graph declaration (an exit of that graph, r132), naming the
group and the graph declaration (`graph <service>.<operation>`) and `work line --graph`, which joins it (`unjoined`)."""
import backlog_lines
import domain_model
import spec_graph
import spec_read


def unjoined(copy, blocks):
    """A reason for each group of the item that joins no operation and acts on a node of a declared graph."""
    model = domain_model.load(copy)
    if not model.graphs:
        return []
    requested = {}      # {operation a member requests: [graph operation]}
    for operation in model.graphs:
        for line in spec_graph.lines(copy, held=spec_graph.members(copy, operation)):
            for op in line.requests:
                requested.setdefault(op, []).append(operation)
    reasons = []
    for block in blocks:
        path = backlog_lines.capability_file(copy, block.capability)
        if not block.groups or not path.is_file():
            continue
        laid = {g.id: g for g in spec_read.capability(path).groups}
        for group in block.groups:
            found = laid.get(group.id)
            if found is None or found.graphs:
                continue
            ids = {"%s#%s" % (block.capability, q.id) for q in found.requirements}
            graphs = []
            for line in spec_graph.lines(copy, held=ids):
                graphs += requested.get(line.replied, []) if line.replied else []
                graphs += [op for op, _ in line.reaches if op in model.graphs]
            for operation in dict.fromkeys(graphs):
                gid = "%s#%s" % (block.capability, group.id)
                reasons.append("%s: the requirement group joins no graph, yet its lines act in the graph declaration "
                               "graph %s: join the group to %s with `shop work line --graph`"
                               % (gid, operation, operation))
    return reasons
