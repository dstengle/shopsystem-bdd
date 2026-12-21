"""What the form slots of a line form accept, and the noun phrases their elements give (composition r1-r19, r21-r23,
r26-r30): the facts of a context's vocabulary that spec_compose builds a line by and spec_compose_slots lists, so that
a slot is listed with the elements a refusal of it names.

The actor of a trigger is an actor the model declares or an object of it that is a kind of agent, by its noun
(`agents`).

A thing is "a K" where the line first names it and "the K" after; with an owner it is "the K of" the owner, by a
relation row `of` of the thing or of a kind above it (`owners`), unless its `Picked` says another
determiner. A frame takes an object and, after a fixed word, a second object ("joins an item to an epic"); one of more
noun phrases has no slots here, so it gives its verb none.
A parameter is one the operation of a trigger's verb declares after its object (spec_rgl_ops' `said`); its
value is one of its values, a thing its type names, or, of a text, a number, a time or a version, any code
(`ANY`), and its owner a thing with the attribute the parameter names."""
from typing import NamedTuple

import domain_model
import spec_grammar4
import spec_rgl
import spec_rgl_ops
import spec_value_kinds

REQUEST = "request"     # the request pack's kind: a response's "the request" is the one the trigger makes
REFUSE = "refuse"       # its verb: a service refuses a request
REASON = "reason"       # its kind: a refusal names one by a code
ANY = "any text that is no word of the vocabulary"     # what a slot of a code accepts


class Frame(NamedTuple):
    verb: str
    fun: str
    subject: str        # its subject's kind
    object: str         # its object's kind, or None
    second: str         # the kind it takes after a fixed word beside its object, or None
    only: str           # the one actor its subject names (b847), or ""
    entry: object       # the spec_rgl_vocab.Verb it is of


class Picked(NamedTuple):
    """How a thing is picked out (spec_compose_picked)."""
    det: object = None      # its determiner's fun, or a count's tree; None: "the" of one the line has named, else "a"
    clause: object = None   # its common noun's tree -> that tree with the relative clause after it
    related: str = None     # the thing the clause names
    of: tuple = None        # its owner's Picked
    order: tuple = None     # (an order's fun, whether it takes the common noun, its direction's): spec_compose_ordered


PLAIN = Picked()


def bare(text):
    return text.strip().strip("`")


def ordered(accepted):
    """The elements a slot accepts, each once, as a refusal names them and `spec slots` lists them."""
    return sorted(dict.fromkeys(accepted), key=bare)


def held_of(accepted, held):
    """The element of `accepted` that `held` says, with or without its backticks, or None."""
    return next((a for a in accepted if held is not None and bare(a) == bare(held)), None)


