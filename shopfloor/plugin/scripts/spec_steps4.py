"""A codified-2 group's requirements as Gherkin steps, read off their logical forms (the CNL 4 design, section 7.4;
I14a), the one meaning `model logic` reads (spec_lf), in the step grammar 4's trees (spec_rgl_steps).

- Givens: what the While and Where parts say, then what the trigger says of its referents besides its event, each a
  condition (`SCond`), a referent brought in at its first mention (`K_Given`, "a stage s1"), then each referent the
  event names not yet brought in (b263); a `not` with no referents of its own is its condition negated; "has no T"
  spec_lf_values' Given. When: the trigger's event (`STrig`), a request with its parameters (spec_steps4_request).
- Thens: each act of the response in the present (`S_Does`; setting an attribute spec_lf_set's), its polarity kept:
  "change nothing" is "changes nothing", a `not` over an act on a referent of its own "does not V a K"; a condition of
  the response a condition, a row's atom its frame ("the session s1 has the worktree w1", "the worktree w1 holds the
  file f1"), what is said of a thing after the act that brings it in (spec_steps4_boxes' `order`, b268). An `every`
  box gives two Ks, so the line is not met vacuously (R6): each brought in by a Given with its
  restrictor, its scope's Thens said of each (b221), and a counter-example (spec_steps4_counter, b273); each
  referent of a response with "two Ks", and a held thing only described with its holder ("print a worktree that
  holds a file"), brought in before the When (b273, b286). An act a universal condition entails (`entailed`, by its number
  as spec_lf_facts numbers acts, "change nothing" one) is left out, `# entailed: <premise>` in its place.
Givens and the When are the first requirement's; a later one's While and trigger referent of a kind is the first
one's of that kind and rank. A referent is named by its kind's first letter and a count, in order of first mention;
an actor by its fun, a code by the slot's `K_Code`, the run's own thing by `K_This`. Two referents `distinct`
("another K", "two Ks", b240) are two instances of two names, which says they differ; a trigger of one act on each of
two Ks a When each. A construct with no step (`only`, a count, `or`, the atom of a row whose word is neither `of` nor
`in`, a negated restriction, a line of "may", "always" or "never" but spec_steps4_invariant's) is a TraceError.
"""
import spec_lf
import spec_lf_compare
import spec_lf_core
import spec_lf_distinct
import spec_lf_exist
import spec_lf_option
import spec_lf_order
import spec_lf_ordered
import spec_lf_set
import spec_lf_values
import spec_rgl
import spec_steps4_boxes as boxes
import spec_steps4_bring as bring
import spec_steps4_counter as counter
import spec_steps4_invariant as invariant
import spec_steps4_request as request
from spec_lf_core import Atom, Box

kid, TraceError, subst = spec_rgl.kid, boxes.TraceError, boxes.subst


