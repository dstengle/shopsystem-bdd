"""A line form read into its flat slots (composition r3, r17, r31-r35): the names of the slots (`SLOTS`), the form's
JSON text (`read`), and what each slot holds (`Form`), held to what it accepts (spec_compose_facts).

A slot holds the words of one element. One of `SEVERAL` takes a JSON list of them too: the things a response returns or
names, said "x, y and z", the parameters a request is made without, and the values a condition's is one or none of
(`VALUES`). The owner slot beside a list of things holds a list as long or shorter, the owner of each thing in its place,
null for a thing with none; one owner is the first's.

Each thing slot, a thing (`OWNED`), its owner or a second object (`SECONDS`), has beside it the slots that say how the
thing is picked out (`PICKS`, read by spec_compose_picked): its determiner, and its relative clause, an attribute and its
value or a relation with another thing. They follow the thing's owner slot, or the second object's own, in the line's
order (`with_picks`), and those of the response object's order (`ORDERS`, read by spec_compose_ordered) follow them;
beside a list of things each holds a list as the owner slot does. The container of a condition has its determiner alone
beside it (`PLACED`).

A slot that holds nothing it accepts is refused (`refuse`), the first in the line's order, naming the slot and every
element it accepts given the slots, and the elements of its own list, before it."""
import json

from plumbing.shop_refused import Refused
from spec_compose_facts import ANY, Facts, bare, held_of, ordered

CONDITION = ("condition thing", "condition owner", "condition negation", "condition attribute", "condition comparison",
             "condition value", "condition compared thing", "condition count", "condition state", "condition member",
             "condition container")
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
OWNED = {CONDITION[1]: CONDITION[0], SECOND_CONDITION[1]: SECOND_CONDITION[0], TRIGGER[3]: TRIGGER[2],
         RESPONSE[3]: RESPONSE[2], SETTING[1]: SETTING[0], REFUSAL[1]: REFUSAL[0]}     # each owner slot's thing slot
SECONDS = (TRIGGER[4], RESPONSE[4])     # the second object slots, each a thing with no owner slot
PICKS = {slot: tuple("%s %s" % (slot, of) for of in ("determiner", "whose attribute", "whose value", "relation",
                                                     "related thing"))
         for slot in (*(slot for pair in OWNED.items() for slot in pair), *SECONDS)}
ORDERS = {RESPONSE[2]: (RESPONSE[2] + " order attribute", RESPONSE[2] + " order direction")}
PLACED = {slot: (slot + " determiner",) for slot in (CONDITION[-1], SECOND_CONDITION[-1])}     # of each container


def beside(slot):
    """The slots beside a slot of a thing, an owner or a container: those that pick its thing out, and those of its
    order."""
    return (*PICKS.get(slot, ()), *ORDERS.get(slot, ()), *PLACED.get(slot, ()))


def with_picks(slots):
    """`slots` with the slots of `PICKS` of each thing and of its owner after the owner, those of the thing's order
    after them, those of a second object after it, and a container's determiner after it, in the line's order."""
    out = []
    for slot in slots:
        thing = OWNED.get(slot)
        out.append(slot)
        if thing:
            out += [*PICKS[thing], *PICKS[slot], *ORDERS.get(thing, ())]
        elif slot in SECONDS:
            out += PICKS[slot]
        out += PLACED.get(slot, ())
    return tuple(out)


SLOTS = with_picks(CONDITION + SECOND_CONDITION + TRIGGER + sum(PARAMETERS, ()) + (MISSING,) + RESPONSE[:1]
                   + (NEGATION,) + RESPONSE[1:] + SETTING + SECOND + REFUSAL)
BESIDE = (*with_picks(RESPONSE[3:4]), SECOND[2], *with_picks(REFUSAL[1:2]))     # each beside a slot of several things
VALUES = (CONDITION[5], SECOND_CONDITION[5])
SEVERAL = (*VALUES, MISSING, RESPONSE[2], SECOND[1], REFUSAL[0], *BESIDE)


def refuse(slot, held, accepted, instead=None):
    """Refused, naming the slot and what it accepts, and the slot `instead` that what it holds goes in, if given, with
    why: (slot, why)."""
    accepted, (other, why) = ordered(accepted), instead or (None, None)
    holds = 'holds "%s", which it does not accept' % held if held and held.strip() else "holds nothing"
    raise Refused("the form slot %s %s; it accepts: %s%s" % (slot, holds, ", ".join(accepted) or "nothing",
                                                             "; %s the form slot %s" % (why, other) if other else ""),
                  reason="form slot holding no element it accepts",
                  names=["form slot:" + slot] + ["element:" + a for a in accepted]
                  + (["form slot:" + other] if other else []))


def _text(slot, held):
    """Whether a slot may hold it: a text, or, of one of SEVERAL, a list of them, a null in one of BESIDE's."""
    if isinstance(held, list) and slot in SEVERAL:
        return all(isinstance(h, str) or (h is None and slot in BESIDE) for h in held)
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
    """The slots of one form over the vocabulary of `root`."""

    def names(self, slots):
        """Whether the form has one of `slots`, or a slot beside one."""
        return any(one in self.form for slot in slots for one in (slot, *beside(slot)))

    def each(self, slot):
        """What a slot holds, each element of it: none of a slot left out, and a blank one of an empty list."""
        held = self.form.get(slot)
        if isinstance(held, list):
            return list(held) or [""]
        return [] if held is None else [held]

    def at(self, slot, n):
        """What a slot beside a list of things holds for the thing at `n`, or None."""
        held = self.each(slot)
        return held[n] if n < len(held) else None

    def text(self, slot):
        """What a slot of one element holds, or None; of a list of several their words together, which no slot accepts."""
        held = self.each(slot)
        return ", ".join(h or "null" for h in held) if len(held) > 1 else held[0] if held else None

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
        held = self.text(slot)
        return None if held is None and optional else self.take(slot, held, accepted)

    def none(self, slots):
        """The first of `slots`, and of those that pick out their things, the form has refused: another slot of the
        form leaves them nothing to accept."""
        for slot in with_picks(slots):
            if slot in self.form:
                refuse(slot, ", ".join(h or "null" for h in self.each(slot)), [])
