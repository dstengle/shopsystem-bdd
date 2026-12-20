"""How a thing of a line form is picked out (composition r31-r33): its determiner and a relative clause on it, off the
slots of spec_compose_form's `PICKS` beside the thing's own (`picked_out`), each with what it accepts (`picks`), which
spec_compose_slots lists and a refusal names.

The determiner is one of `DETERMINERS`: "the" only of a thing the line has named, or of one with an owner; "another"
and "different" only of one it has named, the one this is another than; and neither "every" nor "two" of a trigger's
object or second object, since a request acts on one thing, nor "two" of an owner, since "the item of two epics" names
no one item. The clause is "whose T is v", of an attribute of the thing, or a relation of the thing with another, by a state verb of one
object or a relation row of the model: the thing its subject ("that holds an item", `hold`), or the other's ("that an
epic holds", `held by`). A thing with an owner takes no clause: after "the item of an epic" it would be read of the
epic, so the owner takes it, and only one its thing has not too, which would read of either.

What "no", "every" or "one" picks out is named inside its own clause alone, and so are its owner and the thing its
clause names, so the line has not named them after it; "two items" names neither of the two, yet a third may be
another (`say_picked`)."""
import spec_frames
import spec_rgl
import spec_rgl_rel
from spec_compose_facts import PLAIN, Picked, held_of
from spec_compose_form import OWNED, PICKS, TRIGGER, Form, beside, refuse

DETERMINERS = {"a": "DetA", "the": "DetThe", "no": "DetNo", "every": "DetEvery", "another": "DetAnother",
               "different": "DetDifferent", "one": "DetOne", "two": "DetTwo"}
BOXING = ("DetNo", "DetEvery", "DetOne")     # spec_lf_read's R2: what each names is named inside its box alone


