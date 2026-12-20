"""The comparison of a condition of a line form (composition r34, r38), by the comparison slot of spec_compose_form's
`CONDITION` and the slots after it, each with what it accepts (`comparisons`), which spec_compose_slots lists and a
refusal names:

- `SETS`, the thing's value one of or none of the values the value slot holds a list of (value-set);
- `ORDERED`, its value of an attribute with a value order after or before the value the compared thing has of it
  (value-compare): "the size of an item is after the size of another item", another one of the thing's own kind;
- `COUNTS`, its number against the count slot's: beside a state, a member or a container how many of it the condition
  holds of, "at least two items are in an epic" (count), else how many there are, "the number of items whose status is
  `ready` is more than ten" (number-of).

A negated condition takes after and before alone: the language negates neither a list of values nor a number. A count
takes the determiner's place, so a thing with a determiner, or an attribute of it, is not counted."""
import spec_lf_order
import spec_rgl
from spec_compose_facts import ANY, PLAIN, Picked, held_of
from spec_compose_form import PICKS, refuse
from spec_compose_picked import DETERMINERS
from spec_compose_request import Request
from spec_rgl_np import NUMBERS

SETS = {"one of": "IsOneOf", "none of": "IsNoneOf"}
ORDERED = {"after": "After", "before": "Before"}
COUNTS = {"more than": ("Count_OpMore", "MoreThan"), "fewer than": ("Count_OpLess", "FewerThan"),
          "at most": ("Count_OpAtMost", "AtMost"), "at least": ("Count_OpAtLeast", "AtLeast"),
          "exactly": ("Count_OpIs", "Exactly")}


