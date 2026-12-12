"""The If lines that leave a line they take precedence over no case (items r137, r138, i1522): of each precedence pair
of `spec logic` (spec_solve_precedence), whether the If line's trigger and state hold in every state of the other's.

Each line's trigger and pre-state is read from its logical form (`State`, spec_lf_facts' walk with its response left
out), one state of each way through its `or` boxes, and of W one of each value its "is not" leaves of a closed list. W is covered by I when each state of W satisfies some state of I: a
substitution of I's things by W's, each of I's thing's kind or a kind of it, under which W states each fact of I. The
answer errs one way: a cover is said only when W's own words entail it. So what the facts of a condition would read as
more than it says (a `no` or a `not` over two conditions at once, an every, a count, a thing that is another's value)
is one fact of the whole condition (`whole`), met only by the same condition, and what they would leave out (a reply's
parameters, `unsaid`) is met by none."""
import itertools
from dataclasses import fields, is_dataclass

import clingo
import spec_context
import spec_grammar4
import spec_lf
import spec_lf_facts
import spec_lf_facts_request
import spec_lf_ids
import spec_lf_option
import spec_rgl_vocab
from spec_lf_core import Atom, Box, Ref, const, next_choice
from spec_lf_values import ABSENT

SILENT = ("role", "named", "form", "cnl4", "ckey")     # facts that say nothing of the state by themselves
# what W states besides its own facts: another value of an attribute, and what a `no` says of each thing of its kind
BACKGROUND = """
#defined sub/2. #defined isa/3. #defined f/3.
subeq(K,K) :- isa(_,_,K).  subeq(K,K) :- asked(K).  subeq(K,K3) :- sub(K,K2), subeq(K2,K3).
isk(W,X,K) :- isa(W,X,K2), subeq(K2,K).
g(W,P,A) :- f(W,P,A).
g(W,cond,(X,T,V,neg)) :- f(W,cond,(X,T,U,pos)), value(T,V), U != V.
g(W,cond,(X,T,V,neg)) :- f(W,none,(K,T,V)), isk(W,X,K).
g(W,none,(K,T,V)) :- f(W,none,(K2,T,V)), subeq(K,K2).
no(W,Q,X,Y) :- f(W,rnone,(Q,X,Y)).
no(W,Q,kind(K),Y) :- no(W,Q,kind(K2),Y), subeq(K,K2).
no(W,Q,X,kind(K)) :- no(W,Q,X,kind(K2)), subeq(K,K2).
no(W,Q,X,Y) :- no(W,Q,kind(K),Y), isk(W,X,K).
no(W,Q,X,Y) :- no(W,Q,X,kind(K)), isk(W,Y,K).
g(W,rnone,(Q,X,Y)) :- no(W,Q,X,Y).
g(W,crel,(Q,X,Y,neg)) :- no(W,Q,X,Y).
g(W,distinct,(X,Y)) :- f(W,distinct,(Y,X)).
#defined value/2. #defined asked/1.
#show met/3.
"""


class State(spec_lf_facts.Walk):
    """One walk of a line's trigger and pre-state, its response left out."""

    def response(self, body, own, pos=True):
        return None

    def box(self, box, pos):
        if box.op == "or" and pos or box.op == "not" and not box.refs and len(box.body) == 1:
            return super().box(box, pos)
        if box.op == "not" and pos and len(box.body) == 1 and _plain(box.body[0]):
            return super().box(box, pos)
        return self.whole(box, pos)

    def literal(self, item, pos=True):
        if isinstance(item, Atom) and item.pred == "attr" and isinstance(item.args[2], Ref):
            return self.whole(item, pos)
        return super().literal(item, pos)

    def trigger(self, part):
        replied = spec_lf_facts_request.replies(part)
        asked = replied or spec_lf_facts_request.requests(part)
        preds = {getattr(a, "pred", None) for a in part.body}
        if replied and preds & {"param", "noparam"} or not asked and spec_lf_option.PRED in preds:
            self.emit("unsaid", self.rid)
        return super().trigger(part)

    def whole(self, item, pos):
        """One fact of a whole condition: its form, its own things by their order and kind, and the line's things it
        names as the fact's terms."""
        own, named = {}, []

        def said(x):
            if isinstance(x, Ref):
                if x.name in own:
                    return own[x.name]
                term = self.term(x)
                if term not in named:
                    named.append(term)
                return "#%d" % named.index(term)
            if isinstance(x, Box):
                own.update({r.name: "own%d:%s" % (len(own) + n, r.kind) for n, r in enumerate(x.refs)})
            if is_dataclass(x):
                return "(%s)" % " ".join(said(getattr(x, f.name)) for f in fields(x))
            return "[%s]" % " ".join(said(i) for i in x) if isinstance(x, (tuple, list)) else repr(x)
        form = said(item)
        self.emit("whole", const(form), "pos" if pos else "neg", *named)


def _plain(item):
    """True of an atom a `no` is read of exactly: an attribute's listed value, a relation or a state."""
    return isinstance(item, Atom) and (item.pred in ("rel", "state")
                                       or item.pred == "attr" and not isinstance(item.args[2], Ref))


def states(ids, ident, form):
    """The facts, as clingo symbols, of each way through the line's `or` boxes."""
    found, choices = [], []
    while choices is not None:
        walk = State(ids, ident, choices)
        found.append([clingo.parse_term(f.rstrip(".")) for f in walk.run(form)])
        choices = next_choice(walk.taken, walk.options)
    return found


