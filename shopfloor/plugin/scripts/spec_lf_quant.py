"""The quantified conditions and the negated restriction of an object in `check.lp`'s facts (b197; the CNL 4 design,
section 7.4), beside spec_lf_facts, whose walk (`w`) emits them:

- "every K that P is v" in a While or Where clause or a trigger: the universal (design-r3 §3), `uall(R,U,K)` with
  its restrictor `uattr(R,U,T,V)`, `unattr(R,U,T,V)`, `urel(R,Q,U,W)`, `urex(R,U,Q,D,K2)` (`restrictor`, b309) and
  what its scope says of it `ucond(R,U,T,V,Pol)`, which check.lp reads (`umatch`): a pair is out where an instance
  of K that meets the restrictor has another value; "every K that P is one of `a` or `b`" `uin(R,U,T,V)` of each
  value (spec_lf_values, b240); "every K Vs the X" `uscope(R,U,Q,W,Pol)`, out where such a K is known not so (or
  so, for `neg`), "the T of every K is (not) after the T of y" `ucmp(R,U,T,Op,Y,Pol)` (spec_lf_compare, b319),
  and "every K Vs a K2" (a box of one state with a K2 of its own) `uex(R,U,Q,K2)`, out where
  such a K is known to be so with no K2 (b240 phase 21);
- a count of Ks in a condition ("at least two stages are `done`"): `ccount(R,X,B,N)` keeps the count, with what it
  counts as spec_lf_number's signature (`csiga`, `csig`, b233), so two counts of one set no number meets both of never
  fire together and the entailment check never forces it as a premise of one K (spec_entail_rules); when it admits
  no K (at most, fewer than, exactly 0) that is all, else there is a K that meets its restrictor and scope too, a role
  with its literals, as "a K that P";
- "a K whose T is not v" on a response's object: `onattr(R,X,T,V)`, which check.lp's `gap` and `pag` read as they read
  `oattr`, so a line on a K that is not v clashes only with one on a K known not to be v; "a K that x does not V"
  and "a K that no K2 Vs" `onrel(R,X,Q,D,O)`, read the same way (b240 phase 12); "a K that holds no K2 that is not
  P" (holds-exactly's second half, P values, rows or states, b297) spec_lf_member's `onrel` to `such(K2,...)` (b274),
  and "a K that holds nothing" its `onrel` to `kind(K2)` of each K2 a row `K2 | in | K` lets it hold (b297);
- "only" and a count over a row or a state on a response's object ("print a worktree that holds only files whose
  version is `2.0.0`", "holds at most three files", R5, R7; b272): restrictions of that object, `oonly(R,X,Q,D,Y)`
  and `ocount(R,X,Q,D,Y,B,N)` (D as `onrel`'s, Y the box's K with its restrictor `yattr(R,Y,T,V)`, `yrel(R,Q,Y,Z)`),
  which check.lp keeps and proves nothing of (decision 0093): they oblige no act, agree with any line on the act and
  clash with nothing; a count that admits no K obliges no row.

Anything else in such a box has no translation: a ValueError naming it.
"""
from dataclasses import replace

import spec_lf_compare
import spec_lf_member
import spec_lf_number
import spec_lf_values
from spec_lf_core import Atom, Box, Ref, least

NEGATED = "no translation of a negated restriction (not) on an object"
BOUNDS = {"at least": "least", "at most": "most", "exactly": "exactly", "more than": "more", "fewer than": "fewer"}


def condition(w, box):
    """An `every` or a `count` box of a While or Where clause or a trigger, positive."""
    if box.op == "every":
        return every(w, box)
    if box.op == "count":
        return count(w, box)
    raise ValueError("no translation of %s in a condition" % box.op)