class Comparing(Request):
    """The comparisons of one form over the vocabulary of `root`."""

    def compared_things(self, slots):
        """`things`, and those the comparison that `slots` hold may be of beside them: any may be counted, and one with
        an attribute of a value order compared."""
        op = held_of([*ORDERED, *COUNTS], self.text(slots[4]))
        things = set(self.things())
        return [k for k in self.vocab.kinds
                if k in things or op in COUNTS or (op in ORDERED and self.attributes_of(k, ordered=True))]

    def comparisons(self, slots, thing):
        """(the comparisons a thing, or any with None, takes beside what the other `slots` hold, whether one of them is
        required: where the form compares the thing with another, with a count or with several values)."""
        about, _, negation, word, comparison, value, compared, count, *states = slots
        given = any(slot in self.form for slot in states)
        negated = negation in self.form

        def every(ordered):
            entries = self.attributes(ordered) if thing is None else self.attributes_of(thing, ordered).values()
            return [t for t, _, _ in entries]
        held = None if comparison in self.form else held_of([t.term for t in every(False) + every(True)], self.text(word))

        def has(ordered):
            return [t for t in every(ordered) if held in (None, t.term)]
        fits = []
        if not given and not negated and any(len(t.values) > 1 for t in has(False)):
            fits += SETS
        if not given and has(True):
            fits += ORDERED
        if not negated and word not in self.form and PICKS[about][0] not in self.form:
            fits += COUNTS
        if comparison in self.form:
            return fits, False
        takes = (ORDERED if compared in self.form else COUNTS if count in self.form
                 else SETS if len(self.each(value)) > 1 else ())
        needed = [one for one in fits if one in takes]
        return needed or fits, bool(needed)

    def sets_of(self, thing):
        """[(attribute, its values)] of those a thing, or any with None, has of several values."""
        entries = self.attributes() if thing is None else self.attributes_of(thing).values()
        return [(t.term, list(t.values)) for t, _, _ in entries if len(t.values) > 1]

    def among(self, slots, entries):
        """(those of `entries`, (attribute, values) pairs, that have each value the value slot holds, the values, what it
        accepts of the first it does not accept or of the last, whether it accepts them all, two at least)."""
        word, value = slots[3], slots[5]
        held = held_of([w for w, _ in entries], self.text(word))
        entries, found = [(w, vs) for w, vs in entries if held in (None, w)], []
        several = self.each(value)
        for one in several + [None] * (2 - len(several)):
            accepted = [v for _, vs in entries for v in vs if v not in found]
            took = held_of(accepted, one)
            if took is None:
                return entries, found, accepted, False
            found.append(took)
            entries = [(w, vs) for w, vs in entries if took in vs]
        return entries, found, accepted, True

    def one_of(self, slots, op, thing, owner, picked):
        """"the T of x is one of v or w", or "is not v or w"."""
        sets = self.sets_of(thing)
        word = self.pick(slots[3], [w for w, _ in sets], optional=True)
        entries, values, accepted, whole = self.among(slots, sets)
        if not whole:
            several = self.each(slots[5])
            refuse(slots[5], several[len(values)] if len(values) < len(several) else None, accepted)
        if word is None and len(entries) > 1:
            refuse(slots[3], None, [w for w, _ in entries])
        _, T, kind = self.attributes_of(thing)[entries[0][0]]
        *more, last = [("%s_v_%s" % (T, spec_rgl.slug(v)),) for v in values]
        tree = (T + "_Vals2", more.pop(), last)
        for one in reversed(more):
            tree = (T + "_ValsMore", one, tree)
        image = self.image(T, thing, kind, owner, picked)
        self.say_picked(thing, owner, picked)
        return ("%s_%s" % (T, SETS[op]), image, tree)

    def image(self, T, thing, kind, owner=None, picked=PLAIN):
        """"the T of x"."""
        return ("%s_Of_%s" % (T, spec_rgl.kid(kind)), self.noun(thing, kind, owner=owner, picked=picked))

    def comparables(self, thing):
        """[(attribute, [each other thing whose value of it has the value order a thing's has])]."""
        found = []
        for word, (t, _, _) in self.attributes_of(thing, ordered=True).items():
            same = [k for other, _, ks in self.attributes(ordered=True) for k in ks
                    if other.term == word and spec_lf_order.same(other) == spec_lf_order.same(t)]
            found.append((word, [other for other in self.of_kinds(same) if spec_lf_order.same(
                self.attributes_of(other, ordered=True)[word][0]) == spec_lf_order.same(t)]))
        return found

    def after(self, slots, op, thing, owner, picked, pol):
        """"the T of x is (not) after the T of y"."""
        words, others, shared = self.narrowed(self.comparables(thing), self.text(slots[3]), self.text(slots[6]))
        word = self.pick(slots[3], words, optional=not shared)
        other = self.pick(slots[6], others)
        word = word or next(w for w, them in self.comparables(thing) if other in them)
        (_, T, kind), (_, U, theirs) = (self.attributes_of(x, ordered=True)[word] for x in (thing, other))
        mine = self.image(T, thing, kind, owner, picked)
        self.say_beside(owner, picked)
        them = PLAIN
        if other == thing:      # the one is another than the other, whichever of the two the line says so
            them = Picked("DetThe" if picked.det in (DETERMINERS["another"], DETERMINERS["different"]) else "DetAnother")
        yours = self.image(U, other, theirs, picked=them)
        self.say_condition(thing, owner, picked, other)
        return (T + "_CmpT" + ("" if T == U else "_" + U), (pol,), mine, (ORDERED[op],), yours)

    def numbers(self, counting):
        """What the count slot accepts: a number word, and any code where the condition says the number alone."""
        return [*NUMBERS, *([] if counting else [ANY])]

    def count(self, slots, op):
        """The determiner "at least two"."""
        n = NUMBERS.index(self.pick(slots[7], self.numbers(True))) + 1
        return ("DetCount", (COUNTS[op][1],), ("Many%d" % n,))

    def number_of(self, slots, op, thing, owner, picked):
        """"the number of Ks is at least n", which names nothing after it."""
        held = self.pick(slots[7], self.numbers(False))
        n = ("Count_%d" % (NUMBERS.index(held) + 1),) if held in NUMBERS else ("Count_Code", ("CodeLit", held))
        counted = (spec_rgl.kid(thing) + "_NumberOf", self.common(thing, owner, picked))
        return ("Count_Cmp", counted, (COUNTS[op][0],), n)
