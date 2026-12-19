"""A requirement composed from a line form (composition r1-r3): the form's flat slots (`SLOTS`), each the words of one
element of the domain model, built into a tree of grammar 4 by spec_rgl's and spec_rgl_np's funs, linearised, and read
back by spec_language, so the line returned is one the language reads and its tree the one the line parses to.

The condition is a thing with a value of one of its attributes (`condition attribute` only where two of them have the
value) or with a state, a state verb that takes no object; the trigger an actor the model declares, an operation's verb
and the object its frame takes; the response a service, the verb of an operation or of the request pack (return, keep,
refuse) and its object. A thing is "a K" where the line first names it and "the K" after. A frame that takes more than
one noun phrase has no slots here, so it gives its verb none.

A slot that holds nothing it accepts is refused (`_refuse`), the first in the line's order, naming the slot and every
element it accepts given the slots before it."""
import json
from dataclasses import dataclass

import domain_model
import spec_gf
import spec_grammar4
import spec_language
import spec_lf
import spec_rgl
from plumbing.shop_refused import Refused

CONDITION = ("condition thing", "condition attribute", "condition value", "condition state")
TRIGGER = ("trigger actor", "trigger verb", "trigger object")
RESPONSE = ("response service", "response verb", "response object")
SLOTS = CONDITION + TRIGGER + RESPONSE
REQUEST = "request"     # the request pack's kind: a response's "the request" is the one the trigger makes


@dataclass
class Composed:
    requirement: str
    tree: str
    form: str       # the logical form, as `spec parse --form` shows it


def _bare(text):
    return text.strip().strip("`")


def _refuse(slot, held, accepted):
    accepted = sorted(dict.fromkeys(accepted), key=_bare)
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