def every(w, box):
    u = box.refs[0]
    if box.scope.refs:      # "every K Vs a K2" (b240 phase 21): `uex`, each K in the state with some K2
        if len(box.refs) != 1:
            raise ValueError("no translation of every there")
        return some(w, box, u)
    w.emit("uall", u.name, w.ids.kind(u.kind))
    restrictor(w, box, u)
    sets = [b for b in box.scope.body if isinstance(b, Box) and spec_lf_values.members(u, b)]
    for b in sets:          # "every K ... is one of `a` or `b`" (b240): `uin` of each value
        for term, value in spec_lf_values.members(u, b):
            w.emit("uin", u.name, *w.ids.attr(u.kind, term, value))
    for item, pol in _literals([b for b in box.scope.body if not any(b is s for s in sets)], "pos"):
        if item.pred in ("rel", "state"):   # "every K Vs the X" (b240 phase 21): `uscope`, X outside the box
            q, x, y = w.edge(item)
            if x != u or y is None or y in box.refs:
                raise ValueError("no translation of every there")
            w.emit("uscope", u.name, q, w.term(y), pol)
        elif item.pred == spec_lf_compare.PRED and spec_lf_compare.universal(w, u, item, pol, box.refs):
            pass            # "the T of every K is not after the T of y" (b319): `ucmp`
        elif item.pred == "attr" and item.args[0] == u and not isinstance(item.args[2], Ref):
            w.emit("ucond", u.name, *w.ids.attr(u.kind, item.args[1], item.args[2]), pol)
        else:
            raise ValueError("no translation of every there")


def restrictor(w, box, u):
    """The restrictor of "every K that P": a value of K (`uattr`), a value it has not ("whose version is not `v`":
    `unattr(R,U,T,V)`, b309), a row or state to a thing outside the box (`urel`) or to a K2 of the box's own ("the
    files that cover a line": `urex(R,U,Q,D,K2)`, D `s` when K is its first side, `o` its second, b309)."""
    theirs, linked = set(box.refs[1:]), set()
    for item in box.body:
        if isinstance(item, Atom) and item.pred == "attr" and item.args[0] == u and not isinstance(item.args[2], Ref):
            w.emit("uattr", u.name, *w.ids.attr(u.kind, item.args[1], item.args[2]))
        elif (isinstance(item, Box) and item.op == "not" and not item.refs and len(item.body) == 1
              and isinstance(item.body[0], Atom) and item.body[0].pred == "attr" and item.body[0].args[0] == u
              and not isinstance(item.body[0].args[2], Ref)):
            w.emit("unattr", u.name, *w.ids.attr(u.kind, item.body[0].args[1], item.body[0].args[2]))
        elif isinstance(item, Atom) and item.pred in ("rel", "state"):
            q, x, y = w.edge(item)
            if x == u and y is not None and y not in box.refs:
                w.emit("urel", q, u.name, w.term(y))
            elif {x, y} - {u} <= theirs - linked and u in (x, y) and x != y:
                k = y if x == u else x
                linked.add(k)
                w.emit("urex", u.name, q, "s" if x == u else "o", w.ids.kind(k.kind))
            else:
                raise ValueError("no translation of every there")
        else:
            raise ValueError("no translation of every there")
    if linked != theirs:
        raise ValueError("no translation of every there")


def some(w, box, u):
    """"every K Vs a K2": the universal with its restrictor and `uex(R,U,Q,K2)` of its one state with a K2 of its own."""
    w.emit("uall", u.name, w.ids.kind(u.kind))
    if len(box.scope.refs) != 1 or len(box.scope.body) != 1 or box.body:
        raise ValueError("no translation of every there")
    item, k = box.scope.body[0], box.scope.refs[0]
    if not (isinstance(item, Atom) and item.pred in ("rel", "state")):
        raise ValueError("no translation of every there")
    q, x, y = w.edge(item)
    if (x, y) != (u, k):
        raise ValueError("no translation of every there")
    w.emit("uex", u.name, q, w.ids.kind(k.kind))


def _literals(body, pol):
    """(atom, polarity) of a scope's atoms, through `not` boxes with no referents of their own."""
    for item in body:
        if isinstance(item, Box) and item.op == "not" and not item.refs:
            yield from _literals(item.body, "neg" if pol == "pos" else "pos")
        elif isinstance(item, Atom):
            yield item, pol
        else:
            raise ValueError("no translation of every there")


