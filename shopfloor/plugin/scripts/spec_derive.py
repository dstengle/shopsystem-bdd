"""The requirements an aggregate's structure gives (i1599, the aggregates capability; decision 0207): each structural rule
the domain model declares of a part an aggregate holds, as a requirement in the grammar for each use case whose
operation could break it, derived when asked for (`shop spec derive <aggregate>`) and kept nowhere. Of the part E
a use case adds or removes, by the requirement's `basis`:

- `reference`: E, added, has a relation to another part of the aggregate: one the aggregate does not hold is refused;
- `cardinality`: E, added, has a relation of `one` or `one or more` to another element: none is refused;
- `form`: E, added, or an element it has a relation to that the aggregate does not hold, is `in the <form>`: a text
  outside the form is refused;
- `dependent`: another part of the aggregate has a relation to E, removed: refused while it does;
- `presence`: E, removed, is not in the aggregate: refused.

Of another element, the first three are given only where a parameter of the operation takes it or a kind of it, said by
the one it takes (`Words.accepted`, i1609): declaring a context takes no product actor, so nothing is said of one.

A relation of E to itself gives `reference` and `dependent` alone, the linked one said by the kind of E a parameter of
the operation takes (a need, a kind of job: "a job with a need that is not in the product"), of `dependent` that of any
use case of E ("a need that a job needs"), else by its own noun (`Words.kin`, i1600). A relation to an element outside the aggregate gives none but by `cardinality`
and `form`; one to one of several objects requires none of them alone; one marked `derived`, worked out from others and
kept nowhere, gives none (i1604). A derived requirement is named by its
aggregate, its basis, the operation and what it is derived from (`product/reference/product.declare-job/product-actor`),
never by an `r<n>`, as no capability holds it. Its words are the vocabulary's (`Words`): the operation's verb by its
frame, the actor its `by` allows, the nouns. `by_form` keys them by their logical form, which a requirement that
restates one has too (checking r212, model_domain).
"""
import re
from dataclasses import dataclass

import domain_model
import spec_frames
import spec_grammar4
import spec_held
import spec_language
import spec_lf
import spec_vocabulary
from plumbing.shop_refused import Refused
from spec_rgl_ops import article
from spec_vocabulary_terms import PREPOSITIONS

BASES = ("reference", "cardinality", "form", "dependent", "presence")
REQUIRED = ("one", "one or more")
PERSON = "the person"
SLOT = re.compile(r"<([^>]+)>")


@dataclass(frozen=True)
class Derived:
    name: str       # <aggregate>/<basis>/<service>.<operation>[/<what it is derived from>]
    basis: str      # one of BASES
    operation: str  # `<service>.<operation>`
    text: str       # the requirement, in the grammar


def _a(word):
    """A thing of the kind `word`; an actor or a service named "the ..." as it is."""
    return word if word.startswith("the ") else article(word)


def _the(word):
    return word if word.startswith("the ") else "the " + word


def _slug(*words):
    return "-".join("-".join(words).split())