def _read(facts, name):
    """([(term, kind)], [(predicate, [argument])]) of one state: each role its facts name with its kind, its term given
    by `name`, two roles of one code one thing; and the facts."""
    code = {str(f.arguments[1]): str(f.arguments[2]) for f in facts if f.name == "named"}
    first, place, kinds, used = {}, {}, [], set()
    for f in facts:
        if f.name == "role":
            role = str(f.arguments[1])
            place[role] = name(first.setdefault(code.get(role, role), role))
            kinds.append((role, str(f.arguments[2])))

    def term(sym):
        if sym.type == clingo.SymbolType.Function and sym.arguments:
            return "%s(%s%s)" % (sym.name, ",".join(term(a) for a in sym.arguments),
                                 "," if not sym.name and len(sym.arguments) == 1 else "")
        if str(sym) in place:
            used.add(place[str(sym)])
        return place.get(str(sym), str(sym))
    said = [(f.name, [term(a) for a in f.arguments[1:]]) for f in facts if f.name not in SILENT]
    said += [("code", [place[r], c]) for r, c in code.items() if place[r] in used]
    return [(place[r], k) for r, k in kinds if place[r] in used], said


def _closed(domain):
    """{attribute: every value a thing may have of it} of each attribute whose values are a closed list: those listed,
    and none (`ABSENT`) but of a lifecycle, which always has a value."""
    listed, opened, moving = {}, set(), set()
    for f in domain:
        if f.startswith(("val(", "dense(", "trans(")):
            fact = clingo.parse_term(f.rstrip("."))
            args = [str(a) for a in fact.arguments]
            if fact.name == "val":
                listed.setdefault(args[1], []).append(args[2])
            elif fact.name == "dense":
                opened.add(args[0])
            else:
                moving.add(args[1])
    return {t: values + [ABSENT] * (t not in moving) for t, values in listed.items() if t not in opened}


def _split(said, closed):
    """The facts `said` of one state as one state for each value left of each attribute in `closed` that they say only
    what it is not; an attribute they leave no value is not split."""
    conds = [tuple(args) for p, args in said if p == "cond"]
    valued = {(x, t) for x, t, _, pol in conds if pol == "pos"}
    ways = []
    for x, t in dict.fromkeys((x, t) for x, t, _, _ in conds if t in closed and (x, t) not in valued):
        left = [v for v in closed[t] if (x, t, v, "neg") not in conds]
        if left:
            ways.append([("cond", [x, t, v, "pos"]) for v in left])
    return [said + list(way) for way in itertools.product(*ways)]


def _world(n, kinds, said, actors):
    """The facts of state number n of a line that may be covered, its things' `kinds` and what is `said` of them."""
    terms = {a for _, args in said for a in args}
    out = ["isa(%d,%s,%s)." % (n, x, k) for x, k in kinds + [(a, k) for a, k in actors if a in terms]]
    return out + ["f(%d,%s,(%s,))." % (n, p, ",".join(args)) if len(args) == 1 else
                  "f(%d,%s,(%s))." % (n, p, ",".join(args)) for p, args in said]


def _rule(n, w, i, facts):
    """`met(n,W,I)`, the state number n of W meets this state of I, and what the background reads of it."""
    kinds, said = _read(facts, lambda role: "V_" + role)
    body = ["isk(%d,%s,%s)" % (n, x, k) for x, k in kinds]
    for p, args in said:
        args = ["_" if p == "trig" and a == "any" else a for a in args]
        body.append("g(%d,%s,(%s%s))" % (n, p, ",".join(args), "," if len(args) == 1 else ""))
    out = ["asked(%s)." % k for _, k in kinds] + ["asked(%s)." % args[0] for p, args in said if p == "none"]
    out += ["asked(%s)." % a[5:-1] for p, args in said if p == "rnone" for a in args if a.startswith("kind(")]
    out += ["value(%s,%s)." % (args[1], args[2]) for p, args in said if p == "cond"]
    return out + ["met(%d,%s,%s) :- %s." % (n, const(w), const(i), ", ".join(body))]


def covering(root, pairs):
    """[(W, [I ...])] of `pairs`, the precedence pairs of the context at `root`, with only each If line I that covers
    W, and only each W one covers."""
    if not pairs:
        return []
    ctx = spec_context.load(root)
    rgl = spec_grammar4.load(root)[0]
    ids = spec_lf_ids.Ids(ctx.vocab, spec_rgl_vocab.lexicon(root), rgl.kinds)
    trees = {s.id: s.tree for s in ctx.statements}
    read = {i: states(ids, i, spec_lf.form(rgl, trees[i])) for w, over in pairs for i in [w] + over}
    actors = [tuple(str(a) for a in clingo.parse_term(f.rstrip(".")).arguments) for f in ctx.domain
              if f.startswith("akind(")]
    program, of = [f for f in ctx.domain if f.startswith("sub(")], {}
    closed = _closed(ctx.domain)
    for w, over in pairs:
        for kinds, said in (_read(facts, lambda role: role) for facts in read[w]):
            for state in _split(said, closed):
                n = len(of)
                of[n] = w
                program += _world(n, kinds, state, actors)
                program += [line for i in over for facts in read[i] for line in _rule(n, w, i, facts)]
    ctl = clingo.Control(["--warn=none"])
    ctl.add("base", [], "\n".join(program) + BACKGROUND)
    ctl.ground([("base", [])])
    with ctl.solve(yield_=True) as handle:
        met = {(s.arguments[0].number, s.arguments[2].string) for m in handle for s in m.symbols(shown=True)}
    found = [(w, [i for i in over if all((n, i) in met for n, of_w in of.items() if of_w == w)]) for w, over in pairs]
    return [(w, over) for w, over in found if over]