class _Builder:
    """The tree of one form over the vocabulary of `root`; `said`, the kinds the line has named so far."""

    def __init__(self, root, form):
        self.vocab, self.form = spec_grammar4.load(root)[0], form
        model = domain_model.load(root)
        named = {t: e.split(".", 1)[-1] for t, e in self.vocab.elements.items()}
        self.actors = [t for t, _ in self.vocab.actors if named.get(t) in model.actors]
        self.services = [t for t, _ in self.vocab.actors if named.get(t) in model.services]
        self.kind_of = dict(self.vocab.actors)
        self.said = set()

    def pick(self, slot, accepted, optional=False):
        """The element of `accepted` the slot holds, read with or without its backticks."""
        held = self.form.get(slot)
        if held is None and optional:
            return None
        found = next((a for a in accepted if held is not None and _bare(a) == _bare(held)), None)
        if found is None:
            _refuse(slot, held, accepted)
        return found

    def noun(self, kind, slot_kind, the=False):
        """The noun phrase of a thing, or of an actor, in a slot of `slot_kind`."""
        if kind in self.kind_of:
            tree, kind = (self.vocab.funs()[kind][0],), self.kind_of[kind]
        else:
            K, det = spec_rgl.kid(kind), "DetThe" if the or kind in self.said else "DetA"
            tree = (K + "_Det", (det,), (K + "_UseN", (K + "_n",)))
        K, S = spec_rgl.kid(kind), spec_rgl.kid(slot_kind)
        return (K + "_Simple", tree) if K == S else ("%s_Up_%s" % (K, S), tree)

    def arg(self, kind, slot_kind, the=False):
        return (spec_rgl.kid(slot_kind) + "_One", self.noun(kind, slot_kind, the))

    def under(self, kind, above):
        return above in self.vocab.ancestors(kind)

    def frames(self, aspect, taken):
        """(verb, its fun, its subject's kind, its object's kind or None) of each frame of at most one noun phrase of
        the verbs of `aspect` that `taken` takes."""
        for n, v in enumerate(self.vocab.verbs, 1):
            if v.aspect != aspect or not taken(v):
                continue
            for m, (subject, pieces) in enumerate(v.frames, 1):
                kinds = [k for _, k in pieces if k is not None]
                if len(kinds) < 2:
                    fun = "e_%s_%s_%d_%d" % (spec_rgl.slug(v.term.term), aspect, n, m)
                    only = v.actors[m - 1] if len(v.actors) >= m else ""     # the one actor its subject names (b847)
                    yield v.term.term, fun, subject, kinds[0] if kinds else None, only

    def condition(self):
        if not any(slot in self.form for slot in CONDITION):
            return ("NoPre",)
        attributes = [(t, "t_%s_%d" % (spec_rgl.slug(t.term), n), ks)
                      for n, (t, ks) in enumerate(self.vocab.attributes, 1) if t.values]
        states = [f for f in self.frames("state", lambda v: True) if f[3] is None and not f[4]]
        holders = {k for _, _, ks in attributes for k in ks} | {f[2] for f in states}
        kinds = self.vocab.kinds
        thing = self.pick("condition thing", [k for k in kinds if holders & set(self.vocab.ancestors(k))])
        mine = {}       # its attributes, by their word, the nearest kind's entry of each
        for above in self.vocab.ancestors(thing):
            for t, T, ks in attributes:
                if above in ks:
                    mine.setdefault(t.term, (t, T, above))
        has = [f for f in states if self.under(thing, f[2])]
        if "condition state" in self.form or (not mine and "condition value" not in self.form):
            state = self.pick("condition state", [f[0] for f in has])
            extra = next((s for s in ("condition attribute", "condition value") if s in self.form), None)
            if extra:
                _refuse(extra, self.form[extra], [])        # a condition is a value or a state
            fun, subject = next((f[1], f[2]) for f in has if f[0] == state)
            cond = (spec_rgl.kid(subject) + "_Holds", ("PPos",), self.arg(thing, subject), (fun,))
        else:
            cond = self.value(thing, mine)
        self.said.add(thing)
        return ("While", ("OneCond", cond))

    def value(self, thing, mine):
        word = self.pick("condition attribute", list(mine), optional=True)
        of = [mine[word]] if word else list(mine.values())
        value = self.pick("condition value", [v for t, _, _ in of for v in t.values])
        of = [entry for entry in of if value in entry[0].values]
        if len(of) > 1:
            _refuse("condition attribute", None, [t.term for t, _, _ in of])
        _, T, kind = of[0]
        return (T + "_IsOf", ("PPos",), ("%s_Of_%s" % (T, spec_rgl.kid(kind)), self.noun(thing, kind)),
                ("%s_v_%s" % (T, spec_rgl.slug(value)),))

    def acts(self, slots, subjects, taken, response=False):
        """[(subject, its frame's kind, the verb phrase)] of a clause's three slots: one for each frame that takes
        them, the kind of the object's slot nearest the object first."""
        who, verb, what = slots
        subject = self.pick(who, subjects)
        mine = [f for f in self.frames("action", taken)
                if self.under(self.kind_of[subject], f[2]) and f[4] in ("", subject)]
        said = self.pick(verb, [f[0] for f in mine])
        mine = [f for f in mine if f[0] == said]
        objects = {f[3] for f in mine} - {None}
        accepted = [k for k in self.vocab.kinds if objects & set(self.vocab.ancestors(k))]
        accepted += [a for a, k in self.vocab.actors if objects & set(self.vocab.ancestors(k))]
        held = self.pick(what, accepted, optional=any(f[3] is None for f in mine))
        if held is None:
            return [(subject, f[2], (f[1],)) for f in mine if f[3] is None]
        above = self.vocab.ancestors(self.kind_of.get(held, held))
        fits = sorted((f for f in mine if f[3] in above), key=lambda f: above.index(f[3]))
        the = response and held == REQUEST
        built = [(subject, f[2], (f[1], self.arg(held, f[3], the))) for f in fits]
        self.said.add(held)
        return built

    def trees(self):
        """Each tree the slots give, one for each pair of frames that take them."""
        pre = self.condition()
        triggers = self.acts(TRIGGER, self.actors, lambda v: v.term.element in self.vocab.operations)
        responses = self.acts(RESPONSE, self.services,
                              lambda v: not v.term.element or v.term.element in self.vocab.operations, response=True)
        for actor, kind, does in triggers:
            event = (spec_rgl.kid(kind) + "_Event", self.arg(actor, kind), does)
            for service, above, act in responses:
                D = spec_rgl.kid(self.kind_of[service])
                said = ("%s_Act_%s" % (D, spec_rgl.kid(above)), ("PPos",), act)
                yield ("When", pre, event, ("OneResp", (D + "_Shall", (self.vocab.funs()[service][0],),
                                                        (D + "_OneAct", said))))


def compose(root, text):
    """The Composed of the line form `text`; refused with the language's own refusal when no tree of its slots
    linearises to a line the language reads as that tree."""
    builder, why = _Builder(root, read(text)), None
    for built in builder.trees():
        tree = str(spec_gf.expr(built))
        line = spec_grammar4.linearise(root, tree)
        parsed = spec_language.parse(root, line)
        if parsed.tree is not None and tree in parsed.trees:
            return Composed(line, parsed.tree, spec_lf.show(spec_lf.form(builder.vocab, parsed.tree)))
        why = why or "%s\n%s" % (line, parsed.refusal or "refused: the line reads as another tree")
    raise Refused("the language does not read the line of the line form: %s" % why,
                  reason="line form whose line the language refuses")
