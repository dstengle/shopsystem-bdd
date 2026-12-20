"""The form slots of a line form (composition r4, r5, r14-r16, r21, r23, r25, r30, r33, r37-r39, r46, r48): each slot of spec_compose's
`SLOTS`, in the line's order, with its necessity and every element it accepts, off the facts spec_compose's Builder
composes by, so that a slot is listed with the elements a refusal of it names, but for another service's verb in a
response.

A slot the form fills narrows the slots after it: a thing to its attributes, their values and its states, an attribute
to its values, an actor or a service to its verbs, a verb to the things its frame takes, and a verb and its object to
the second objects its frames take after a fixed word. One that is left out, is blank or holds an element it does not
accept narrows nothing, and the slots after it accept what any element in it would admit; but an owner slot, the
setting's attribute and value and the parameter's value and owner accept nothing until the thing or the parameter they
are of is held. A condition holds a value, a state, or a thing held or that holds (a member or a container): with one
of the last three, the attribute, the value and those of the three after it accept nothing, and the determiner of the
container accepts nothing until the container says the condition. The compared thing and the
count accept nothing until the comparison slot holds a comparison that takes them (spec_compose_compared), which a form
that has one of them, or several values, requires. Each of the two conditions is narrowed by its own thing. A response
object's order (spec_compose_ordered) accepts nothing until its thing is held. A setting slot leaves the response's verb and object nothing to accept, and a refusal
slot every other slot of the response but its service.

A service lists the verbs of its own operations and the verbs of no operation ("return"), and a verb of its own the
things that operation takes (`Facts.own`). `spec compose` takes another service's verb too, as a service asks another
for an operation ("the batches service shall allocate the item"), so a refusal there names more than is listed, and
such a verb, once held, lists the things its own frames take.

A slot that holds a list of elements is listed with what it accepts of the first of them it does not accept, or of the
last of them, the ones before it as they are; an owner slot beside a list with the owners of the thing whose owner it
does not accept, or of them all. The slots that pick out a thing, its owner or a second object, the determiner and the
relative clause (spec_compose_picked's `picks`), accept nothing until it is held, and beside a list what they accept of the first thing
whose own they do not accept, or of the last. Each parameter slot accepts no parameter that a slot before it names, and
only those of a request that has that one too.

A slot is required where `spec compose` refuses the form, the other slots as they are, for leaving it out: no
condition, second condition (a first one is required with it), parameter, setting, second act or refusal slot until
the form names one of its own, and never a missing parameter or a refusal's reason."""
from dataclasses import dataclass

import spec_compose
from plumbing.shop_refused import Refused
from spec_compose_compared import COUNTS, ORDERED
from spec_compose_facts import ANY, PLAIN, held_of, ordered
from spec_compose_form import (
    CONDITION,
    MISSING,
    NEGATION,
    NOT,
    PARAMETERS,
    PLACED,
    REFUSAL,
    RESPONSE,
    SECOND,
    SECOND_CONDITION,
    SETTING,
    TRIGGER,
    beside,
    with_picks,
)
from spec_compose_picked import DETERMINERS

COUNTED = ("DetCount",)     # the determiner of a counted thing, whichever its count: it names nothing after it


@dataclass
class Slot:
    name: str
    necessity: str      # "optional" | "required"
    accepts: list


def _slot(name, accepted, required):
    return Slot(name, "required" if required else "optional", ordered(accepted))


def _nothing(slots):
    return [_slot(name, [], False) for name in with_picks(slots)]


