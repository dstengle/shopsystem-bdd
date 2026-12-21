"""A requirement composed from a line form (composition r1-r3, r6-r12, r17-r20, r22, r24, r26-r29, r31, r32, r34, r35, r44, r45, r49, r50): the
form's flat slots (spec_compose_form's `SLOTS`), each the words of one element of the domain model or a list of them, built into a
tree of grammar 4 by spec_rgl's and spec_rgl_np's funs, linearised, and read back by spec_language, so the line
returned is one the language reads and its tree the one the line parses to.

The condition, or two joined by "and", is spec_compose_condition's; the trigger an actor the model declares or a kind
of agent by its noun, an operation's verb and the object its frame takes, with parameters of the operation and without
others (spec_compose_request); the response a service and its act: the verb of an operation or of the request pack
(return, keep; refuse is refused, naming the refusal slot, `no_refusal_verb`) and its objects, or, by the setting slots, an attribute of a thing set to a value. The
trigger's act and the response's each have a slot for the second object a verb's frame takes after a fixed word
("joins an item to an epic"), with the determiner and the clause slots of the other things. The negation slot negates
that act, and the second act slots join another to it. The refusal slots take the act's place: an If line whose service refuses the request and names things, and the reason if
given. An owner slot makes the thing of the slot it goes with "the T of" the owner, and the slots beside the two give
each a determiner and a relative clause (spec_compose_picked), and those beside the response's object its order
(spec_compose_ordered). What each slot accepts is spec_compose_facts', how a slot
is read and refused spec_compose_form's, and the act of a verb's slots spec_compose_act's."""
from dataclasses import dataclass

import spec_gf
import spec_grammar4
import spec_language
import spec_lf
import spec_rgl
from plumbing.shop_refused import Refused
from spec_compose_condition import Condition
from spec_compose_facts import ANY, REASON, REFUSE, REQUEST, held_of
from spec_compose_form import (
    NEGATION,
    NOT,
    REFUSAL,
    RESPONSE,
    SECOND,
    SETTING,
    SLOTS,
    read,
    refuse,
)

__all__ = ["ANY", "SLOTS", "Builder", "Composed", "compose", "read"]


@dataclass
class Composed:
    requirement: str
    tree: str
    form: str       # the logical form, as `spec parse --form` shows it


class Builder(Condition):
    """The trees of one form over the vocabulary of `root`."""

    def response(self, frames):
        """(the service, [each list of (polarity, its subject's kind, verb phrase) of its acts the slots give])."""
        service = self.pick(RESPONSE[0], self.services)
        self.no_refusal_verb()
        if self.names(REFUSAL):
            self.none((NEGATION, *RESPONSE[1:], *SETTING, *SECOND))
            return service, [self.refusal(service, frames)]
        pol = "PNeg" if self.pick(NEGATION, [NOT], optional=True) else "PPos"
        if self.names(SETTING):
            self.no_verb_beside_setting()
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

    def no_verb_beside_setting(self):
        """A verb in the response's slot beside a setting is refused naming the second act's, which adds an act to it."""
        verb = RESPONSE[1]
        if held_of([f.verb for f in self.frames("action", self.responds)], self.text(verb)) is not None:
            refuse(verb, self.text(verb), [], (SECOND[0], "an act beside a setting is the second act, its verb in"))

    def no_refusal_verb(self):
        """Refuse as the response verb, refused naming the refusal slot, which composes the If line."""
        verb = RESPONSE[1]
        if held_of([REFUSE], self.text(verb)) is not None:
            raise Refused('the form slot %s holds "%s"; a refusal is given by the form slot %s, what it names, in place '
                          "of the response's verb and object" % (verb, REFUSE, REFUSAL[0]),
                          reason="refusal verb in a response slot", names=["form slot:" + REFUSAL[0]])

    def setting(self, service):
        """"set the T of x to v"."""
        about, of, *value_slots = SETTING
        thing = self.pick(about, self.settable(service))
        owner = self.pick(of, self.owners(thing), optional=True)
        picked = self.picked_out(about, of, thing, owner)
        T, image, value = self.value(value_slots, thing, owner, picked)
        self.say_picked(thing, owner, picked)
        return (T + "_Set", image, value)

    def refusal(self, service, frames):
        """"refuse the request and name x, y and the `r` reason", or "x and y" alone of a form with no reason."""
        what, of, why = REFUSAL
        accepted = self.nameable(service, frames)
        things = [self.take(what, held, accepted) for held in self.each(what) or [None]]
        owned = self.owned(what, of, things)
        reason = self.pick(why, [ANY], optional=True)
        refusing, name = self.refusing(service)
        nouns = self.nouns(owned, name.object, True)
        if reason is not None:
            R = spec_rgl.kid(REASON)
            nouns.append((R + "_Up_k_thing", (R + "_Named", ("CodeLit", reason), (R + "_UseN", (R + "_n",)))))
        return [("PPos", refusing.subject, (refusing.fun, self.arg(REQUEST, REQUEST, True))),
                ("PPos", name.subject, (name.fun, self.joined(nouns, name.object)))]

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