class Picking(Form):
    """The things of one form over the vocabulary of `root`, as its slots pick them out."""

    def __init__(self, root, form):
        super().__init__(root, form)
        self.paired = set()     # the kinds of "two Ks" the line has named: "the K" names neither

    def say(self, *things):
        self.said.update(t for t in things if t is not None)

    def determiners(self, what, thing, owned):
        """The determiners of a thing the slot `what` holds, `owned` with an owner."""
        if thing not in self.vocab.kinds:
            return []

        def has(named):
            return any(thing in self.vocab.ancestors(k) for k in named if k in self.vocab.kinds)
        refused = {"every", "two"} if what in (TRIGGER[2], TRIGGER[4]) else {"two"} if what in OWNED else set()
        if not (owned or has(self.said) or thing in self.vocab.this):
            refused.add("the")
        if not has(self.said | self.paired):
            refused |= {"another", "different"}
        return [word for word in DETERMINERS if word not in refused]

    def relations(self, thing):
        """{a relation's word: {the other thing: (the thing's kind there, the other's, the state's fun, whether the thing
        is its subject)}} of what may relate a thing to another, the kinds nearest the thing first."""
        rows = []
        for f in self.frames("state", lambda v, after: True):
            if f.object is None or f.second is not None:
                continue
            rows.append((f.verb, f.subject, f.object, f.fun, True, f.only))
            numbers = f.fun.rsplit("_", 2)[1:]
            if spec_rgl_rel.gapped("", f.entry.frames[int(numbers[1]) - 1][1]):
                rows.append((spec_frames.participle(f.entry.term) + " by", f.object, f.subject,
                             "g_%s_%s_%s_1" % (spec_rgl.slug(f.verb), *numbers), False, f.only))
        for row in dict.fromkeys(self.vocab.rows):
            n, (k1, word, k2) = self.vocab.rows.index(row) + 1, row
            if word == "of":
                rows += [("have", k2, k1, "r%d_of_Has" % n, True, ""), ("had by", k1, k2, "r%d_of_Gap" % n, False, "")]
            elif word == "in":
                rows += [("hold", k2, k1, "r%d_in_Holds" % n, True, ""), ("in", k1, k2, "r%d_in_In" % n, True, ""),
                         ("held by", k1, k2, "r%d_in_Gap" % n, False, "")]
        above, found = self.above(thing), {}
        for word, mine, theirs, fun, subject, only in sorted((r for r in rows if r[1] in above),
                                                             key=lambda r: above.index(r[1])):
            for other in self.of_kinds([theirs]):
                if only in ("", thing if subject else other):
                    found.setdefault(word, {}).setdefault(other, (mine, theirs, fun, subject))
        return found

    def related(self, thing, other, relation):
        """The clause "that Vs x" or "that x Vs" on a thing's noun, x said as the line has named it by then."""
        mine, theirs, fun, subject = relation
        O, S = spec_rgl.kid(mine), spec_rgl.kid(theirs)

        def clause(cn):
            x = self.arg(other, theirs)
            rs = ((O + "_Rel", ("PPos",), (fun, x)) if subject
                  else ("%s_Gapped_%s" % (S, O), ("PPos",), x, (fun,)))
            return spec_rgl_rel.rel_cn(thing, mine, cn, rs)
        return clause

    @staticmethod
    def narrowed(entries, word, value, certain=True):
        """(the attributes, the values, whether the attribute must be said) that `entries`, (attribute, values) pairs,
        leave to a slot of each, `word` and `value` what they hold or None: the value narrowed to the attribute held,
        the attribute to those that share the value held, where the thing they are of is `certain`."""
        words = [w for w, _ in entries]
        held = held_of(words, word)
        values = [v for w, vs in entries if held in (None, w) for v in vs]
        sharing = [w for w, vs in entries if held_of(values, value) in vs]
        shared = certain and len(sharing) > 1
        return (sharing if shared and word is None else words), values, shared

    def whose(self, thing, within=None):
        """[(attribute, its values)] that a clause on a thing may say, but those of `within`, the thing it owns."""
        theirs = {} if within is None else self.attributes_of(within)
        mine = [(word, [v for v in t.values if word not in theirs or v not in theirs[word][0].values])
                for word, (t, _, _) in self.attributes_of(thing).items()]
        return [(word, values) for word, values in mine if values]

    def related_by(self, thing, within=None):
        """{relation: [the things it may relate a thing to]}, but those it relates `within`, the thing it owns, to."""
        theirs = {} if within is None else self.relations(within)
        mine = {word: [other for other in others if other not in theirs.get(word, ())]
                for word, others in self.relations(thing).items()}
        return {word: others for word, others in mine.items() if others}

    def picks(self, what, thing, owner=None, within=None, n=0):
        """(slot, the elements it accepts, whether it is required) of each slot that picks out a thing with an owner or
        None, or itself the owner of `within`, the `n`th the slot `what` holds, None for none: the clause by its
        attribute or its relation, the first the form has."""
        if what not in PICKS:
            return
        det, word, value, relation, other = PICKS[what]
        yield det, self.determiners(what, thing, owner is not None), False
        free = thing in self.vocab.kinds and owner is None
        whose = any(self.at(slot, n) is not None for slot in (word, value))
        relates = not whose and any(self.at(slot, n) is not None for slot in (relation, other))
        words, values, shared = self.narrowed(self.whose(thing, within) if free and not relates else [],
                                              self.at(word, n), self.at(value, n))
        yield word, words, shared
        yield value, values, whose
        related = self.related_by(thing, within) if free and not whose else {}
        yield relation, list(related), relates
        yield other, related.get(held_of(related, self.at(relation, n)), []), relates

    def picked(self, what, thing, owner=None, within=None, n=0):
        """The Picked of a thing by the slots beside `what`, each held to what it accepts."""
        if all(self.at(slot, n) is None for slot in PICKS.get(what, ())):
            return PLAIN
        held = []
        for slot, accepted, required in self.picks(what, thing, owner, within, n):
            one = self.at(slot, n)
            held.append(self.take(slot, one, accepted) if required or one is not None else None)
        det, word, value, relation, other = held
        clause = None
        if value:
            of = self.attributes_of(thing)
            T = next(T for w, (t, T, _) in of.items() if word in (None, w) and value in t.values)
            v = ("%s_v_%s" % (T, spec_rgl.slug(value)),)

            def clause(cn):
                return spec_rgl_rel.whose_value(self.vocab, thing, T, ("PPos",), cn, v)
        elif relation:
            clause = self.related(thing, other, self.relations(thing)[relation][other])
        return Picked(DETERMINERS.get(det), clause, other)

    def picked_out(self, what, of, thing, owner, n=0):
        """The Picked of a thing and of its owner, by the slots beside `what` and `of`."""
        mine = self.picked(what, thing, owner, n=n)
        return mine._replace(of=self.picked(of, owner, within=thing, n=n))

    def owned(self, what, of, things):
        """[(thing, its owner or None, its Picked)] of `things`, by the owner slot beside theirs and those that pick
        them out, each as the line has named the ones before it."""
        for slot in (of, *beside(what), *beside(of)):
            for extra in self.each(slot)[len(things):]:
                refuse(slot, extra, [])
        before, out = self.named(), []
        for n, thing in enumerate(things):
            held = self.at(of, n)
            owner = None if held is None else self.take(of, held, self.owners(thing))
            out.append((thing, owner, self.picked_out(what, of, thing, owner, n)))
            self.say_picked(*out[-1])
        self.name_again(before)
        return out

    def named(self):
        return set(self.said), set(self.paired)

    def name_again(self, before):
        """What the line has named put back as `named` gave it."""
        self.said, self.paired = set(before[0]), set(before[1])

    @staticmethod
    def boxed(picked):
        """Whether a thing is named inside its clause alone, by its determiner, as any count is, or by its owner's."""
        return any(isinstance(det, tuple) or det in BOXING for det in (picked.det, (picked.of or PLAIN).det))

    def say_beside(self, owner, picked):
        """Say what is named with a thing: its owner, and the things the two's clauses name."""
        if self.boxed(picked):
            return
        self.say_one(owner, picked.of or PLAIN)
        self.say(picked.related, (picked.of or PLAIN).related)

    def say_picked(self, thing, owner, picked):
        """Say a thing as it is picked out, with its owner."""
        self.say_beside(owner, picked)
        if not self.boxed(picked):
            self.say_one(thing, picked)

    def say_one(self, thing, picked):
        if picked.det == DETERMINERS["two"]:
            self.said -= set(self.above(thing))
            self.paired.add(thing)
        else:
            self.say(thing)
