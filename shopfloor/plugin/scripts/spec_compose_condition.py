"""The While of a line form (composition r2, r26-r29): its condition, or two of them joined by "and", each of the slots
of spec_compose_form's `CONDITION` or `SECOND_CONDITION`.

A condition is a thing with a value of one of its attributes (`condition attribute` only where two of them have the
value), or with a state, a state verb that takes no object, or in a relation with another thing: the member slot says
what the thing holds ("an epic holds an item"), the container slot what it is in ("an item is in an epic"), by a
relation row `in` of the model. One of them alone says it (`said_by`). The negation slot negates it; a negated relation
names only a thing the line has named before it, "a shelf does not hold the epic" (`others`): the language refuses "an
item is not in an epic", which reads two ways, for "is in no epic", whose determiner no slot gives."""
import spec_rgl
from spec_compose_form import CONDITION, NOT, SECOND_CONDITION, refuse
from spec_compose_request import Request


class Condition(Request):
    """The conditions of one form over the vocabulary of `root`."""

    def condition(self):
        if not self.names(CONDITION + SECOND_CONDITION):
            return ("NoPre",)
        first = self.clause(CONDITION)
        if not self.names(SECOND_CONDITION):
            return ("While", ("OneCond", first))
        return ("While", ("AndCond", first, ("OneCond", self.clause(SECOND_CONDITION))))

    def clause(self, slots):
        """The condition that `slots` give."""
        about, of, negation, word, value, state, member, container = slots
        thing = self.pick(about, self.things())
        owner = self.pick(of, self.owners(thing), optional=True)
        picked = self.picked_out(about, of, thing, owner)
        pol = "PNeg" if self.pick(negation, [NOT], optional=True) else "PPos"
        said, other = self.said_by(slots, thing), None
        if said == value:
            T, image, held = self.value((word, value), thing, owner, picked)
            self.say_picked(thing, owner, picked)
            return (T + "_IsOf", (pol,), image, held)
        if said == state:
            has = self.states_of(thing)
            verb = self.pick(state, [f.verb for f in has])
            kind, fun = next((f.subject, f.fun) for f in has if f.verb == verb)
        else:
            related = self.others(thing, owner, picked, said == member, pol == "PNeg")
            other = self.pick(said, list(related))
            fun, kind, slot_kind = related[other]
        self.none([slot for slot in (word, value, state, member, container) if slot != said])
        subject = self.arg(thing, kind, owner=owner, picked=picked)
        self.say_beside(owner, picked)
        phrase = (fun,) if other is None else (fun, self.arg(other, slot_kind))
        self.say_condition(thing, owner, picked, other)       # after the phrase: "an epic holds an epic"
        return (spec_rgl.kid(kind) + "_Holds", (pol,), subject, phrase)

    def say_condition(self, thing, owner, picked, other):
        """Say what a condition names: its thing, and the one it holds or is in, which "no item is in an epic" names
        inside its own clause alone."""
        self.say_picked(thing, owner, picked)
        if not self.boxed(picked):
            self.say(other)

    def others(self, thing, owner, picked, holds, negated):
        """`holdings` of a thing with an owner or None, of a negated condition only what the line has named."""
        before = self.named()
        self.say_beside(owner, picked)
        named = self.said
        self.name_again(before)
        return {other: row for other, row in self.holdings(thing, holds).items()
                if not negated or other in named or other in self.kind_of}

    def said_by(self, slots, thing):
        """The one of `slots` that says the condition of a thing, of any thing with None: the state, the member or the
        container, the first that the form has; the value, of a thing with one or where the form has it; or else the
        first of the three that accepts an element."""
        value, *others = slots[4:]
        state, member, container = others
        given = next((slot for slot in others if slot in self.form), None)
        if given or value in self.form or (self.attributes_of(thing) if thing else self.attributes()):
            return given or value
        accepting = [state] * bool(self.states_of(thing)) + [member] * bool(self.holdings(thing, True)) + [container]
        return accepting[0]

    def value(self, slots, thing, owner, picked):
        """(the stem, "the T of x", the value) of the attribute and the value that `slots` hold of a thing."""
        mine = self.attributes_of(thing)
        word = self.pick(slots[0], list(mine), optional=True)
        of = [mine[word]] if word else list(mine.values())
        value = self.pick(slots[1], [v for t, _, _ in of for v in t.values])
        of = [entry for entry in of if value in entry[0].values]
        if len(of) > 1:
            refuse(slots[0], None, [t.term for t, _, _ in of])
        _, T, kind = of[0]
        return (T, ("%s_Of_%s" % (T, spec_rgl.kid(kind)), self.noun(thing, kind, owner=owner, picked=picked)),
                ("%s_v_%s" % (T, spec_rgl.slug(value)),))
