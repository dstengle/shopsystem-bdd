"""A requirement composed from a line form (composition r1-r3, r6-r12): the form's flat slots (`SLOTS`), each the words of
one element of the domain model, built into a tree of grammar 4 by spec_rgl's and spec_rgl_np's funs, linearised, and
read back by spec_language, so the line returned is one the language reads and its tree the one the line parses to.

The condition is a thing with a value of one of its attributes (`condition attribute` only where two of them have the
value) or with a state, a state verb that takes no object; the trigger an actor the model declares, an operation's verb
and the object its frame takes, with one parameter of the operation; the response a service and its act: the verb of an
operation or of the request pack (return, keep, refuse) and its object, or, by the setting slots, an attribute of a
thing set to a value. The negation slot negates that act, and the second act slots join another to it. The refusal slots
take the act's place: an If line whose service refuses the request and names a thing and the reason. An owner slot makes
the thing of the slot it goes with "the T of" the owner. What each slot accepts is spec_compose_facts'.

A slot that holds nothing it accepts is refused (`_refuse`), the first in the line's order, naming the slot and every
element it accepts given the slots before it."""
import json
from dataclasses import dataclass

import spec_gf
import spec_grammar4
import spec_language
import spec_lf
import spec_rgl
import spec_rgl_ops
from plumbing.shop_refused import Refused
from spec_compose_facts import ANY, REASON, REQUEST, Facts, bare, held_of, ordered

CONDITION = ("condition thing", "condition owner", "condition attribute", "condition value", "condition state")
TRIGGER = ("trigger actor", "trigger verb", "trigger object", "trigger owner")
PARAMETER = ("parameter", "parameter value", "parameter owner")
NEGATION, NOT = "response negation", "not"
RESPONSE = ("response service", "response verb", "response object", "response owner")
SETTING = ("setting thing", "setting owner", "setting attribute", "setting value")
SECOND = ("second verb", "second object", "second owner")
REFUSAL = ("refusal object", "refusal owner", "refusal reason")
SLOTS = CONDITION + TRIGGER + PARAMETER + RESPONSE[:1] + (NEGATION,) + RESPONSE[1:] + SETTING + SECOND + REFUSAL


@dataclass
class Composed:
    requirement: str
    tree: str
    form: str       # the logical form, as `spec parse --form` shows it


def _refuse(slot, held, accepted):
    accepted = ordered(accepted)
    holds = 'holds "%s", which it does not accept' % held if held and held.strip() else "holds nothing"
    raise Refused("the form slot %s %s; it accepts: %s" % (slot, holds, ", ".join(accepted) or "nothing"),
                  reason="form slot holding no element it accepts",
                  names=["form slot:" + slot] + ["element:" + a for a in accepted])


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
        if held is not None and not isinstance(held, str):
            raise Refused("the form slot %s holds no text: %s" % (slot, json.dumps(held)),
                          reason="form slot that holds no text", names=["form slot:" + slot])
    return {slot: held for slot, held in form.items() if held is not None}


