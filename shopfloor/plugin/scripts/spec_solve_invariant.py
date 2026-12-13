"""The invariants of a context (spec_context's `invariants`, spec_lf_invariant) as the rules grammar/check.lp joins to its
own (b542), and the finding of two that cannot both hold.

Each state the check asks of is a term W: `st(A,B,N)`, what the pair A, B says holds together at state N; `al(R)`, what R
by itself says holds; `iv(I,K,J,L)`, where the While clauses of the invariants I and J hold, each in its way K, L, with
what an "always" adds to it, `wh(iv(I,K,J,L))`, the same without what an "always" adds, by which a state that cannot be
is left out, and `iv(I,K)`, that of I alone. check.lp says what is known of W (`kisa`, `kcode`, `krel`,
`knorel`, `kval` ...) and `program` writes one rule `brk(W,I)` for each way to break I: a pair is out of a state that
breaks an invariant neither side breaks by itself, and two invariants contradict each other when each such state of
theirs breaks one of them (`contra`). With no invariant it writes nothing, and check.lp's rules for them ground to
nothing.
"""
import spec_solve_pairs
from spec_lf_core import const, split
from spec_lf_invariant import Var

ATOMS = {"rel": "krel", "val": "kval", "apart": "kapart", "norel": "knorel", "noany": "knoany", "noval": "knoval"}
RAW = {"norel": "knr", "noany": "kna", "noval": "knv"}     # as a state says it, of no K, before any kind below K


def program(invariants):
    """The rules and facts of {id: Invariant}, as one text."""
    found = sorted(invariants.items())
    lines = ["ivs."] if found else []
    for ident, inv in found:
        name = const(ident)
        lines += [fact for way in inv.broken for lit in way for fact in _wanted(lit)]
        lines += ["brk(W,%s) :- %s." % (name, ", ".join(_body(way, "kisa"))) for way in inv.broken]
        for k, (said, way) in enumerate(inv.base, 1):
            lines += ["iway(%s,%d)." % (name, k)] + _base(name, "ibase(W,%s,%d)" % (name, k), said, way)
        for bound, before, then in inv.does:
            lines += _does(name, bound, before, then)
    lines += ["ipair(%s,%s)." % (const(a), const(b)) for a, b in _touching(found)]
    return "\n".join(dict.fromkeys(lines))


def _things(lits):
    return list(dict.fromkeys(x for lit in lits for x in lit if isinstance(x, Var)))


def _upper(v):
    return v.name.upper()


def _atom(names, lit, term=_upper):
    return "%s(W,%s)" % (names[lit[0]], ",".join(term(x) if isinstance(x, Var) else x for x in lit[1:]))


def _found(v, isa):
    """The atom that finds a thing in W: a code's by its code, any other by its kind."""
    return "kcode(W,%s,%s)" % (_upper(v), const(v.code)) if v.code else "%s(W,%s,%s)" % (isa, _upper(v), v.kind)


def _body(lits, isa):
    return [_atom(ATOMS, lit) for lit in lits] + [_found(v, isa) for v in _things(lits)]


def _wanted(lit):
    """What check.lp is to know of each state: the relations, attributes, kinds and codes a literal speaks of."""
    out = ["icode(%s)." % const(v.code) if v.code else "ikind(%s)." % v.kind for v in _things([lit])]
    if lit[0] in ("rel", "norel", "noany"):
        out.append("irel(%s)." % lit[1])
    if lit[0] == "norel":
        out += ["inorel(%s,%s)." % (lit[1], lit[4]), "ikind(%s)." % lit[4]]
    if lit[0] == "noany":
        out += ["inoany(%s,%s,%s)." % lit[1:], "ikind(%s)." % lit[2], "ikind(%s)." % lit[3]]
    if lit[0] == "noval":
        out += ["inoval(%s,%s,%s)." % lit[1:], "ikind(%s)." % lit[1], "iattr(%s)." % lit[2]]
    if lit[0] == "val":
        out += ["iattr(%s)." % lit[2], "ival(%s,%s)." % lit[2:4]]
    if lit[0] == "apart":
        out += ["iapart(%s)." % v.kind for v in _things([lit])]
    return out


def _says(body, lits, things, term, when):
    """The rules that the state W in which `body` holds has `things` in it, `when` (`b` from the first, `s` added by an
    "always"), and `lits` of them, each thing as `term` writes it."""
    heads = ["kthing(W,%s,%s,%s)" % (term(v), v.kind, when) for v in things]
    heads += ["kcode(W,%s,%s)" % (term(v), const(v.code)) for v in things if v.code]
    for lit in lits:
        heads.append(_atom({**ATOMS, **RAW}, lit, term))
        if lit[0] == "apart":
            heads.append(_atom(ATOMS, (lit[0], lit[2], lit[1]), term))
    return ["%s :- %s." % (head, body) for head in heads]


def _code(v):
    return "c(%s)" % const(v.code)


def _base(name, body, said, way):
    """A state in which an invariant's While clause holds in one way: a thing of its own for each it speaks of."""
    things = list(dict.fromkeys(said + tuple(_things(way))))
    return _says(body, way, things, lambda v: _code(v) if v.code else "e(%s,%s)" % (name, v.name), "b")


def _does(name, bound, before, then):
    """What an "always" adds wherever its premise holds of things there from the first (`bound`): the rest it says, a
    thing it says there is some K of made once for them, so that no thing made makes another."""
    old = [v for v in bound if not v.code]
    body = ["iside(W,%s,_)" % name] + [_atom(ATOMS, lit) for lit in before] + [_found(v, "kbase") for v in
                                                                              dict.fromkeys(old + _things(before))]
    of = "(%s)" % "".join(_upper(v) + "," for v in old)

    def term(v):
        return _code(v) if v.code else _upper(v) if v in old else "s(%s,%s,%s)" % (name, v.name, of)
    return _says(", ".join(body), then, [v for v in _things(then) if v not in old], term, "s")


def _touching(found):
    """The pairs of invariants that may contradict each other: both speak of one relation or one attribute."""
    keys = {i: {lit[2] if "val" in lit[0] else lit[1] for way in inv.broken for lit in way if lit[0] != "apart"}
            for i, inv in found}
    return [(a, b) for n, (a, _) in enumerate(found) for b, _ in found[n + 1:] if keys[a] & keys[b]]


def findings(contradicting):
    """The L1 of each pair of invariants that cannot both hold, of the shown atoms `contra(I,J)`."""
    out, order = [], spec_solve_pairs.order
    for a, b in sorted((sorted((split(a), split(b)), key=order) for a, b in contradicting),
                       key=lambda pair: [order(i) for i in pair]):
        cap, _, local = b.rpartition("#")
        out.append(spec_solve_pairs.Finding("L1", [a, b], "%s and %s clash: no state in which both apply meets both" % (
            a, "#" + local if cap and cap == a.rpartition("#")[0] else b)))
    return out
