"""One thing's value compared with another's (b275, `value-compare` and `value-same`): "the T of x is (not) after|before
the T of y", both sides one attribute of one value order (spec_value_kinds), and "the T of x is (not) the same as the T
of y", of any attribute. One translation of spec_rgl_np's `T_CmpT` and `T_SameAs` in each place a line is read:

- the form (`cond`): one atom `cmp2(x, T, op, y)`, op after, before or same, shown `cmp(T(x1), after, T(x2))`
  (`show`); a comparison of an attribute with no value order a note naming the attribute, which spec_lf_read gives
  as the line's refusal;
- the check (`literal`): `ccmp2(R, X, T, Op, Y, Pol)`, which grammar/check.lp reads over the cells of the points the
  pair names: two lines whose comparisons of the same two values contradict never fire together;
- under every in a condition (`universal`, b319): "the T of every K is (not) after the T of y", `ucmp(R,U,T,Op,Y,Pol)`,
  which check.lp reads as `ccmp2` of each instance of K that meets the restrictor;
- the steps (`values`): a value of each thing that meets every comparison and value the line names, which
  spec_lf_order's Givens give.
"""
import spec_lf_np as nps
import spec_lf_order
from spec_lf_core import Atom, Box
from spec_rgl_ops import article

PRED = "cmp2"
OPS = {"After": "after", "Before": "before"}


def cond(st, t, rest, a):
    """(referents, conditions) of `T_CmpT` or `T_SameAs`, or of `T1_CmpT_T2` or `T1_SameAs_T2` over two entries of
    one word (b287), or None when `rest` is none of them."""
    head, _, other = rest.partition("_")
    if head == "CmpT":
        op, y = OPS[nps.fun(a[2])], a[3]
        if spec_lf_order.order(t) is None:
            st.notes.append("the %s of %s has no value order: its entry says neither Order: nor Type:, so one %s "
                            "is never after or before another" % (t.term, article(t.kinds[0]), t.term))
    elif head == "SameAs":
        op, y = "same", a[2]
    else:
        return None
    t2 = dict(st.names.attrs).get(other) if other else None
    if t2 is not None and spec_lf_order.same(t) != spec_lf_order.same(t2):
        st.notes.append("the senses of %s have different value orders: the %s of %s is %s, the %s of %s %s, so "
                        "one is never compared with the other" % (t.term, t.term, article(t.kinds[0]), said_order(t),
                                                                  t2.term, article(t2.kinds[0]), said_order(t2)))
    x, y = nps.owner(st, a[1]), nps.owner(st, y)
    return st.apply([x, y], lambda r: Atom(PRED, (r[0], t.term, op, r[1])), 2 if a[0] == "PNeg" else None)


def said_order(t):
    return spec_lf_order.described(t) if spec_lf_order.order(t) else "no value order"


def show(a, term):
    x, t, op, y = a.args
    return "cmp(%s(%s), %s, %s(%s))" % (t, term(x), op, t, term(y))


# --- the check -----------------------------------------------------------------------------------------------------
def literal(terms, atom, pos):
    """`ccmp2(R, X, T, Op, Y, Pol)` of a comparison of two things' values in the pre-state."""
    x, term, op, y = atom.args
    tid, _ = spec_lf_order.entry(terms.ids, x.kind, term)
    if tid is None:
        raise ValueError("no translation of a comparison of the %s of a %s" % (term, x.kind))
    terms.emit("ccmp2", terms.term(x), tid, op, terms.term(y), "pos" if pos else "neg")


def universal(w, u, atom, pol, refs):
    """`ucmp(R,U,T,Op,Y,Pol)` of a comparison in the scope of every K (u), its other side y outside the box (`refs`),
    u's side first (op turned around where u is the second); False, nothing emitted, when it is not so."""
    x, term, op, y = atom.args
    if u not in (x, y) or (y if x == u else x) in refs:
        return False
    if y == u:
        x, y, op = u, x, {"after": "before", "before": "after"}.get(op, op)
    tid, _ = spec_lf_order.entry(w.ids, u.kind, term)
    if tid is None:
        raise ValueError("no translation of a comparison of the %s of a %s" % (term, u.kind))
    w.emit("ucmp", u.name, tid, op, w.term(y), pol)
    return True


