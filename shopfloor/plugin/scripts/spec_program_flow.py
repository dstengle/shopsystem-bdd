"""What a langgraph program's transition passes to the node it reaches (graphs r52, r53, i1286): its fan-out and its
forwarded referents, read from its line's logical form (spec_graph's `Line`), never from the line's words.

- A fan-out (`fan_outs`, r52): a response's request of the operation the transition reaches whose object is the
  referent of an `every` box (fan-out-request, i1231: `every [x: K] ... scope request(e, O, object: x)`), held as
  {ref, kind, logic}: the box's referent, its kind and the box as data, so the program runs the node once for each
  object of the kind its read bindings return that the box's body holds of (spec_program_runtime's `fanned`).
- A forwarded referent (`forwards`, r53): a referent the line's trigger names that its response's request of that
  operation names too, the task of "When the implementers service completes the request to build a task, the driver
  shall finish the task", held as {ref, kind}; the program runs the node it reaches with the object the node run the
  transition leaves took (spec_program_runtime's `router`). A constant, a code or an indexical is no referent passed on.

A node's parameters (`parameters`): each parameter of its operation as the CLI adapter contract spells it, with the
kind of thing it names or the attribute it is named after, so a node run takes its arguments from its read object."""
from spec_lf_core import Atom, Box, Ref

UNPASSED = ("constant", "parameter", "indexical")


def refs(x):
    """Each referent of a logical form's argument, its lists walked."""
    if isinstance(x, Ref):
        yield x
    elif isinstance(x, (list, tuple)):
        for y in x:
            yield from refs(y)


def _items(items):
    for x in items:
        if isinstance(x, Box):
            yield x
            yield from _items(x.body)
            if x.scope is not None:
                yield from _items((x.scope,))
        else:
            yield x


def _requests(items, operation):
    """The atoms of each request of `operation` among `items` and the `param` atoms of its event."""
    atoms = [a for a in _items(items) if isinstance(a, Atom)]
    events = {a.args[0] for a in atoms if a.pred == "request" and a.args[1] == operation
              and not isinstance(a.args[0], Ref)}
    return [a for a in atoms if a.pred in ("request", "param") and a.args[0] in events]


def _object(atom):
    return next((r[1] for r in atom.args[4] if len(r) == 2 and r[0] == "object"), None)


def fanning(line, operation):
    """(referent, box) of each `every` box of the line's response whose scope requests `operation` of its referent,
    one a referent: the fan-outs of the transition of the line that reaches the node of `operation`."""
    if line.response is None:
        return []
    out = []
    for box in (b for b in _items(line.response.body) if isinstance(b, Box) and b.op == "every"):
        inside = [box.scope] if box.scope is not None else []
        for a in (a for a in _requests(inside, operation) if a.pred == "request"):
            x = _object(a)
            if x in box.refs and not any(r.name == x.name for r, _ in out):
                out.append((x, box))
    return out


def fan_outs(line, operation):
    """{ref, kind, logic} of each fan-out of the line's transition to `operation` (`fanning`)."""
    import spec_program
    return [{"ref": x.name, "kind": x.kind, "logic": spec_program.data(box)} for x, box in fanning(line, operation)]


def named(line):
    """{ref, kind} of each referent the line's trigger names, in its order: the program binds each to the object of its
    kind the run's request names, so a fan-out's body can relate its referent to it (f1)."""
    if getattr(line, "when", None) is None:
        return []
    out = []
    for r in (r for a in _items(line.when.body) if isinstance(a, Atom) for r in refs(a.args)):
        if r.origin not in UNPASSED and all(f["ref"] != r.name for f in out):
            out.append({"ref": r.name, "kind": r.kind})
    return out


def forwards(line, operation):
    """{ref, kind} of each referent the line's trigger names that its response's request of `operation` names too,
    in the trigger's order."""
    if line.when is None or line.response is None:
        return []
    named = {r.name for a in _requests(line.response.body, operation) for r in refs(a.args)}
    out = []
    for r in (r for a in _items(line.when.body) if isinstance(a, Atom) for r in refs(a.args)):
        if r.origin not in UNPASSED and r.name in named and all(f["ref"] != r.name for f in out):
            out.append({"ref": r.name, "kind": r.kind})
    return out


def parameters(model, contract, operation):
    """[{name, positional, option, flag, kind}] of each parameter of `operation` the CLI adapter contract spells, its
    kind the object it names in the domain model, else none (a value named after an attribute of a read object)."""
    found = contract.operations.get(operation) if contract is not None else None
    if found is None:
        return []
    service, _, name = operation.rpartition(".")
    op = model.services[service].operation(name) if service in model.services else None
    typed = {p.name: p for p in (op.parameters if op is not None else ())}
    out = []
    for key, p in found.parameters.items():
        held = typed.get(key)
        kind = held.targets[0] if held is not None and held.type == "object" and held.targets else None
        out.append({"name": key, "positional": p.positional, "option": p.option, "flag": p.flag, "kind": kind})
    return out


def passes(read, transition):
    """{fan-outs, forwards, names} of a transition that reaches a node: its line's fan-outs and forwarded referents of
    the operation it reaches, and the referents its trigger names (`named`)."""
    line = next((x for x in read if x.ident == transition["requirement"]), None)
    op = transition.get("reaches")
    if line is None or op is None:
        return {"fan-outs": [], "forwards": [], "names": []}
    return {"fan-outs": fan_outs(line, op), "forwards": forwards(line, op), "names": named(line)}
