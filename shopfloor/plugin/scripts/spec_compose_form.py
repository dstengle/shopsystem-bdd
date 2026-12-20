"""A line form read into its flat slots (composition r3, r17, r24): the names of the slots (`SLOTS`), the form's JSON
text (`read`), and the act that a verb's slots give (`Form`), each slot held to what it accepts (spec_compose_facts).

A slot holds the words of one element. One of `SEVERAL` takes a JSON list of them too: the things a response returns or
names, said "x, y and z", and the parameters a request is made without. The owner slot beside a list of things holds a
list as long or shorter, the owner of each thing in its place, null for a thing with none; one owner is the first's.

A slot that holds nothing it accepts is refused (`refuse`), the first in the line's order, naming the slot and every
element it accepts given the slots, and the elements of its own list, before it."""
import json

import spec_rgl
from plumbing.shop_refused import Refused
from spec_compose_facts import ANY, REQUEST, Facts, bare, held_of, ordered

CONDITION = ("condition thing", "condition owner", "condition negation", "condition attribute", "condition value",
             "condition state", "condition member", "condition container")
SECOND_CONDITION = tuple("second " + slot for slot in CONDITION)
TRIGGER = ("trigger actor", "trigger verb", "trigger object", "trigger owner", "trigger second object")
PARAMETER = ("parameter", "parameter value", "parameter owner")
PARAMETERS = (PARAMETER, *(tuple("%s %s" % (nth, slot) for slot in PARAMETER) for nth in ("second", "third", "fourth")))
MISSING = "missing parameter"
NEGATION, NOT = "response negation", "not"
RESPONSE = ("response service", "response verb", "response object", "response owner", "response second object")
SETTING = ("setting thing", "setting owner", "setting attribute", "setting value")
SECOND = ("second verb", "second object", "second owner")
REFUSAL = ("refusal object", "refusal owner", "refusal reason")
SLOTS = (CONDITION + SECOND_CONDITION + TRIGGER + sum(PARAMETERS, ()) + (MISSING,) + RESPONSE[:1] + (NEGATION,)
         + RESPONSE[1:] + SETTING + SECOND + REFUSAL)
OWNERS = (RESPONSE[3], SECOND[2], REFUSAL[1])     # each beside a slot of several things
SEVERAL = (MISSING, RESPONSE[2], SECOND[1], REFUSAL[0], *OWNERS)


def refuse(slot, held, accepted):
    accepted = ordered(accepted)
    holds = 'holds "%s", which it does not accept' % held if held and held.strip() else "holds nothing"
    raise Refused("the form slot %s %s; it accepts: %s" % (slot, holds, ", ".join(accepted) or "nothing"),
                  reason="form slot holding no element it accepts",
                  names=["form slot:" + slot] + ["element:" + a for a in accepted])


def _text(slot, held):
    """Whether a slot may hold it: a text, or, of one of SEVERAL, a list of them, a null in an owner's."""
    if isinstance(held, list) and slot in SEVERAL:
        return all(isinstance(h, str) or (h is None and slot in OWNERS) for h in held)
    return held is None or isinstance(held, str)


def read(text):
    """{slot: what it holds} of a line form's JSON text, a null slot left out and a blank one kept, for `pick` to
    refuse; refused when it is no JSON object, or names no slot."""
    try:
        form = json.loads(text)
    except ValueError as err:
        raise Refused("the line form is no JSON: %s" % err, reason="line form that is no JSON") from None
    if not isinstance(form, dict):
        raise Refused("the line form is no JSON object of slots", reason="line form that is no JSON object")
    unknown = [k for k in form if k not in SLOTS]
    if unknown:
        raise Refused("a line form has no slot %s; its slots are: %s" % (", ".join(unknown), ", ".join(SLOTS)),
                      reason="slot no line form has", names=["form slot:" + k for k in unknown])
    for slot, held in form.items():
        if not _text(slot, held):
            raise Refused("the form slot %s holds no text: %s" % (slot, json.dumps(held)),
                          reason="form slot that holds no text", names=["form slot:" + slot])
    return {slot: held for slot, held in form.items() if held is not None}