class Facts:
    """The facts of the context at `root` for the line form `form`; `said`, the kinds the line has named so far."""

    def __init__(self, root, form):
        self.vocab, self.form = spec_grammar4.load(root)[0], form
        model = domain_model.load(root)
        named = {t: e.split(".", 1)[-1] for t, e in self.vocab.elements.items()}
        self.actors = [t for t, _ in self.vocab.actors if named.get(t) in model.actors]
        self.services = [t for t, _ in self.vocab.actors if named.get(t) in model.services]
        self.agents = self.actors + [k for k in self.vocab.kinds if "agent" in self.vocab.ancestors(k)[1:]
                                     and (k in self.vocab.objects or k in model.objects)]     # a trigger's
        self.service_of = {t: named[t] for t in self.services}      # its name in the model
        self.kind_of = dict(self.vocab.actors)
        self.said = set()

    def above(self, held):
        """The kinds a thing or an actor is of, nearest first."""
        return self.vocab.ancestors(self.kind_of.get(held, held))

    def under(self, kind, above):
        return above in self.vocab.ancestors(kind)

    def of_kinds(self, kinds):
        """The things and the actors of one of `kinds`."""
        kinds = set(kinds)
        return ([k for k in self.vocab.kinds if kinds & set(self.vocab.ancestors(k))]
                + [a for a, k in self.vocab.actors if kinds & set(self.vocab.ancestors(k))])

    def noun(self, kind, slot_kind, the=False, owner=None, picked=PLAIN):
        """The noun phrase of a thing, of an actor, or of a parameter a refusal names, in a slot of `slot_kind`; of
        `owner` when one is given; with the determiner and the relative clause of `picked`."""
        if kind not in self.kind_of and kind not in self.vocab.kinds:
            return ("k_parameter_Up_" + spec_rgl.kid(slot_kind), ("p_%s_NP" % spec_rgl.slug(kind),))
        if kind in self.kind_of:
            tree, kind = (self.vocab.funs()[kind][0],), self.kind_of[kind]
        else:
            det = picked.det or ("DetThe" if the or owner or kind in self.said else "DetA")
            named = self.common(kind, owner, picked)
            tree = (spec_rgl.kid(kind) + "_Det", det if isinstance(det, tuple) else (det,), named)
            if picked.order:
                fun, every, direction = picked.order
                tree = (fun, named if every else tree, (direction,))
        K, S = spec_rgl.kid(kind), spec_rgl.kid(slot_kind)
        return (K + "_Simple", tree) if K == S else ("%s_Up_%s" % (K, S), tree)

    def common(self, kind, owner, picked):
        """The common noun of a thing: its noun with its owner or its relative clause, and no determiner."""
        K = spec_rgl.kid(kind)
        named = (K + "_UseN", (K + "_n",))
        if owner:
            fun, above = self.owners(kind)[owner]
            named = (fun, (K + "_n",), self.noun(owner, above, picked=picked.of or PLAIN))
        return picked.clause(named) if picked.clause else named

    def arg(self, kind, slot_kind, the=False, owner=None, picked=PLAIN):
        return (spec_rgl.kid(slot_kind) + "_One", self.noun(kind, slot_kind, the, owner, picked))

    def owners(self, thing):
        """{owner: (the modifier's fun, its kind there)} of what a thing may be "the K of", by its own `of` rows and
        those of the kinds above it, the nearest first (spec_rgl_np's `rows` and `inherited`)."""
        if thing in self.kind_of or thing not in self.vocab.kinds:
            return {}
        funs = {}
        for above in self.vocab.ancestors(thing):
            for n, (k1, word, k2) in enumerate(self.vocab.rows, 1):
                if k1 == above and word == "of":
                    funs.setdefault(k2, "r%d_of%s_Mod" % (n, "" if above == thing else "_" + spec_rgl.kid(thing)))
        found = {}
        for owner in self.of_kinds(funs):
            kind = next(k for k in self.above(owner) if k in funs)
            found[owner] = (funs[kind], kind)
        return found

    def frames(self, aspect, taken):
        """Each Frame of at most two noun phrases of the verbs of `aspect` that `taken` takes, given the verb and what
        the frame has after it."""
        for n, v in enumerate(self.vocab.verbs, 1):
            if v.aspect != aspect:
                continue
            for m, (subject, pieces) in enumerate(v.frames, 1):
                kinds = [k for _, k in pieces if k is not None]
                if len(kinds) < 3 and taken(v, pieces):
                    yield Frame(v.term.term, "e_%s_%s_%d_%d" % (spec_rgl.slug(v.term.term), aspect, n, m), subject,
                                *(kinds + [None, None])[:2], v.actors[m - 1] if len(v.actors) >= m else "", v)

    def attributes(self, ordered=False):
        """(attribute, its fun's stem, the kinds it is of) of each attribute that has values, or that has a value order
        (`ordered`)."""
        return [(t, "t_%s_%d" % (spec_rgl.slug(t.term), n), ks) for n, (t, ks) in enumerate(self.vocab.attributes, 1)
                if (spec_value_kinds.value_order(t) if ordered else t.values)]

    def attributes_of(self, thing, ordered=False):
        """{its word: (attribute, stem, kind)} of the attributes of a thing, the nearest kind's entry of each."""
        mine, attributes = {}, self.attributes(ordered)
        for above in self.above(thing):
            for t, T, ks in attributes:
                if above in ks:
                    mine.setdefault(t.term, (t, T, above))
        return mine

    def states(self):
        """The frames of the state verbs that take no object."""
        return [f for f in self.frames("state", lambda v, after: True) if f.object is None and not f.only]

    def states_of(self, thing):
        """The states of a thing, or of every thing with None."""
        return [f for f in self.states() if thing is None or self.under(thing, f.subject)]

    def holdings(self, thing, holds):
        """{other: (the state's fun, the thing's kind there, the other's)} of what a thing, or any with None, may hold
        (`holds`) or be in, by the relation rows `in` of its own kind and of those above it, the nearest first."""
        rows = [(("r%d_in_Holds" % n, k2, k1) if holds else ("r%d_in_In" % n, k1, k2))
                for n, (k1, word, k2) in enumerate(self.vocab.rows, 1) if word == "in"]
        above = self.above(thing) if thing else []
        rows = [row for row in rows if thing is None or row[1] in above]
        found = {}
        for other in self.of_kinds(theirs for _, _, theirs in rows):
            kinds = self.above(other)
            found[other] = min((row for row in rows if row[2] in kinds),
                               key=lambda row: (above.index(row[1]) if above else 0) + kinds.index(row[2]))
        return found

    def valued(self):
        """The things with an attribute that has values."""
        holders = {k for _, _, ks in self.attributes() for k in ks}
        return [k for k in self.vocab.kinds if holders & set(self.vocab.ancestors(k))]

    def things(self):
        """The things a condition may be of: each with an attribute that has values, with a state, or in a relation of
        a thing that holds another."""
        holders = ({k for _, _, ks in self.attributes() for k in ks} | {f.subject for f in self.states()}
                   | {k for k1, word, k2 in self.vocab.rows if word == "in" for k in (k1, k2)})
        return [k for k in self.vocab.kinds if holders & set(self.vocab.ancestors(k))]

    def settable(self, service):
        """The things an attribute of which a service may set: "set" is an agent's act (spec_rgl's `setters`)."""
        return self.valued() if service is None or "agent" in self.above(service) else []

    def triggers(self, verb, after):
        """Whether a trigger takes a frame: an operation's verb, or an intransitive one, of no operation and with
        nothing `after` it ("a session starts", i1765)."""
        return verb.term.element in self.vocab.operations or not (verb.term.element or after)

    def responds(self, verb, after):
        return not verb.term.element or verb.term.element in self.vocab.operations

    def answers(self, verb, after):
        """Whether the response verb's slot takes a frame: one a response does, but refuse, the refusal slots' (r49)."""
        return verb.term.term != REFUSE and self.responds(verb, after)

    def own(self, service, frames):
        """Those of `frames` whose verb is of an operation of `service`, or of no operation; all of them with no service
        given."""
        operations = [(f, self.vocab.operations.get(f.entry.term.element)) for f in frames]
        return [f for f, op in operations if service is None or op is None or op.service == self.service_of[service]]

    def acting(self, subjects, taken, second=False):
        """The action frames that one of `subjects` is a subject of, of the verbs `taken` takes; those of a second
        object only where the act has a slot for it (`second`)."""
        return [f for f in self.frames("action", taken) if (second or f.second is None) and
                any(f.subject in self.above(s) and f.only in ("", s) for s in subjects)]

    def objects(self, frames):
        """The things and the actors that the object of one of `frames` may be."""
        return self.of_kinds({f.object for f in frames} - {None})

    def seconds(self, frames):
        """The things and the actors that the second object of one of `frames` may be."""
        return self.of_kinds({f.second for f in frames} - {None})

    def parameters(self, frames, named=()):
        """{name: [(frame, operation id, parameter)]} of the parameters of the requests `frames` make, but `named`."""
        found = {}
        for f in frames:
            op = self.vocab.operations.get(f.entry.term.operation)
            for p in spec_rgl_ops.said(op) if op else ():
                if p.name not in named:
                    found.setdefault(p.name, []).append((f, f.entry.term.operation, p))
        return found

    def parameter_values(self, entries):
        """What the value of a parameter, one `parameters` gives the entries of, may be."""
        accepted = []
        for _, _, p in entries:
            if p.type == "values":
                accepted += ["`%s`" % v for v in p.values]
            elif p.type == "object":
                accepted += self.of_kinds(k for k in p.targets if k in self.vocab.kinds)
            elif p.type != "flag":
                accepted.append(ANY)
        return accepted

    def parameter_attributes(self, p):
        """[(stem, its kinds)] of the attributes whose word is the parameter's name (param-of)."""
        return [(T, self.vocab.attributes[int(T.rsplit("_", 1)[1]) - 1][1])
                for T in spec_rgl_ops.attributes(self.vocab, p)]

    def parameter_owners(self, entries, value):
        """The things whose attribute gives the parameter its value, or, with a thing for its value, that thing's
        owners."""
        if value is not None:
            objects = [p for _, _, p in entries if p.type == "object"]
            return list(self.owners(value)) if objects and value in self.vocab.kinds else []
        return self.of_kinds(k for _, _, p in entries for _, ks in self.parameter_attributes(p) for k in ks)

    def refusing(self, service):
        """(the frame a service refuses the request by, the frame it names a thing by), None without them both."""
        mine = self.acting(self.services if service is None else [service], self.responds)
        refuse = next((f for f in mine if f.verb == REFUSE and f.object == REQUEST), None)
        name = next((f for f in mine if f.verb == "name" and f.object == "thing"), None)
        return (refuse, name) if refuse and name and REASON in self.vocab.kinds else None

    def nameable(self, service, frames):
        """What a refusal may name beside its reason: a thing, an actor, or a parameter of the request refused."""
        if not self.refusing(service):
            return []
        named = set(spec_rgl_ops.parameter_nps(self.vocab)) & set(self.parameters(frames))
        return [t for t in self.objects(self.refusing(service)[1:]) if t != REASON] + sorted(named)
