"""What the step bindings of an evaluation run read of the Givens and of the run: the facts a Given says (`linked`,
`said_of`) and the attempts the Givens name, the evaluation's in its plan's order, the baseline's first (`ident_of`,
`end_of`)."""

IDENTS = ("greet.baseline.1", "greet.variation.1")     # the evaluation's attempts, in its plan's order


def linked(w, subject, kind, positive=True):
    """The things of `kind` a Given says `subject` has, holds, calls for, exceeds or meets."""
    return [o for s, o, said in w["facts"] if s == subject and said == positive and w["kinds"].get(o) == kind]


def said_of(w, kind, other):
    """The facts of a thing of `kind` and a thing of `other`, as (subject, object)."""
    return [(s, o) for s, o, said in w["facts"] if said and w["kinds"].get(s) == kind and w["kinds"].get(o) == other]


def named_of(w, kind):
    """The things of `kind` the Givens name, in their order."""
    return [n for n, k in w["kinds"].items() if k == kind]


def ident_of(w, a):
    return IDENTS[named_of(w, "attempt").index(a)]


def end_of(w, a):
    return w["home"].kept()[ident_of(w, a)]
