"""A graph's shared referents and the operation that takes them (graphs r64, i1332): a member line's shared referent,
a referent of its While box that its trigger names too (`binds`), is bound to the thing the request of the graph's
operation names when the operation takes a parameter of its kind (`takes`); one of a kind the operation does not
take, its transition inherits from the node it leaves (`inherits`), as batches r289's task in a run of batches.run,
which takes the batch. spec_graph's compile with an operation asks it, and so does spec_program's."""
import spec_program_flow
from spec_lf_core import Box


def items(box):
    """Each atom of the box, its nested boxes and its scope walked."""
    for x in box.body:
        yield from items(x) if isinstance(x, Box) else [x]
    if box.scope is not None:
        yield from items(box.scope)


def binds(line):
    """The shared referents of the line: each referent of its While box that its trigger names too, {ref, kind} in
    the box's order. The program binds each to the object the run's request names, never to any of its kind."""
    if line.condition is None or line.when is None:
        return []
    named = {r.name for a in items(line.when) for r in spec_program_flow.refs(a.args)}
    return [{"ref": r.name, "kind": r.kind} for r in line.condition.refs if r.name in named]


def takes(model, operation, kind):
    """Whether the operation has a parameter of the kind `kind` (or of a kind it is a kind of), so that a request of
    it names a thing of that kind."""
    service, _, name = operation.rpartition(".")
    op = model.services[service].operation(name) if service in model.services else None
    kinds, k = set(), kind
    while k and k not in kinds:
        kinds.add(k)
        k = getattr(model.objects.get(k), "kind_of", "")
    return bool(op) and any(p.type == "object" and set(p.targets) & kinds for p in op.parameters)


def inherits(model, operation, line):
    """The shared referents of the line of a kind the operation does not take (graphs r64): a request of the
    operation names no thing of that kind, so the line's transition inherits each from the node it leaves, the
    graph runner binding it to the read object the node run of that node took (graph-runner r14, r15)."""
    return [r for r in binds(line) if not takes(model, operation, r["kind"])]