class Reader:
    """One scenario read into step trees: the referents' names and the words' funs."""

    def __init__(self, vocab, choices=(), asks=None):
        self.vocab, self.names, self.counts, self.shared, self.known = vocab, {}, {}, {}, set()
        self.brought = []       # the Givens of the response's boxes: each K brought in, its restrictor
        self.dets, self.images, self.cns = {}, {}, {}     # "no K", "the T of x", a K's own noun (b716)
        self.numbers, self.counted = {}, {}     # a printed number's `number` box (b240); a counted K's (b273)
        self.arguments, self.asks = {}, dict(asks or {})     # an option's argument (b240); a request's asker (b728)
        self.choices, self.taken, self.options = list(choices), [], []      # the case of each `or` box
        self.pre = []           # the first line's While, Where and trigger parts: what a value Given meets
        self.actors = vocab.funs()

    # --- referents ---------------------------------------------------------------------------------------------
    def bind(self, refs, n):
        """Name a requirement's While and trigger referents, a later requirement's as the first's of its kind and
        rank; `n` is the requirement's place in its group."""
        rank = {}
        for r in refs:
            if r.origin not in ("while", "trigger"):
                continue
            rank[r.kind] = rank.get(r.kind, 0) + 1
            key = (r.kind, rank[r.kind])
            if n and key in self.shared:
                self.names[r] = self.shared[key]
            else:
                self.shared.setdefault(key, self.name(r))

    def pick(self, n):
        """The case this scenario takes of an `or` box of `n` cases."""
        c = self.choices[len(self.taken)] if len(self.taken) < len(self.choices) else 0
        self.taken.append(c)
        self.options.append(n)
        return c

    def bring_in(self, ref):
        """A response's referent brought in by a Given, once."""
        if ref not in self.known:
            self.known.add(ref)
            self.brought.append((kid(ref.kind) + "_Given", (kid(ref.kind) + "_n",), ("NameLit", self.name(ref))))

    def name(self, ref):
        if ref not in self.names:
            letter = ref.kind[0].lower()
            self.counts[letter] = self.counts.get(letter, 0) + 1
            self.names[ref] = "%s%d" % (letter, self.counts[letter])
        return self.names[ref]

    def np0(self, ref):
        """(kind, the K_NP0 tree) of a referent that is no code."""
        if ref.origin == "constant" and ref.value in self.actors:
            fun, k = self.actors[ref.value]
            return k, (fun,)
        K = kid(ref.kind)
        if ref.origin == "indexical":
            return ref.kind, (K + "_This", (K + "_n",))
        return ref.kind, (K + "_Inst", (K + "_n",), ("NameLit", self.name(ref)))

    def np(self, ref, slot, a=False):
        """The `K_NP` tree of a referent in a slot of kind `slot`; with `a`, "a K" of its kind."""
        S = kid(slot)
        if ref in self.images or ref in self.numbers or ref in self.counted:
            return boxes.np_image(self, ref, slot)
        if ref in self.dets:
            a = self.dets[ref]
        if request.np(ref, slot, self):     # "the text", a parameter a response names (§5.1); a reply's request
            return request.np(ref, slot, self)
        if not a and ref.origin in ("constant", "parameter") and ref.value not in self.actors:
            return (S + "_Code", ("CodeLit", ref.value))
        det = a if isinstance(a, str) else "DetA"
        k, tree = (ref.kind, (kid(ref.kind) + "_Det", (det,), self.cns.get(ref) or (kid(ref.kind) + "_UseN", (
            kid(ref.kind) + "_n",)))) if a else self.np0(ref)
        if slot not in self.vocab.ancestors(k):
            raise TraceError("no step of a %s in a slot of %s" % (k, slot))
        return (S + "_Simple", tree) if k == slot else ("%s_Up_%s" % (kid(k), S), tree)

    def arg(self, ref, slot, a=False):
        return (kid(slot) + "_One", self.np(ref, slot, a))

    # --- atoms -------------------------------------------------------------------------------------------------
    def frame(self, verb, sense, roles):
        """(fun, subject kind, the slot kinds) of the frame an atom's roles read: of two frames of the same role
        labels, the one its referents' kinds pick (b236), else the first."""
        seen, found = 0, []
        for n, v in enumerate(self.vocab.verbs, 1):
            seen += v.term.term == verb
            if v.term.term != verb or seen != sense:
                continue
            for m, (subject, pieces) in enumerate(v.frames, 1):
                labels = [(" ".join(w) or "object") if k is not None else " ".join(w) for w, k in pieces]
                if labels == spec_lf_option.labels(roles):     # a slot of several options one label (b240)
                    found.append(("e_%s_%s_%d_%d" % (spec_rgl.slug(verb), v.aspect, n, m), subject,
                                  [k for _, k in pieces if k is not None]))
        if not found:
            raise TraceError("no frame of %s" % verb)
        return next((f for f in found if boxes.fits(self.vocab, f, roles)), found[0])

    def clause(self, atom, a=()):
        """(subject kind, the subject's argument, the verb phrase) of an event or state atom; the referents in `a`
        said "a K"."""
        verb, sense, roles = atom.args[-3:]
        fun, subject, slots = self.frame(verb, sense, roles)
        refs = spec_lf_option.slots(roles)
        if any(getattr(r, "kind", None) == "thing" and r in a for r in refs) and verb == "change" and len(refs) == 1:
            vp = (fun, ("k_thing_One", ("k_thing_Nothing",)))
        else:     # a run's options as the line says them (b240)
            vp = (fun,) + tuple(spec_lf_option.slot_arg(self, r, k) or self.arg(r, k, r in a) for r, k in zip(refs, slots))
        return subject, self.arg(roles[0][1], subject), vp

    def cond(self, item, pos=True):
        """The `Cond` tree of a state or attribute atom."""
        pol = ("PPos",) if pos else ("PNeg",)
        if item.pred == "state":
            subject, s, vp = self.clause(item)
            return (kid(subject) + "_Holds", pol, s, vp)
        if item.pred == "attr" and item.args[2] == spec_lf_values.NONE:     # "has no T" (b240)
            return spec_lf_values.given(self, item, pos)
        if item.pred == "attr" and not hasattr(item.args[2], "kind"):
            x, term, value = item.args
            for n, (t, kinds) in enumerate(self.vocab.attributes, 1):
                k = next((k for k in kinds if k in self.vocab.ancestors(x.kind)), None)
                if t.term == term and k is not None:
                    T = "t_%s_%d" % (spec_rgl.slug(term), n)
                    if self.dets.get(x) == "DetNo":
                        return boxes.none_whose(self, x, T, pol, ("%s_v_%s" % (T, spec_rgl.slug(value)),))
                    owner = ("%s_Of_%s" % (T, kid(k)), self.np(x, k))      # the full form (b257)
                    if value not in t.values:       # a code no entry lists: a text's value (b413)
                        return (T + "_IsCodeOf", pol, owner, ("CodeLit", value))
                    return (T + "_IsOf", pol, owner, ("%s_v_%s" % (T, spec_rgl.slug(value)),))
        if item.pred == "rel":
            return self.row(item.args, pol)
        if item.pred == spec_lf_exist.PRED:     # "the file f1 exists" (b240)
            return spec_lf_exist.given(self, item, pos)
        if item.pred == "cmp" and len(item.args) == 4:      # an attribute's value compared (b240)
            return spec_lf_order.given(self, item)
        raise TraceError("no step of %s" % spec_lf.atom(item))

    def row(self, args, pol):
        """The `Cond` tree of a row's atom (word, y, x): "x has y" of a row `K | of | S`, "x holds y" of `K | in | S`,
        "y is <word> x" of any other word (spec_rgl_steps' `r<n>_<word>_Is`, b197)."""
        word, y, x = args
        ys, xs = set(self.vocab.ancestors(y.kind)), set(self.vocab.ancestors(x.kind))
        for n, (k1, w, k2) in ((n, r) for n, r in enumerate(self.vocab.rows, 1) if r[1] == word):
            if k1 in ys and k2 in xs and word not in ("of", "in"):
                return ("r%d_%s_Is" % (n, spec_rgl.slug(word)), pol, self.arg(y, k1), self.arg(x, k2))
            if k1 in ys and k2 in xs:
                frame = "r%d_%s_%s" % (n, spec_rgl.slug(word), "Has" if word == "of" else "Holds")
                return (kid(k2) + "_Holds", pol, self.arg(x, k2), (frame, self.arg(y, k1)))
        raise TraceError("no step of %s(%s, %s)" % (word, y.name, x.name))

    def given(self, item, pos=True):
        """The Given steps of a condition, each referent it mentions first brought in."""
        if isinstance(item, Box):
            return boxes.given(self, item, pos)
        if item.pred == spec_lf_option.PRED:     # an option's argument, said with it in the When (b240)
            return spec_lf_option.given(self, item)
        if item.pred == spec_lf_compare.PRED:     # each thing's value (b275)
            return spec_lf_compare.given(self, item)
        if boxes.image(self, item) or item.pred == spec_lf_distinct.PRED:      # two names are two things (b240)
            return []
        cond = self.cond(item, pos)
        return self.introduce(item) + [("SCond", cond)]

    def introduce(self, item):
        """The `K_Given` of each While or trigger referent an atom mentions first (b263)."""
        new = [r for r in mentioned(item) if r.origin in ("while", "trigger") and r not in self.known
               and not any(r in s for s in (self.dets, self.images, self.numbers))]
        self.known.update(new)
        return [(kid(r.kind) + "_Given", (kid(r.kind) + "_n",), ("NameLit", self.name(r))) for r in new]

    def acts(self, body, pos=True):
        """[(act number or None, Then tree)] of a response's items, numbered as spec_lf_facts numbers its acts."""
        out = []
        for item in boxes.order(body):     # what is said of a thing after the act that brings it in (b268)
            if isinstance(item, Atom) and item.pred in ("event", spec_lf_set.PRED, request.PRED):
                out.append((True, request.then(self, item, body, pos) or self.does(item, pos)))     # b543
            elif isinstance(item, Atom) and item.pred in (spec_lf_distinct.PRED,) + request.PARAMS:     # b240
                continue
            elif isinstance(item, Atom) and not boxes.image(self, item):
                out.append((None, ("SCond", self.cond(item, pos))))
            elif isinstance(item, Atom):
                continue
            elif spec_lf_ordered.held(item):     # three members of a collection in order (b275, b334)
                out += spec_lf_ordered.then(self, item, body)
            elif item.op == "not" and len(item.body) == 1 and isinstance(item.body[0], Atom) and \
                    item.body[0].pred in ("event", spec_lf_set.PRED):
                out.append((True, self.does(item.body[0], not pos, set(item.refs))))
            elif item.op == "not" and not item.refs and not boxes.restriction(item):
                out += self.acts(item.body, not pos)
            elif item.op == "every" and pos and spec_lf_ordered.of(item):     # three members in order (b275)
                out += spec_lf_ordered.every(self, item)
            elif item.op == "every" and pos:     # two members and a counter-example (b273)
                out += counter.each(self, item)
            else:
                out += boxes.acts(self, item, pos, body)
        return out

    def does(self, atom, pos, a=()):
        if atom.pred == spec_lf_set.PRED:     # "`work` sets the status of the stage s2 to `done`" (b216)
            found = spec_lf_set.then(self, atom, pos)
            if found is None:
                raise TraceError("no step of %s" % spec_lf.atom(atom))
            return found
        subject, s, vp = self.clause(atom, a)
        nothing = vp[1:] == (("k_thing_One", ("k_thing_Nothing",)),)
        return (kid(subject) + "_Does", ("PPos",) if pos or nothing else ("PNeg",), s, vp)


