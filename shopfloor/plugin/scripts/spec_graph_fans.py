"""A graph transition's fan-outs (graphs r65, i1344): of a member line whose response requests the operation the
transition reaches of every thing of a kind (fan-out-request, i1231), the request run once for each thing that meets
the line's restrictions, held as {ref, kind, restrictions}: the `every` box's referent, its kind, and each condition
of its body as the logical form prints it (`priority(x4) = `high``), one of each "whose" clause of "every note whose
priority is `high` and whose status is `draft`" (rc-whose-and). The graph runner runs the node the transition
reaches for a thing only when it meets every restriction (graph-runner r16, r17). The boxes are found in the line's
logical form (spec_graph's `Line`), never in its words (`fanning`)."""
import spec_lf
from spec_lf_core import Atom, Box, Ref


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
    """The `request` atoms of `operation` among `items`, each of an event."""
    return [a for a in _items(items) if isinstance(a, Atom) and a.pred == "request" and a.args[1] == operation
            and not isinstance(a.args[0], Ref)]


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
        for a in _requests(inside, operation):
            x = _object(a)
            if x in box.refs and not any(r.name == x.name for r, _ in out):
                out.append((x, box))
    return out


def restriction(x):
    """One condition of a fan-out's box as the logical form prints it, a box (a "whose ... is not") on one line."""
    if isinstance(x, Box):
        return " ".join(line.strip() for line in spec_lf.box(x, 0))
    return spec_lf.atom(x)


def fan_outs(line, operation):
    """{ref, kind, restrictions} of each fan-out of the line's transition that reaches the node of `operation`."""
    return [{"ref": x.name, "kind": x.kind, "restrictions": [restriction(c) for c in box.body]}
            for x, box in fanning(line, operation)]