def count(w, box):
    if box.scope.refs or len(box.refs) != 1 and box.scope.body:
        raise ValueError("no translation of a count there")
    if not box.scope.body:      # the number of Ks compared (b240): its count and signature, whatever it admits
        spec_lf_number.signature(w, box)
    elif not counted(w, box) and least(box.count):
        w.emit("ccount", box.refs[0].name, BOUNDS[box.count[0]], box.count[1])
    if not least(box.count):
        return
    w.roles(box.refs)
    for item in list(box.body) + list(box.scope.body):
        w.literal(item)


def counted(w, box):
    """A count of Ks that P in a condition kept as a condition, whatever it admits (b233): its count and its K's
    restrictions and scope as the number of Ks that P's signature, so that two counts no number meets both of never
    fire together; False, and nothing emitted, where the signature has no translation of what restricts the Ks (a
    count that admits a K then its count alone, as before, and one that admits none nothing the check reads)."""
    whole = replace(box, body=tuple(box.body) + tuple(box.scope.body), scope=Box("scope"))
    try:
        spec_lf_number.said(w, box.refs[0], whole)
    except ValueError:
        return False
    spec_lf_number.signature(w, whole)
    return True


def negated(w, box, own):
    """`not` over a response object's attribute ("a stage whose status is not `done`"): `onattr`; over its row or
    state ("a stage that the session does not follow", "a line that no file covers"): `onrel` (b240 phase 12)."""
    item = box.body[0] if len(box.body) == 1 else None
    if item is None and spec_lf_member.negated(w, box, own):     # "holds no K that is not P" (b274)
        return None
    if spec_lf_member.nothing_on(w, box, own):      # "a worktree that holds nothing" (b297)
        return None
    if isinstance(item, Atom) and item.pred in ("rel", "state"):
        return unrelated(w, item, own, set(box.refs))
    if box.refs or len(box.body) != 1:
        raise ValueError(NEGATED)
    if not (isinstance(item, Atom) and item.pred == "attr" and item.args[0] in own and not isinstance(item.args[2],
                                                                                                     Ref)):
        raise ValueError(NEGATED)
    x, term, value = item.args
    w.emit("onattr", w.term(x), *w.ids.attr(x.kind, term, value))


def unrelated(w, item, own, theirs):
    """`onrel(R,X,Q,D,O)`: the object X is not related by Q to O (a term, or `kind(K)` for "no K", the `not` box's
    own K), D `s` when X is the row's or the state's first side, `o` when its second; read as `onattr` is."""
    q, x, y = w.edge(item)
    obj, d, other = (x, "s", y) if x in own else (y, "o", x)
    if obj not in own or other is None or other in own or len(theirs) > 1 or theirs and other not in theirs:
        raise ValueError(NEGATED)
    w.emit("onrel", w.term(obj), q, d, "kind(%s)" % w.ids.kind(other.kind) if other in theirs else w.term(other))


def held(box):
    """True for an `only` or a `count` box whose scope is one row or state of its K and nothing else (b272)."""
    return (len(box.refs) == 1 and not box.scope.refs and len(box.scope.body) == 1
            and isinstance(box.scope.body[0], Atom) and box.scope.body[0].pred in ("rel", "state"))


def holding(w, box, own):
    """"a worktree that holds only files whose version is `2.0.0`", "... that holds at most three files": `oonly` or
    `ocount` of the response's object, the box's K a role with its restrictor (`yattr`, `yrel`)."""
    k = box.refs[0]
    q, x, y = w.edge(box.scope.body[0])
    obj, d, other = (x, "s", y) if x in own else (y, "o", x)
    if obj not in own or other != k:
        raise ValueError("no translation of %s over that" % ("only" if box.op == "only" else "a count"))
    w.roles(box.refs)
    for c in box.body:
        if not (isinstance(c, Atom) and c.pred in ("attr", "rel", "state")):
            raise ValueError("no translation of %s on a restriction of %s" % (getattr(c, "op", c.pred), box.op))
        w.restrict(c, {k}, ("yattr", "yrel"))
    if box.op == "only":
        w.emit("oonly", w.term(obj), q, d, k.name)
    else:
        w.emit("ocount", w.term(obj), q, d, k.name, BOUNDS[box.count[0]], box.count[1])