class Words:
    """How the context's vocabulary says the elements of its model."""

    def __init__(self, root, model):
        self.model, self.entries = model, {}
        for e in spec_vocabulary.entries(root):
            if e.element:
                self.entries.setdefault((e.element.kind, e.element.id), e)

    def noun(self, name):
        """The word of an object, an actor or a service; its own name when no entry says one."""
        found = next((self.entries[k, name] for k in ("object", "actor", "service") if (k, name) in self.entries), None)
        return found.term if found else name

    def service(self, name):
        found = self.entries.get(("service", name))
        return found.term if found else "the %s service" % name

    def actor(self, op):
        """Who requests `op`: the first its `by` allows, else the person, else the first actor the model declares."""
        if op and op.by:
            return _a(self.noun(op.by[0]))
        actors = self.model.actors
        return self.noun(PERSON if PERSON in actors or not actors else next(iter(actors)))

    def accepted(self, ident, element):
        """What the parameters of the operation `ident` take of `element`: itself, or a kind of it at any depth (i1609)."""
        service, _, name = ident.rpartition(".")
        found = self.model.services[service].operation(name) if service in self.model.services else None
        return [t for p in (found.parameters if found else ()) for t in p.targets if self._of_kind(t, element)]

    def _of_kind(self, name, element):
        seen = set()
        while name != element and name in self.model.objects and name not in seen:
            seen.add(name)
            name = self.model.objects[name].kind_of
        return name == element

    def kin(self, part, *operations):
        """The kind of `part` the first of the operations that takes one takes; None with none."""
        return next((t for ident in operations for t in self.accepted(ident, part) if t != part), None)

    def frames(self, kind, ident, default):
        """The frames of the verb of the operation or the relation `ident`, `default` of its third person with none."""
        found = self.entries.get((kind, ident))
        if not found:
            return [default % ident.rpartition(".")[2]]
        return list(found.fields.frames) or [default % spec_frames.s3(found.fields)]

    def asks(self, ident, part, said=None, clause="", other=None, misfit="", without=None):
        """`<actor> <verb> <part>` of the operation `ident`: its frame, the part said as `said` (a part by default) with
        `clause` after it, the element `other` it is asked with, `misfit` after it, and the one `without` it is asked
        without. The part and `other` are said in the frame's place for each, else as a parameter ("with a tag"); of
        several frames one with a place for both is taken first.
        `without` is never said in the frame: the first frame with no place for it, else its place and the preposition
        before it left out. Without the verb's own object ("labels with a tag and without a note") the grammar reads
        no such request, and the requirement has no form."""
        service, _, name = ident.rpartition(".")
        found = self.model.services.get(service)
        op = found.operation(name) if found else None
        subject = op.object if op and op.object else part
        frames = self.frames("operation", ident, "<actor> %%s <%s>" % subject)

        def place(frame, element):
            return next((slot for slot in SLOT.findall(frame) if slot in (element, self.noun(element))), None)
        frame = max(frames, key=lambda f: (bool(place(f, part)), not (without and place(f, without)),
                                           bool(other and place(f, other))))
        if without and place(frame, without):
            frame = re.sub(r"(?: (?:%s))? <%s>" % ("|".join(spec_frames.PREPOSITIONS), re.escape(place(frame, without))),
                           "", frame)
        given, places = [], {"actor": self.actor(op), "agent": self.actor(op)}
        for element, words in ((part, (said or _a(self.noun(part))) + clause),
                               (other, _a(self.noun(other)) + misfit if other else "")):
            if element and place(frame, element) and place(frame, element) not in places:
                places[place(frame, element)] = words
            elif element:
                given.append(words)
        text = SLOT.sub(lambda slot: places.get(slot[1]) or _a(self.noun(slot[1])), frame).rstrip(".")
        phrases = (["with " + " and ".join(given)] if given else []) + \
                  (["without " + _a(self.noun(without))] if without else [])
        return " ".join([text] + [" and ".join(phrases)] * bool(phrases))

    def relates(self, obj, rel, target):
        """`<obj> <relation> <target>` with both introduced: "a job has a product actor"."""
        a, b = _a(self.noun(obj)), _a(self.noun(target))
        if rel.phrase == "of":      # the K of x is what x has
            return "%s has %s" % (b, a)
        if rel.phrase in ("has", "holds"):
            return "%s %s %s" % (a, rel.phrase, b)
        if rel.phrase in PREPOSITIONS:
            return "%s %s %s exists" % (a, rel.phrase, b)
        return "%s %s %s" % (a, self.verb(obj, rel, target), b)

    def verb(self, obj, rel, target):
        """The words between the two sides of a relation: "has", "cites"; None of one a preposition says."""
        if rel.phrase in ("has", "holds"):
            return rel.phrase
        if rel.phrase in PREPOSITIONS or rel.phrase == "of":
            return None
        frames = self.frames("relation", "%s.%s" % (obj, rel.phrase), "<from> %s <to>")
        parts = SLOT.split(next((f for f in frames if target in SLOT.findall(f)), frames[0]))
        return parts[2].strip() if len(parts) >= 4 else rel.phrase

    def outside(self, aggregate):
        """What follows a part the aggregate does not hold: of one the context has its own of (its noun's `This:`), "that
        is not in the product"; of another, which no word before it gives, "that no note holds"."""
        found = self.entries.get(("object", aggregate))
        if found and found.fields.this:
            return " that is not in %s" % _the(found.term)
        return " that no %s holds" % self.noun(aggregate)

    def refuses(self, ident, named=None):
        return "then %s shall refuse the request%s." % (self.service(ident.rpartition(".")[0]),
                                                       " and name %s" % _the(self.noun(named)) if named else "")


def _links(model, name):
    """(relation, target) of each relation of the object `name` that is kept: none marked `derived` (i1604)."""
    obj = model.objects.get(name)
    return [(rel, t) for rel in (obj.relations if obj else ()) if not rel.derived for t in rel.targets]


def _form(model, name):
    return model.objects[name].form if name in model.objects else ""