def mentioned(item):
    out = []
    for x in item.args:
        for r in (x if isinstance(x, tuple) else (x,)):
            r = r[1] if isinstance(r, tuple) and len(r) == 2 else r
            if hasattr(r, "origin") and r not in out:
                out.append(r)
    return out


def cases(vocab, forms, entailed=None, asks=None):
    """[[(keyword, tree)]] of one group, a scenario a case of its `or` boxes (codified-1's R#n); `asks` the askers."""
    out, seq = [], []
    while seq is not None:
        r = Reader(vocab, seq, asks)
        out.append(read(vocab, forms, entailed, r))
        seq = spec_lf_core.next_choice(r.taken, r.options)
    return out


def read(vocab, forms, entailed=None, r=None):
    """[(keyword, tree)] of one group, `forms` the (requirement id, Form) of each of its requirements in order;
    `entailed` gives {requirement id: {act number: the comment's premise}}, an act left out with ("#", comment); `r`
    the Reader of the case it takes, the first by default."""
    r, givens, when, thens = r or Reader(vocab), [], [], []
    for n, (ident, form) in enumerate(forms):
        if form.modality != "shall":    # a permission obliges nothing, a necessity has no trigger (I17): an invariant
            givens, thens = invariant.read(r, form, n, givens, thens)     # has its world (i1702), else a TraceError
            continue
        r.bind([x for p in form.parts for x in p.refs], n)
        if n == 0:
            r.pre = [i for p in form.parts if p.op in ("while", "where", "when", "if") for i in p.body]
        number, gone = 0, (entailed or {}).get(ident, {})
        for part in form.parts:
            if part.op in ("while", "where") and n == 0:
                givens += [g for item in part.body for g in r.given(item)]
            elif part.op in ("when", "if") and n == 0:     # a When each event, a request with its parameters
                found = request.trigger(r, part)
                givens, when = givens + found[0], when + found[1]
            elif part.op == "response":
                body = request.answered(r, bring.bring_response(r, part))     # Givens (b273, b286, b416, i1272)
                for act, tree in r.acts(body):
                    number += act is True
                    thens.append(("#", "entailed: %s" % gone[number]) if act and number in gone else ("then", tree))
            elif part.op not in ("while", "where", "when", "if"):
                raise TraceError("no step of %s" % part.op)
    out = [("given", g) for g in dict.fromkeys(givens + r.brought)] + [("when", w) for w in when]
    return out + list(dict.fromkeys(thens))
