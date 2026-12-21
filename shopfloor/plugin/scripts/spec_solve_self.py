"""The L9 of `spec logic` (consistency r70, r71; items r190, r191; i1810): a requirement whose logical form relates a
thing to itself ("no task of the batch follows the task", "the task" read as the task that follows) or compares a value
of a thing with the same value of the same thing, with the words of each clause that does. A warning: such a line may be
meant, and is as often misread.

`selves(state)` gives them of a line's translation (spec_lf.translate's State, its `built` the atoms each clause made),
which spec_context keeps for each requirement it reads, one the check has no translation of among them; `findings` the
L9 of a scope's requirements and `of` that of an item's, each clause's tree written back as its words, so that the grammar is loaded only
when there is one."""
import spec_grammar4
import spec_lf_compare
import spec_lf_request
import spec_meaning
from spec_lf_core import Atom, Ref
from spec_solve_pairs import Finding, order

RELATION, COMPARISON = "relates a thing to itself", "compares a value with itself"


def kind(atom):
    """RELATION or COMPARISON of an atom that says one referent twice, else None. A request's roles are a relation; a
    parameter's value is what the request is given, no relation of it to the request's object."""
    if atom.pred == spec_lf_compare.PRED:       # cmp2(x, T, op, y)
        return COMPARISON if atom.args[0] == atom.args[3] else None
    if atom.pred == "cmp":      # a moment's (x, op, y); an attribute's (x, T, op, v) compares it with a value said
        return COMPARISON if len(atom.args) == 3 and atom.args[0] == atom.args[2] else None
    if atom.pred == "rel":
        return RELATION if atom.args[1] == atom.args[2] else None
    roles = atom.args[4] if atom.pred == spec_lf_request.PRED else atom.args[-1]
    said = [r[-1] for r in roles if isinstance(r, tuple) and isinstance(r[-1], Ref)] if isinstance(roles, tuple) else []
    return RELATION if len(set(said)) < len(said) else None


def selves(state):
    """[(RELATION or COMPARISON, the tree of the clause that says it)], in the line's order, each once."""
    found = [(kind(atom), spec_meaning.write(tree)) for tree, atom in state.built
             if isinstance(atom, Atom) and kind(atom)]
    return list(dict.fromkeys(found))


def of(root, mine):
    """The L9 of the requirements `mine`, their ids, of the context at `root` (the readiness bar's): no solve."""
    import spec_context  # here: spec_context imports this module
    ctx = spec_context.load(root)
    return [f for i in sorted(mine & set(ctx.selves), key=order) for f in warned(root, ctx, i)]


def findings(root, ctx, scope):
    """The L9 of the requirements of the capabilities in `scope`."""
    return [f for i in sorted(ctx.selves, key=order) if i.rpartition("#")[0] in scope for f in warned(root, ctx, i)]


def warned(root, ctx, ident):
    """The L9 of one requirement: one of its relations, one of its comparisons, each naming every clause's words."""
    out = []
    for what in (RELATION, COMPARISON):
        words = [spec_grammar4.linearise(root, tree) for k, tree in ctx.selves[ident] if k == what]
        words = ['"%s%s"' % (w[:1].lower(), w[1:]) for w in words]      # as inside the line, not opening one
        if words:
            out.append(Finding("L9", [ident], "%s %s: %s" % (ident, what, ", ".join(dict.fromkeys(words)))))
    return out