def _added(words, aggregate, held, case):
    """(basis, what it is derived from, text) of what adding the part gives."""
    model, part, op, outside = words.model, case.element, case.operation, words.outside(aggregate)
    for rel, target in _links(model, part):
        taken = words.accepted(op, target)
        if not taken:       # a request of the operation cannot say the other one (i1609)
            continue
        other = words.kin(part, op) or part if target == part else target if target in taken else taken[0]
        if target in held:
            yield "reference", _slug(target), "If %s, %s" % (words.asks(op, part, other=other, misfit=outside),
                                                              words.refuses(op, other))
        if target == part:      # one that requires another of its kind would leave no first
            continue
        if rel.card in REQUIRED and len(rel.targets) == 1:
            yield "cardinality", _slug(target), "If %s, %s" % (words.asks(op, part, without=other), words.refuses(op))
        if target not in held and _form(model, target):
            misfit = " that does not conform to %s" % _the(words.noun(_form(model, target)))
            yield "form", _slug(target), "If %s, %s" % (words.asks(op, part, other=other, misfit=misfit),
                                                        words.refuses(op, other))
    if _form(model, part):
        misfit = " that does not conform to %s" % _the(words.noun(_form(model, part)))
        yield "form", _slug(part), "If %s, %s" % (words.asks(op, part, clause=misfit), words.refuses(op, part))


def _linked(words, rel, part, op):
    """The refusal of removing a part while another of its kind is linked to it: "a need that a job needs", the one that
    links named where the removed one has a word of its own, as nothing else tells the two apart."""
    kin = words.kin(part, op, *(c.operation for c in words.model.use_cases if c.element == part))
    verb, said = words.verb(part, rel, part), words.noun(kin or part)
    if verb:
        clause = " that %s %s" % (_a(words.noun(part)), verb)
        return "If %s, %s" % (words.asks(op, part, said=_a(said), clause=clause), words.refuses(op, part if kin else None))
    return "While %s, if %s, %s" % (words.relates(part, rel, kin or part), words.asks(op, part, said=_the(said)),
                                    words.refuses(op))


def _removed(words, aggregate, held, case):
    """(basis, what it is derived from, text) of what removing the part gives."""
    part, op = case.element, case.operation
    for other in held:
        for rel, target in _links(words.model, other):
            if target == part and other == part:
                yield "dependent", _slug(other, rel.phrase), _linked(words, rel, part, op)
            elif target == part:
                asked = words.asks(op, part, said=_the(words.noun(part)))
                yield "dependent", _slug(other, rel.phrase), "While %s, if %s, %s" % (
                    words.relates(other, rel, part), asked, words.refuses(op, other))
    yield "presence", "", "If %s, %s" % (words.asks(op, part, clause=words.outside(aggregate)), words.refuses(op, part))


def derive(root, aggregate):
    """Every derived requirement of `aggregate`, use case by use case in the model's order; an aggregate the domain model
    does not declare refused, naming it."""
    model = domain_model.load(root)
    found = [a for a in model.aggregates if a.name == aggregate]
    if not found:
        raise Refused("no domain model declares the {names} %s" % aggregate, reason="aggregate outside the domain model",
                      names=["parameter:aggregate"])
    words, out = Words(root, model), {}
    held = list(dict.fromkeys(part for a in found for part in a.holds))
    for case in model.use_cases:
        if case.element not in held:
            continue
        rules = _added if case.change == "adds" else _removed
        for basis, source, text in rules(words, aggregate, held, case):
            name = "/".join([_slug(aggregate), basis, _slug(case.operation)] + ([source] if source else []))
            out.setdefault(name, Derived(name, basis, case.operation, text))
    return list(out.values())


def every(root):
    """The derived requirements of every aggregate the domain model declares, once a held state."""
    return spec_held.memo(root, ("spec_derive.every",), lambda: [
        d for name in dict.fromkeys(a.name for a in domain_model.load(root).aggregates) for d in derive(root, name)])


def forms(root):
    """(derived requirement, logical form, refusal) of each of `every`: a form and None, or None and why it has none."""
    out = []
    for d in every(root):
        parsed = spec_language.parse(root, d.text)
        form = spec_lf.form(spec_grammar4.load(root)[0], parsed.tree) if parsed.tree is not None else None
        out.append((d, form, None if form is not None else parsed.refusal))
    return out


def by_form(root):
    """{logical form, as `spec parse --form` writes it: [the name of each derived requirement of it]} of every
    aggregate the domain model declares; one whose words the vocabulary does not say yet has no form."""
    out = {}
    for d, form, _ in forms(root):
        if form is not None:
            out.setdefault(spec_lf.show(form), []).append(d.name)
    return out
