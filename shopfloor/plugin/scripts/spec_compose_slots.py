"""The form slots of a line form (composition r4, r5): each slot of spec_compose's `SLOTS`, in the line's order, with its
necessity and every element it accepts, off the facts spec_compose's Builder composes by, so that a slot is listed with
the elements a refusal of it names.

A slot the form fills narrows the slots after it: a thing to its attributes, their values and its states, an attribute
to its values, an actor or a service to its verbs, a verb to the things its frame takes. One that is left out, is blank
or holds an element it does not accept narrows nothing, and the slots after it accept what any element in it would
admit. A condition holds a value or a state: with a state, the attribute and the value accept nothing.

A slot is required where `spec compose` refuses the form, the other slots as they are, for leaving it out: no condition
slot until the form names one, then its thing and its value, or its state in the value's place."""
from dataclasses import dataclass

import spec_compose
from spec_compose import CONDITION, RESPONSE, TRIGGER


@dataclass
class Slot:
    name: str
    necessity: str      # "optional" | "required"
    accepts: list


def _slot(name, accepted, required):
    return Slot(name, "required" if required else "optional", spec_compose.ordered(accepted))


class _Lister(spec_compose.Builder):
    """The slots of one form over the vocabulary of `root`."""

    def held(self, slot, accepted):
        return spec_compose.held_of(accepted, self.form.get(slot))

    def condition_slots(self):
        about, word_slot, value_slot, state_slot = CONDITION
        named = any(slot in self.form for slot in CONDITION)
        things = self.things()
        thing = self.held(about, things)
        entries = self.attributes() if thing is None else self.attributes_of(thing).values()
        mine = [(t.term, t.values) for t, _, _ in entries]
        states = [f[0] for f in self.states() if thing is None or self.under(thing, f[2])]
        by_state = state_slot in self.form or (not mine and value_slot not in self.form)    # as Builder.condition
        words = [word for word, _ in mine]
        word = self.held(word_slot, words)
        values = [v for w, vs in mine if word in (None, w) for v in vs]
        value = self.held(value_slot, values)
        sharing = [w for w, vs in mine if value in vs]
        shared = thing is not None and len(sharing) > 1
        if shared and word_slot not in self.form:
            words = sharing
        return [_slot(about, things, named),
                _slot(word_slot, [] if by_state else words, shared and not by_state),
                _slot(value_slot, [] if by_state else values, named and not by_state),
                _slot(state_slot, states, named and by_state)]

    def clause_slots(self, slots, subjects, taken):
        who, verb, what = slots
        subject = self.held(who, subjects)
        frames = self.acting(subjects if subject is None else [subject], taken)
        verbs = [f[0] for f in frames]
        said = self.held(verb, verbs)
        frames = [f for f in frames if said in (None, f[0])]
        return [_slot(who, subjects, True), _slot(verb, verbs, True),
                _slot(what, self.objects(frames), all(f[3] is not None for f in frames))]

    def slots(self):
        return (self.condition_slots() + self.clause_slots(TRIGGER, self.actors, self.triggers)
                + self.clause_slots(RESPONSE, self.services, self.responds))


def slots(root, text):
    """The Slot of each form slot of the line form `text`, in the order of SLOTS; refused as `spec compose` refuses a
    text that is no line form."""
    return _Lister(root, spec_compose.read(text)).slots()
