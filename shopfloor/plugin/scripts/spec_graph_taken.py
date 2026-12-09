"""A graph's shared referents and the operation that takes them (graphs r63, i1318): a member line's shared referent,
a referent of its While box that its trigger names too, is bound to the thing the request of the graph's operation
names, so a graph compiled for an operation that takes no parameter of its kind is refused, naming the requirement
and the shared referent's kind (`untaken`). spec_graph's compile with an operation asks it, and so does
spec_program's, which binds each transition's shared referents (`binds`)."""
import spec_program_flow
from plumbing.shop_refused import Refused
from spec_lf_core import Box

UNTAKEN = "shared referent the operation does not take"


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


def untaken(model, operation, shared):
    """Refused naming each requirement and its shared referent's kind that the operation does not take: the request
    of the operation names the thing each shared referent is bound to. `shared` is {requirement id: binds(line)}."""
    names = []
    for ident, refs in shared.items():
        for kind in dict.fromkeys(r["kind"] for r in refs):
            if not takes(model, operation, kind):
                names += [n for n in (ident, kind) if n not in names]
    if names:
        raise Refused("%s: %s" % (UNTAKEN, ", ".join(names)), reason=UNTAKEN, names=names)