class _Lister(spec_compose.Builder):
    """The slots of one form over the vocabulary of `root`."""

    def held(self, slot, accepted):
        return held_of(accepted, self.form.get(slot))

    def thing_slots(self, what, of, *things):
        """The owner slot beside the things the slot `what` holds, None for one not held, and the slots that pick out
        each thing and its owner; what they name is said."""
        wrong = [thing for thing, owner in zip(things, self.each(of))
                 if owner is not None and held_of(self.owners(thing), owner) is None]
        owners = _slot(of, [owner for thing in wrong[:1] or things for owner in self.owners(thing)], False)
        listed, unfit = {slot: _slot(slot, [], False) for slot in with_picks([of])[1:]}, set()
        for n, thing in enumerate(things):
            owner = held_of(self.owners(thing), self.at(of, n))
            for slot, accepted, required in (*self.picks(what, thing, owner, n=n),
                                             *self.picks(of, owner, within=thing, n=n), *self.orders(what, thing, n)):
                if slot not in unfit:       # of a list, as the first element it does not accept is refused
                    listed[slot] = _slot(slot, accepted, required)
                held = self.at(slot, n)
                if required if held is None else held_of(accepted, held) is None:
                    unfit.add(slot)
            self.say_picked(thing, owner, self.picked_so_far(what, of, thing, owner, n))
        return [owners, *listed.values()]

    def second_picks(self, slot, thing):
        """The slots that pick out the second object the slot `slot` holds, None for none; what they name is said."""
        if thing is None:
            return _nothing([slot])[1:]
        listed = [_slot(*one) for one in self.picks(slot, thing)]
        self.say_picked(thing, None, self.picked_so_far(slot, None, thing, None))
        return listed

    def picked_so_far(self, what, of, thing, owner, n=0):
        """`picked_out`, or of a thing the form does not pick out as it may yet, as if it did not."""
        try:
            return self.picked_out(what, of, thing, owner, n)
        except Refused:
            return PLAIN

    def value_slots(self, slots, thing, entries, named):
        """The slots of an attribute and its value, of `entries`, (attribute, values) pairs."""
        words, values, shared = self.narrowed(entries, *map(self.text, slots), certain=thing is not None)
        return [_slot(slots[0], words, shared), _slot(slots[1], values, named)]

    def condition_slots(self, slots, named):
        """The slots of one condition, `named` where the line has it. One of them says it (`said_by`), and one the form
        has leaves those after it, and the attribute and the value, nothing to accept. Those of a second condition
        accept nothing until its thing is held; what a condition names is said, for a negated one after it."""
        about, of, negation, _, comparison, _, compared, _, state, member, container = slots
        things = self.compared_things(slots)
        thing = self.held(about, things)
        before = self.named()
        head = [_slot(about, things, named), *self.thing_slots(about, of, thing), _slot(negation, [NOT], False)]
        self.name_again(before)
        if thing is None and slots is SECOND_CONDITION:
            return [*head, *_nothing(slots[3:])]
        owner, negated = held_of(self.owners(thing), self.form.get(of)), self.held(negation, [NOT]) is not None
        picked = self.picked_so_far(about, of, thing, owner)
        said, op = self.said_by(slots, thing), self.held(comparison, self.comparisons(slots, thing)[0])
        listed, other = [*head, *self.comparison_slots(slots, thing, said, op, named)], None
        if op in COUNTS:
            picked = picked._replace(det=COUNTED)
        if said == compared and thing is not None:
            other = self.held(compared, [one for _, others in self.comparables(thing) for one in others])
        taken = False
        for slot, accepted in ((state, [f.verb for f in self.states_of(thing)]),
                               (member, self.others(thing, owner, picked, True, negated)),
                               (container, self.others(thing, owner, picked, False, negated))):
            listed.append(_slot(slot, [] if taken else accepted, named and slot == said))
            if slot == said != state:
                other = self.held(slot, accepted)
            taken = taken or slot in self.form
        (det,), contains = PLACED[container], other if said == container else None
        dets = self.placing(container, contains, owner, picked, negated)
        listed.append(_slot(det, dets, False))
        self.say_condition(thing, owner, picked, other, PLAIN._replace(det=DETERMINERS.get(self.held(det, dets))))
        return listed

    def comparison_slots(self, slots, thing, said, op, named):
        """The slots of a condition's attribute, its comparison (`op`, or None), its value or values, the thing it is
        compared with and the count, of the one of `slots` that says it (`said`)."""
        _, _, _, word, comparison, value, compared, count, *_ = slots
        accepted, required = self.comparisons(slots, thing)
        listed = {slot: _slot(slot, [], False) for slot in (word, value, compared, count)}
        listed[comparison] = _slot(comparison, accepted, required)
        if op in COUNTS:
            listed[count] = _slot(count, self.numbers(said != count), True)
        elif op in ORDERED:
            entries = self.comparables(thing) if thing else [
                (t.term, self.of_kinds(ks)) for t, _, ks in self.attributes(ordered=True)]
            listed.update((s.name, s) for s in self.value_slots((word, compared), thing, entries, True))
        elif op:
            sets = self.sets_of(thing)
            left, _, values, whole = self.among(slots, sets)
            shared = thing is not None and whole and word not in self.form and len(left) > 1
            listed[word] = _slot(word, [w for w, _ in (left if shared else sets)], shared)
            listed[value] = _slot(value, values, True)
        elif said == value:
            entries = self.attributes() if thing is None else self.attributes_of(thing).values()
            mine = [(t.term, t.values) for t, _, _ in entries]
            listed.update((s.name, s) for s in self.value_slots((word, value), thing, mine, named))
        return [listed[slot] for slot in (word, comparison, value, compared, count)]

    def act_slots(self, slots, subjects, taken, required=True, service=None):
        """(the slots of a verb, its object, the object's owner, those that pick the two out and the second object of an
        act that has a slot for it, the frames they leave), those of a response narrowed to the operations of its
        `service`."""
        verb, what, of, *after = slots
        frames = self.acting(subjects, taken, second=bool(after))
        verbs = [f.verb for f in self.own(service, frames)]
        said = self.held(verb, [f.verb for f in frames])
        frames = [f for f in frames if said in (None, f.verb)]
        picks = any(slot in self.form for slot in beside(what))
        alone = self.alone(frames, picks, self.names(after))      # a verb that may stand without its object
        before, things = frames, []
        for one in self.each(what):
            before, held = frames, held_of(self.objects(frames), one)
            if held is None:
                break
            things.append(held)
            frames = self.taking(frames, held)
        objects = self.objects(self.own(service, before) or before)
        listed = [_slot(verb, verbs, required), _slot(what, objects, required and not alone),
                  *self.thing_slots(what, of, *things)]
        for slot in after:
            seconds = self.seconds(self.own(service, frames) or frames)
            needed = required and (self.names([slot]) or all(f.second is not None for f in frames))
            held = held_of(self.seconds(frames), self.form.get(slot))
            if held is not None:
                frames = self.taking_second(frames, held)
            listed += [_slot(slot, seconds, needed), *self.second_picks(slot, held)]
            if held is None and said is not None and not self.names([slot]):
                frames = [f for f in frames if f.second is None] or frames
        return listed, frames

    def trigger_slots(self):
        """(the slots of the trigger and its parameters, the frames they leave)."""
        actor = self.held(TRIGGER[0], self.agents)
        self.say(None if actor in self.kind_of else actor)
        acts, frames = self.act_slots(TRIGGER[1:], self.agents if actor is None else [actor], self.triggers)
        return [_slot(TRIGGER[0], self.agents, True), *acts, *self.parameter_slots(frames)], frames

    def parameter_slots(self, frames):
        listed, named = [], []
        for slots in PARAMETERS:
            name_slot, value_slot, of = slots
            every = self.parameters(frames, named)
            name = self.held(name_slot, list(every))
            entries = every.get(name, [])
            values = self.parameter_values(entries)
            value = self.held(value_slot, values)
            if value is None and ANY in values:
                value = self.form.get(value_slot)
            owners = self.parameter_owners(entries, value)
            listed += [_slot(name_slot, every, self.names(slots)),
                       _slot(value_slot, values, bool(entries) and all(p.type == "object" for _, _, p in entries)),
                       _slot(of, owners, False)]
            if entries:
                named.append(name)
                owner = self.held(of, owners)
                taking = self.parameter_takers(entries, value, owner)
                frames = [f for f, _, _ in entries if f.fun in taking or not taking]
                self.say(value, owner)
        every = self.parameters(frames, named)
        for one in self.each(MISSING):
            every = self.parameters(frames, named)
            name = held_of(every, one)
            if name is None:
                break
            named.append(name)
            if self.said & set(self.owners(name)):      # as spec_compose_request's `request` says it
                self.say(name)
            frames = [f for f, _, _ in every[name]]
        return [*listed, _slot(MISSING, every, False)]

    def response_slots(self, frames):
        service = self.held(RESPONSE[0], self.services)
        first, refusing, setting = _slot(RESPONSE[0], self.services, True), self.names(REFUSAL), self.names(SETTING)
        if refusing:
            return [first, *_nothing((NEGATION, *RESPONSE[1:], *SETTING, *SECOND)),
                    *self.refusal_slots(service, frames)]
        subjects = self.services if service is None else [service]
        acts = (_nothing(RESPONSE[1:]) if setting
                else self.act_slots(RESPONSE[1:], subjects, self.responds, service=service)[0])
        sets = self.setting_slots(service)
        second = self.act_slots(SECOND, subjects, self.responds, self.names(SECOND), service)[0]
        return [first, _slot(NEGATION, [NOT], False), *acts, *sets, *second, *self.refusal_slots(service, frames)]

    def setting_slots(self, service):
        about, of, *slots = SETTING
        named, things = self.names(SETTING), self.settable(service)
        thing = self.held(about, things)
        mine = [(t.term, t.values) for t, _, _ in self.attributes_of(thing).values()] if thing else []
        return [_slot(about, things, named), *self.thing_slots(about, of, thing),
                *self.value_slots(slots, thing, mine, named)]

    def refusal_slots(self, service, frames):
        what, of, why = REFUSAL
        named, things = self.names(REFUSAL), self.nameable(service, frames)
        held = [held_of(things, one) for one in self.each(what)]
        return [_slot(what, things, named), *self.thing_slots(what, of, *held), _slot(why, [ANY], False)]

    def slots(self):
        second = self.names(SECOND_CONDITION)     # in the line's order: what a part names, those after it may name again
        conditions = (self.condition_slots(CONDITION, second or self.names(CONDITION))
                      + self.condition_slots(SECOND_CONDITION, second))
        triggers, frames = self.trigger_slots()
        return conditions + triggers + self.response_slots(frames)


def slots(root, text):
    """The Slot of each form slot of the line form `text`, in the order of SLOTS; refused as `spec compose` refuses a
    text that is no line form."""
    return _Lister(root, spec_compose.read(text)).slots()
