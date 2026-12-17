"""The scenario of an invariant that holds every thing of a thing (i1702), beside spec_steps4, whose Reader (`r`) it
extends: "A worktree of a session always holds every file of the session."

A line of "always" has no trigger and obliges no act (I17), so spec_steps4 words none; but one whose one part says of
its referents what holds of them (`holds`), atoms, and one `every` box whose scope says atoms of each member, is
checked by a world: its referents brought in with what the part says of them ("a worktree w1", "a session s1", "the
session s1 has the worktree w1"), two members of the box, each brought in with its restrictor ("a file f1", "the
session s1 has the file f1"), so the line is not met vacuously (R6), and a Then of the scope said of each ("the
worktree w1 holds the file f1"). It has no When, and no counter-example: a thing the line does not speak of is not
denied by it. Any other line of "always" or "never" stays one no step words.
"""
from spec_lf_core import Atom, Box

import spec_steps4_boxes as boxes
import spec_steps4_counter as counter


def mine(form):
    """True when `form` is an always line of one `holds` part of atoms and one `every` box whose scope holds atoms."""
    if form.modality != "always" or len(form.parts) != 1 or form.parts[0].op != "holds":
        return False
    body = form.parts[0].body
    every = [b for b in body if isinstance(b, Box)]
    return (len(every) == 1 and every[0].op == "every" and every[0].scope is not None
            and all(isinstance(a, Atom) for a in body if a is not every[0])
            and all(isinstance(a, Atom) for a in every[0].scope.body))


def read(r, form, n, givens, thens):
    """`givens` (step trees) and `thens` ((keyword, tree) each) with those of an invariant `mine` accepts, the `n`th
    line of its group, added; the box's members in `r.brought`. Any other line is a TraceError."""
    if not mine(form):
        raise boxes.TraceError("no step of a line that says %s" % form.modality)
    part = form.parts[0]
    r.bind(part.refs, n)
    box = next(b for b in part.body if isinstance(b, Box))
    givens = givens + [g for item in part.body if isinstance(item, Atom) for g in r.given(item)]
    thens = list(thens)
    for copy in (1, 2):
        m = counter.renamed(box, copy)
        for x in box.refs:
            counter.introduce(r, m[x])
        r.brought += [s for c in boxes.subst(box.body, m) for s in boxes.restrictor(r, c)]
        thens += [("then", tree) for _, tree in r.acts(boxes.subst(box.scope.body, m))]
    return givens, thens
