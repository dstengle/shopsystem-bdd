"""An invariant, a requirement or a universal condition that says what always or never holds, read from its logical form
for `spec logic` (b542): the states that break it, which grammar/check.lp matches against what two requirements say
holds together (spec_solve_invariant writes the rules).

Its subject's referents and what its While clause says are of any K ("while a stage is `done`, a session never ...":
each done stage, each session); what "always" says of a new object is of some K. So "While P, x never Qs a y" is broken
where P holds and x Qs some y, and "While P, x always Qs a y" where P holds and x is known to Q no y. A state breaks an
invariant only by what is known of it: nothing said is nothing broken.

`read(ids, form)` gives the `Invariant`:

- `broken`: the ways to break it, each a tuple of literals that hold together;
- `does`: for "always", each way its premise holds: the things it is said of, its literals, and what then holds too;
- `base`: each way its While clause holds: the things it speaks of, with its subject, and its literals.

A thing is a `Var`. A literal is `("rel", Q, x, y, "pos" | "neg")`, `("val", x, T, v, "pos" | "neg")`, `("apart", x, y)` or, of no K at all,
`("norel", Q, "s", y, K)` (no K Qs y), `("norel", Q, "o", x, K)` (x Qs no K), `("noany", Q, K, L)` (no K Qs an L) and
`("noval", K, T, v)`; its terms are things, an actor's id and `none`. A construct with no such reading (a count, a
comparison, "every" under "never") raises ValueError, so the line is named as one the check has no translation of.
"""
from collections import namedtuple
from itertools import product

import spec_lf_distinct
import spec_lf_exist
from spec_lf_core import Atom, Box, Ref
from spec_lf_facts_atoms import Terms

Invariant = namedtuple("Invariant", "broken does base")
Var = namedtuple("Var", "name kind code")     # a referent: its name, its kind's id, the code that names it or None
CODED = ("constant", "parameter", "indexical")
WHERE = "in an always or never line"


class Reader:
    """The literals of one form's atoms, with the context's names of its words."""

    def __init__(self, ids):
        self.ids, self.terms = ids, Terms(ids, "")

    def term(self, ref):
        if ref is None:
            return "none"
        return self.ids.actors[ref.value] if ref.origin == "constant" and ref.value in self.ids.actors else ref

    def atom(self, item):
        """The literal of an atom that holds."""
        if item.pred == "attr" and not isinstance(item.args[2], Ref):
            x, term, value = item.args
            return ("val", self.term(x)) + tuple(self.ids.attr(x.kind, term, value)) + ("pos",)
        if item.pred in ("rel", "state"):
            q, x, y = self.terms.edge(item)
            return "rel", q, self.term(x), self.term(y), "pos"
        if item.pred == spec_lf_exist.PRED:
            return "rel", spec_lf_exist.PRED, self.term(item.args[0]), "none", "pos"
        if item.pred == spec_lf_distinct.PRED:
            return ("apart",) + tuple(self.term(x) for x in item.args)
        raise ValueError("no translation of %s %s" % (
            {"attr": "the %s of a thing as a thing" % item.args[1], "cmp": "a comparison", "cmp2": "a comparison"}.get(
                item.pred, item.pred), WHERE))

    def holds(self, items):
        """The ways all of `items` hold, each a tuple of literals."""
        return every(self.one(i) for i in items)

    def one(self, item):
        if isinstance(item, Atom):
            return [(self.atom(item),)]
        if item.op == "not":
            return self.fails(item.body, set(item.refs))
        if item.op == "or":
            return [way for case in item.body for way in self.holds(case.body)]
        raise ValueError("no translation of %s %s" % (item.op, WHERE))

    def fails(self, items, some):
        """The ways `items` are known not all to hold of any of the referents `some`: one of them fails."""
        return [way for i in items for way in self.fail(i, some)]

    def fail(self, item, some):
        if isinstance(item, Atom):
            found = self.negated(self.atom(item), some)
            return [(found,)] if found else []
        if item.op == "not":
            return self.holds(item.body)
        if item.op == "or":
            return every(self.fails(case.body, some | set(case.refs)) for case in item.body)
        raise ValueError("no translation of %s %s" % (item.op, WHERE))

    def negated(self, lit, some):
        """The literal that says `lit` holds of none of `some`, None when none says it."""
        def kind(ref):
            return self.ids.kind(ref.kind)
        if lit[0] == "val":
            return ("noval", kind(lit[1])) + lit[2:4] if lit[1] in some else lit[:4] + ("neg",)
        if lit[0] == "apart":
            return None
        _, q, x, y, _ = lit
        if x in some and y in some:
            return None if x == y else ("noany", q, kind(x), kind(y))
        if x in some:
            return "norel", q, "s", y, kind(x)
        return ("norel", q, "o", x, kind(y)) if y in some else ("rel", q, x, y, "neg")


    def named(self, x):
        """Terms, literals or a tuple of them with each referent as its Var."""
        if isinstance(x, Ref):
            return Var(x.name, self.ids.kind(x.kind), x.value if x.origin in CODED else None)
        return tuple(self.named(y) for y in x) if isinstance(x, (tuple, list)) else str(x)


def every(parts):
    """The ways every one of `parts` (each a list of ways) holds."""
    return [tuple(dict.fromkeys(lit for way in ways for lit in way)) for ways in product(*parts)]


def read(ids, form):
    """The Invariant a Form of "always" or "never" says."""
    reader, always = Reader(ids), form.modality == "always"
    premise = [c for p in form.parts if p.op != "holds" for c in p.body]
    clause = next(p for p in form.parts if p.op == "holds")
    refs, conds, some = list(form.given.refs), list(form.given.body), list(clause.refs)
    rest, bare = [c for c in clause.body if c not in conds], not conds
    for box in [c for c in rest if always and isinstance(c, Box) and c.op == "every"]:     # "holds every file": any file
        rest.remove(box)
        refs, conds, some = refs + list(box.refs), conds + list(box.body), some + list(box.scope.refs)
        rest, bare = rest + [c for c in box.scope.body if c not in conds], False
    before = reader.holds(premise + conds)
    ends = reader.fails(rest, set(some) - set(refs)) if always else reader.holds(rest)
    if not before or not ends:
        raise ValueError("no translation of what the line says %s holds" % form.modality)
    then = tuple(reader.atom(c) for c in rest if isinstance(c, Atom))
    said = [r for p in form.parts if p.op != "holds" for r in p.refs]
    # beside what its While clause speaks of, a subject said no more of than its kind is taken to be there
    there = reader.named(said + (list(form.given.refs) if bare else []))
    return Invariant([reader.named(way) for way in every([before, ends])],
                     [(reader.named(said + refs), reader.named(way), reader.named(then)) for way in before]
                     if always and then else [],
                     [(there, reader.named(way)) for way in reader.holds(premise)])