# --- the steps -----------------------------------------------------------------------------------------------------
def said(items, pos=True):
    """[(x, T, op, y, pos)] of every comparison of two things' values `items` (a pre-state) say, those of the scope of
    an every box among them (b319: said of the K the steps bring in for it)."""
    out = []
    for i in items:
        if isinstance(i, Box) and i.op == "not" and not i.refs:
            out += said(i.body, not pos)
        elif isinstance(i, Box) and i.op == "every" and pos:
            out += said(i.scope.body, pos)
        elif isinstance(i, Atom) and i.pred == PRED:
            out.append(i.args + (pos,))
    return out


def stated(r):
    """said(r.pre), with the comparisons of the scope of each every box of it said of each member the first line's
    parts give it, as the steps say the scope of that member (spec_steps4_counter, b319)."""
    import spec_steps4_counter  # here: the steps import this module through spec_steps4
    out = said(r.pre)
    for box in r.pre:
        if isinstance(box, Box) and box.op == "every" and len(box.refs) == 1:
            u = box.refs[0]
            for y in spec_steps4_counter.members(r, box, list(box.body)):
                out += [(y if a == u else a, term, op, y if b == u else b, pos)
                        for a, term, op, b, pos in said(box.scope.body)]
    return out


def holds(t, v, op, w, pos):
    k, m = spec_lf_order.key(t, v), spec_lf_order.key(t, w)
    if op == "same":
        return (v == w or k is not None and k == m) == pos
    return (k is not None and m is not None and (k > m if op == "after" else k < m)) == pos


def values(r, t, refs):
    """{referent: value} of `refs`' values of `t` that meet every comparison the pre-state says of them and every
    value and point spec_lf_order's bounds say of each, the first in candidate order; None when none does."""
    comps = [c for c in stated(r) if c[1] == t.term]
    own = {x: spec_lf_order.bounds(r.pre, x, t.term) for x in refs}
    points = [w for b in own.values() for _, w, _ in b if spec_lf_order.key(t, w)]
    pools = {x: pool(r, spec_lf_order.own(r, x, t.term), points) for x in refs}
    chosen = {}

    def fits(x, v):
        chosen[x] = v
        ok = all(spec_lf_order.meets(t, v, op, w) == pos for op, w, pos in own[x]) and all(
            holds(t, chosen[a], op, chosen[b], pos) for a, _, op, b, pos in comps if a in chosen and b in chosen)
        del chosen[x]
        return ok

    def go(i):
        if i == len(refs):
            return True
        for v in pools[refs[i]]:
            if fits(refs[i], v):
                chosen[refs[i]] = v
                if go(i + 1):
                    return True
                del chosen[refs[i]]
        return False
    return dict(chosen) if go(0) else None


def pool(r, t, points):
    """The values a Given may give a thing's `t`, its own entry's (b287): those it lists, and of the others each
    literal around them, the points said and the other senses' values that no other entry lists, since a value word
    of the vocabulary is never a code."""
    words = {v for e, _ in r.vocab.attributes if e is not t for v in e.values}
    around = points + [v for e, _ in r.vocab.attributes if e is not t and e.term == t.term for v in e.values]
    return [v for v in spec_lf_order.candidates(t, around) if v in t.values or v not in words]


def value_of(r, x, t):
    """The value the Givens give x's `t` when the scenario's first line compares x's with another thing's, else None;
    chosen once a Reader for every thing compared."""
    memo = r.__dict__.setdefault("compared", {})
    if t.term not in memo:
        refs = list(dict.fromkeys(z for a, term, _, b, _ in stated(r) if term == t.term for z in (a, b)))
        memo[t.term] = values(r, t, refs) if refs else {}
        if memo[t.term] is None:
            import spec_steps4_boxes  # here: the steps import this module through spec_steps4
            raise spec_steps4_boxes.TraceError("no values of the %s meet the line's comparisons" % t.term)
    return memo[t.term].get(x)


def given(r, item):
    """The Givens of a comparison of two things' values: each thing brought in, and its value."""
    x, term, _, y = item.args
    t = next(t for t, _ in r.vocab.attributes if t.term == term)
    return r.introduce(item) + [("SCond", spec_lf_order.value_cond(r, z, term, value_of(r, z, t))) for z in (x, y)]
