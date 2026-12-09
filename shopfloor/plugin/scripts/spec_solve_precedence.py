"""The pairs of `model logic` that the If tag decides (consistency r59, i1298): check.lp's `takes(I,W)`, the If line I
taking precedence over W on W's trigger where both could fire (R9), read per requirement W with every If line over it,
in the scope of the findings (`taken`). They are no finding: `Findings`, the list of findings `spec_solve.run` gives,
carries them beside it, and `spec_solve.report` prints a line of each (`said`), and lists them in its JSON when there
are some (`as_json`), its exit the findings' alone."""
from collections import defaultdict

import clingo
from spec_lf_core import split
from spec_solve_pairs import order


class Findings(list):
    """The findings, a list, with `precedence`: [(requirement id, [each If line's id over it])]."""

    def __init__(self, findings=(), precedence=()):
        super().__init__(findings)
        self.precedence = list(precedence)


def taken(atoms, keep):
    """[(W, [I ...])] of the shown `takes(I,W)` atoms, a split id read as its requirement's, of each pair whose If
    line or overridden line `keep` holds of, in the order of their ids."""
    over = defaultdict(set)
    for atom in atoms:
        sym = clingo.parse_term(atom)
        if sym.name == "takes":
            i, w = (split(a.string) for a in sym.arguments)
            if keep(i) or keep(w):
                over[w].add(i)
    return [(w, sorted(over[w], key=order)) for w in sorted(over, key=order)]


def of(findings):
    return getattr(findings, "precedence", ())


def said(findings):
    """`precedence <W>: the If line(s) <I>, ... take(s) precedence over it on its trigger`, one line of each W."""
    return ["precedence %s: the If line%s %s take%s precedence over it on its trigger" % (
        w, "" if len(over) == 1 else "s", ", ".join(over), "s" if len(over) == 1 else "") for w, over in of(findings)]


def as_json(findings):
    """{"precedence": [{"id": W, "if": [I ...]}]} when there are some, else {}."""
    pairs = of(findings)
    return {"precedence": [{"id": w, "if": over} for w, over in pairs]} if pairs else {}