class Form(Facts):
    """The slots of one form over the vocabulary of `root`, and the act a verb's slots give."""

    def names(self, slots):
        """Whether the form has one of `slots`."""
        return any(slot in self.form for slot in slots)

    def each(self, slot):
        """What a slot holds, each element of it: none of a slot left out, and a blank one of an empty list."""
        held = self.form.get(slot)
        if isinstance(held, list):
            return list(held) or [""]
        return [] if held is None else [held]

    def take(self, slot, held, accepted):
        """The element of `accepted` that `held` says, with or without its backticks; a code where it accepts any."""
        found = held_of([a for a in accepted if a != ANY], held)
        if found is None and ANY in accepted and held and bare(held):
            code = "`%s`" % " ".join(bare(held).split())
            found = code if "`" not in bare(held) and code not in self.vocab.words else None
        if found is None:
            refuse(slot, held, accepted)
        return found

    def pick(self, slot, accepted, optional=False):
        """The element of `accepted` the slot holds, None of an optional one left out."""
        held = self.form.get(slot)
        return None if held is None and optional else self.take(slot, held, accepted)

    def none(self, slots):
        """The first of `slots` the form has refused: another slot of the form leaves them nothing to accept."""
        for slot in slots:
            if slot in self.form:
                refuse(slot, ", ".join(h or "null" for h in self.each(slot)), [])

    def say(self, *things):
        self.said.update(t for t in things if t is not None)

    def owned(self, slot, things):
        """[(thing, its owner or None)] of `things`, by the owner slot beside theirs."""
        held = self.each(slot)
        held += [None] * (len(things) - len(held))
        for extra in held[len(things):]:
            refuse(slot, extra, [])
        return [(thing, None if owner is None else self.take(slot, owner, self.owners(thing)))
                for thing, owner in zip(things, held)]

    def taking(self, frames, thing):
        """Those of `frames` whose object a thing may be."""
        return [f for f in frames if f.object in self.above(thing)]

    def taking_second(self, frames, thing):
        """Those of `frames` whose second object a thing may be."""
        return [f for f in frames if f.second in self.above(thing)]

    @staticmethod
    def alone(frames, has_object, has_second):
        """Whether an act is said with its verb alone: a frame takes no object, the form gives none, and it gives no
        second object that another of the verb's frames takes beside one."""
        return (not has_object and any(f.object is None for f in frames)
                and not (has_second and any(f.second for f in frames)))

    def nouns(self, owned, slot_kind, response=False):
        """The noun phrase of each (thing, owner), a thing "the" once an earlier one has said it. What the line has
        named is left as it was: the caller says the things once, however many frames take them."""
        before, built = set(self.said), []
        for thing, owner in owned:
            built.append(self.noun(thing, slot_kind, response and thing == REQUEST, owner))
            self.say(thing, owner)
        self.said = before
        return built

    @staticmethod
    def joined(nouns, slot_kind):
        """The argument of one noun phrase, or of several, "x, y and z" (and-list)."""
        K = spec_rgl.kid(slot_kind)
        if len(nouns) == 1:
            return (K + "_One", nouns[0])
        *others, one, two = nouns
        tree = (K + "_Two", one, two)
        for noun in reversed(others):
            tree = (K + "_More", noun, tree)
        return (K + "_And", tree)

    def act(self, slots, subject, taken, response=False):
        """[(frame, its arguments)] of the verb, the objects and their owners, and the second object where the act has a
        slot for it, that `slots` hold: one for each frame that takes them all, the kinds of its slots nearest them
        first."""
        verb, what, of, *after = slots
        mine = self.acting([subject], taken, second=bool(after))
        said = self.pick(verb, [f.verb for f in mine])
        mine = [f for f in mine if f.verb == said]
        if self.alone(mine, what in self.form, self.names(after)):
            self.owned(of, [])     # an owner of no object, or a list of them, is refused
            self.none(after)
            return [(f, ()) for f in mine if f.object is None]
        things = []
        for held in self.each(what) or [None]:
            things.append(self.take(what, held, self.objects(mine)))
            mine = self.taking(mine, things[-1])
        owned = self.owned(of, things)
        mine, second = self.second(after, mine)
        mine.sort(key=lambda f: sum(self.above(thing).index(f.object) for thing in things)
                  + (self.above(second).index(f.second) if second else 0))
        built = [(f, (self.joined(self.nouns(owned, f.object, response), f.object),)) for f in mine]
        for pair in owned:
            self.say(*pair)
        if second:
            built = [(f, (*args, self.arg(second, f.second, response and second == REQUEST))) for f, args in built]
            self.say(second)
        return built

    def second(self, after, frames):
        """(those of `frames` that take what the slot `after` holds, the second object it holds or None)."""
        if not self.names(after) and any(f.second is None for f in frames):
            return [f for f in frames if f.second is None], None
        held = self.pick(after[0], self.seconds(frames))
        return self.taking_second(frames, held), held