class Builder(Facts):
    """The trees of one form over the vocabulary of `root`."""

    def names(self, slots):
        """Whether the form has one of `slots`."""
        return any(slot in self.form for slot in slots)

    def pick(self, slot, accepted, optional=False):
        """The element of `accepted` the slot holds, read with or without its backticks; a code where it accepts any."""
        held = self.form.get(slot)
        if held is None and optional:
            return None
        found = held_of([a for a in accepted if a != ANY], held)
        if found is None and ANY in accepted and held and bare(held):
            code = "`%s`" % " ".join(bare(held).split())
            found = code if "`" not in bare(held) and code not in self.vocab.words else None
        if found is None:
            _refuse(slot, held, accepted)
        return found

    def none(self, slots):
        """The first of `slots` the form has refused: another slot of the form leaves them nothing to accept."""
        for slot in slots:
            if slot in self.form:
                _refuse(slot, self.form[slot], [])

    def say(self, *things):
        self.said.update(t for t in things if t is not None)

    def condition(self):
        if not self.names(CONDITION):
            return ("NoPre",)
        about, of, *value_slots, state_slot = CONDITION
        thing = self.pick(about, self.things())
        owner = self.pick(of, self.owners(thing), optional=True)
        mine = self.attributes_of(thing)
        has = [f for f in self.states() if self.under(thing, f.subject)]
        if state_slot in self.form or (not mine and value_slots[1] not in self.form):
            state = self.pick(state_slot, [f.verb for f in has])
            self.none(value_slots)        # a condition is a value or a state
            f = next(f for f in has if f.verb == state)
            cond = (spec_rgl.kid(f.subject) + "_Holds", ("PPos",), self.arg(thing, f.subject, owner=owner), (f.fun,))
        else:
            T, image, value = self.value(value_slots, thing, owner, mine)
            cond = (T + "_IsOf", ("PPos",), image, value)
        self.say(thing, owner)
        return ("While", ("OneCond", cond))

    def value(self, slots, thing, owner, mine):
        """(the stem, "the T of x", the value) of the attribute and the value that `slots` hold of a thing."""
        word = self.pick(slots[0], list(mine), optional=True)
        of = [mine[word]] if word else list(mine.values())
        value = self.pick(slots[1], [v for t, _, _ in of for v in t.values])
        of = [entry for entry in of if value in entry[0].values]
        if len(of) > 1:
            _refuse(slots[0], None, [t.term for t, _, _ in of])
        _, T, kind = of[0]
        return (T, ("%s_Of_%s" % (T, spec_rgl.kid(kind)), self.noun(thing, kind, owner=owner)),
                ("%s_v_%s" % (T, spec_rgl.slug(value)),))

    def act(self, slots, subject, taken, response=False):
        """[(frame, its arguments)] of the verb, the object and its owner that `slots` hold: one for each frame that
        takes them, the kind of the object's slot nearest the object first."""
        verb, what, of = slots
        mine = self.acting([subject], taken)
        said = self.pick(verb, [f.verb for f in mine])
        mine = [f for f in mine if f.verb == said]
        held = self.pick(what, self.objects(mine), optional=any(f.object is None for f in mine))
        owner = self.pick(of, self.owners(held), optional=True)
        if held is None:
            return [(f, ()) for f in mine if f.object is None]
        above = self.above(held)
        fits = sorted((f for f in mine if f.object in above), key=lambda f: above.index(f.object))
        built = [(f, (self.arg(held, f.object, response and held == REQUEST, owner),)) for f in fits]
        self.say(held, owner)
        return built

    def trigger(self):
        """([each event the trigger's slots give], the frames they take)."""
        actor = self.pick(TRIGGER[0], self.actors)
        acts = self.act(TRIGGER[1:], actor, self.triggers)
        frames = [f for f, _ in acts]
        if not self.names(PARAMETER):
            return [(spec_rgl.kid(f.subject) + "_Event", self.arg(actor, f.subject), (f.fun, *args))
                    for f, args in acts], frames
        events, given = [], self.parameter(frames)
        for f, args in acts:
            if f.fun in given:
                operation, said = given[f.fun]
                params = (operation + "_With", (operation + "_P1", said))
                request = "q_%s_%s_%s" % (spec_rgl.slug(f.verb), *f.fun.rsplit("_", 2)[1:])
                events.append((spec_rgl.kid(f.subject) + "_Request", self.arg(actor, f.subject),
                               (request, *args, params)))
        return events, frames

    def parameter(self, frames):
        """{a frame's fun: (its operation's stem, the parameter as said)} of each frame whose request takes it."""
        name_slot, value_slot, of = PARAMETER
        every = self.parameters(frames)
        entries = every[self.pick(name_slot, list(every))]
        value = self.pick(value_slot, self.parameter_values(entries),
                          optional=any(p.type != "object" for _, _, p in entries))
        owner = self.pick(of, self.parameter_owners(entries, value), optional=True)
        given = {}
        for f, operation, p in entries:
            O = spec_rgl_ops.oid(operation)
            said = self.parameter_said("%s_%s" % (O, spec_rgl.slug(p.name)), p, value, owner)
            if said:
                given[f.fun] = (O, said)
        self.say(value, owner)
        return given

    def parameter_said(self, P, p, value, owner):
        """"the text `a`", "the tier `check`", "a tag", "the title of a list", "a text" or a flag's "the draft"; None
        of a parameter the value or the owner is none of."""
        if p.type == "object":
            kind = next((k for k in self.above(value) if k in p.targets), None) if value else None
            return kind and ("%s_Is_%s" % (P, spec_rgl.kid(kind)), self.noun(value, kind, owner=owner))
        if owner:
            found = [(T, k) for T, ks in self.parameter_attributes(p) for k in self.above(owner) if k in ks]
            return found and ("%s_Of_%s" % (P, found[0][0]), ("%s_Of_%s" % (found[0][0], spec_rgl.kid(found[0][1])),
                                                              self.noun(owner, found[0][1])))
        if value is None:
            return (P + ("_Flag" if p.type == "flag" else "_Some"),)
        if p.type == "values":
            return bare(value) in p.values and (P + "_Is", ("%s_v_%s" % (P, spec_rgl.slug(bare(value))),))
        return p.type != "flag" and (P + "_Is", ("CodeLit", value))

    def response(self, frames):
        """(the service, [each list of (polarity, its subject's kind, verb phrase) of its acts the slots give])."""
        service = self.pick(RESPONSE[0], self.services)
        if self.names(REFUSAL):
            self.none((NEGATION, *RESPONSE[1:], *SETTING, *SECOND))
            return service, [self.refusal(service, frames)]
        pol = "PNeg" if self.pick(NEGATION, [NOT], optional=True) else "PPos"
        if self.names(SETTING):
            self.none(RESPONSE[1:])
            first = [(pol, "agent", self.setting(service))]
        else:
            first = [(pol, f.subject, (f.fun, *args))
                     for f, args in self.act(RESPONSE[1:], service, self.responds, response=True)]
        if not self.names(SECOND):
            return service, [[act] for act in first]
        second = [("PPos", f.subject, (f.fun, *args))
                  for f, args in self.act(SECOND, service, self.responds, response=True)]
        return service, [[one, two] for one in first for two in second]

    def setting(self, service):
        """"set the T of x to v"."""
        about, of, *value_slots = SETTING
        thing = self.pick(about, self.settable(service))
        owner = self.pick(of, self.owners(thing), optional=True)
        T, image, value = self.value(value_slots, thing, owner, self.attributes_of(thing))
        self.say(thing, owner)
        return (T + "_Set", image, value)

    def refusal(self, service, frames):
        """"refuse the request and name x and the `r` reason"."""
        what, of, why = REFUSAL
        held = self.pick(what, self.nameable(service, frames))
        owner = self.pick(of, self.owners(held) if held in self.vocab.kinds else {}, optional=True)
        reason = self.pick(why, [ANY])
        refuse, name = self.refusing(service)
        if held in self.vocab.kinds or held in self.kind_of:
            named = self.noun(held, name.object, held == REQUEST, owner)
        else:
            named = ("k_parameter_Up_k_thing", ("p_%s_NP" % spec_rgl.slug(held),))
        R = spec_rgl.kid(REASON)
        because = (R + "_Up_k_thing", (R + "_Named", ("CodeLit", reason), (R + "_UseN", (R + "_n",))))
        return [("PPos", refuse.subject, (refuse.fun, self.arg(REQUEST, REQUEST, True))),
                ("PPos", name.subject, (name.fun, ("k_thing_And", ("k_thing_Two", named, because))))]

    def trees(self):
        """Each tree the slots give, one for each choice of frames that take them."""
        pre = self.condition()
        events, frames = self.trigger()
        service, responses = self.response(frames)
        D = spec_rgl.kid(self.kind_of[service])
        for event in events:
            for acts in responses:
                said = [("%s_Act_%s" % (D, spec_rgl.kid(kind)), (pol,), act) for pol, kind, act in acts]
                whole = (D + "_OneAct", said[-1])
                for act in reversed(said[:-1]):
                    whole = (D + "_AndAct", act, whole)
                yield ("If" if self.names(REFUSAL) else "When", pre, event,
                       ("OneResp", (D + "_Shall", (self.vocab.funs()[service][0],), whole)))


def compose(root, text):
    """The Composed of the line form `text`; refused with the language's own refusal when no tree of its slots
    linearises to a line the language reads as that tree."""
    builder, why = Builder(root, read(text)), None
    for built in builder.trees():
        tree = str(spec_gf.expr(built))
        line = spec_grammar4.linearise(root, tree)
        parsed = spec_language.parse(root, line)
        if parsed.tree is not None and tree in parsed.trees:
            return Composed(line, parsed.tree, spec_lf.show(spec_lf.form(builder.vocab, parsed.tree)))
        why = why or "%s\n%s" % (line, parsed.refusal or "refused: the line reads as another tree")
    raise Refused("the language does not read the line of the line form: %s" % why,
                  reason="line form whose line the language refuses")
