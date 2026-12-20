"""The order of a thing a response acts on in a line form (composition r35, r37): ", ordered by status, in ascending
order", by the slots of spec_compose_form's `ORDERS` beside the thing's, an attribute and a direction, each with what it
accepts (`orders`), which spec_compose_slots lists and a refusal names.

"every item" is ordered by an attribute of an item (order-by-every), and "an epic", one thing that holds others by a
relation row `in` of the model, by an attribute of what it holds (order-by); the attribute is one with a value order. A
thing with no determiner whose held attribute orders every one alone takes "every" and no other determiner (`picks`).
"no", "one" and "two" take no order, and nor does an act the line forbids, where the language reads none."""
import spec_rgl
from spec_compose_facts import bare, held_of
from spec_compose_form import NEGATION, ORDERS, PICKS, refuse
from spec_compose_picked import Picking

DIRECTIONS = {"ascending": "Ascending", "descending": "Descending"}
EVERY = "every"
OF_ONE = (None, "a", "the", "another", "different")     # the determiners of a thing ordered by what it holds


class Ordering(Picking):
    """The things of one form over the vocabulary of `root`, as its slots pick them out and order them."""

    def orderings(self, thing, det):
        """{attribute: (the order's fun, whether it takes the common noun)} of a thing with the determiner `det`, but an
        attribute that reads two ways: of every one and of what each holds, or of two things it holds."""
        if thing not in self.vocab.kinds or self.form.get(NEGATION) is not None:
            return {}
        held = {}
        for n, (member, word, holder) in enumerate(self.vocab.rows, 1):
            if word == "in" and holder == thing:
                for attribute, (_, T, _) in self.attributes_of(member, ordered=True).items():
                    held.setdefault(attribute, []).append(("r%d_in_By_%s" % (n, T), False))
        if det == EVERY:
            return {word: ("%s_%s_Every" % (T, spec_rgl.kid(thing)), True)
                    for word, (_, T, _) in self.attributes_of(thing, ordered=True).items() if word not in held}
        return {word: funs[0] for word, funs in held.items() if len(funs) == 1 and det in OF_ONE}

    def determiner(self, what, n):
        held = self.at(PICKS[what][0], n)
        return None if held is None else bare(held)

    def lacks_every(self, what, thing, n):
        """Whether the `n`th thing of the slot `what` has no determiner, and its order's attribute orders every one
        alone."""
        if what not in ORDERS or self.determiner(what, n) is not None:
            return False
        word = self.at(ORDERS[what][0], n)
        return (held_of(self.orderings(thing, None), word) is None
                and held_of(self.orderings(thing, EVERY), word) is not None)

    def picks(self, what, thing, owner=None, within=None, n=0):
        for slot, accepted, required in super().picks(what, thing, owner, within, n):
            if slot == PICKS[what][0] and self.lacks_every(what, thing, n):
                accepted, required = [EVERY], True
            yield slot, accepted, required

    def orders(self, what, thing, n=0):
        """(slot, the elements it accepts, whether it is required) of each slot of the order of a thing, the `n`th the
        slot `what` holds; of one with no determiner, what it takes so or with "every"."""
        if what not in ORDERS:
            return
        word, direction = ORDERS[what]
        det = self.determiner(what, n)
        found = [one for said in ((None, EVERY) if det is None else (det,)) for one in self.orderings(thing, said)]
        yield word, found, self.at(direction, n) is not None
        yield direction, list(DIRECTIONS) if found else [], self.at(word, n) is not None

    def picked_out(self, what, of, thing, owner, n=0):
        if self.lacks_every(what, thing, n):
            refuse(PICKS[what][0], None, [EVERY])
        picked = super().picked_out(what, of, thing, owner, n)
        held = [self.take(slot, self.at(slot, n), accepted) for slot, accepted, required in self.orders(what, thing, n)
                if required or self.at(slot, n) is not None]
        if not held:
            return picked
        word, direction = held
        return picked._replace(order=(*self.orderings(thing, self.determiner(what, n))[word], DIRECTIONS[direction]))
