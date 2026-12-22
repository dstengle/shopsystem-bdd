"""How a derived requirement (spec_derive, spec_derive_reads) says the elements of the domain model: the vocabulary's words
(`Words`), the operation's verb by its frame, the actor its `by` allows, the nouns; and the record of one (`Derived`)."""
import re
from dataclasses import dataclass

import spec_frames
import spec_vocabulary
from spec_rgl_ops import article
from spec_vocabulary_terms import PREPOSITIONS

PERSON = "the person"
SLOT = re.compile(r"<([^>]+)>")


@dataclass(frozen=True)
class Derived:
    name: str       # <aggregate, or element read>/<basis>/<service>.<operation>[/<what it is derived from>]
    basis: str      # one of spec_derive's BASES, or of spec_derive_reads'
    operation: str  # `<service>.<operation>`
    text: str       # the requirement, in the grammar


def introduced(word):
    """A thing of the kind `word`; an actor or a service named "the ..." as it is."""
    return word if word.startswith("the ") else article(word)


def definite(word):
    return word if word.startswith("the ") else "the " + word


def slug(*words):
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
            return introduced(self.noun(op.by[0]))
        actors = self.model.actors
        return self.noun(PERSON if PERSON in actors or not actors else next(iter(actors)))

    def accepted(self, ident, element):
        """What the parameters of the operation `ident` take of `element`: itself, or a kind of it at any depth (i1609)."""
        service, _, name = ident.rpartition(".")
        found = self.model.services[service].operation(name) if service in self.model.services else None
        return [t for p in (found.parameters if found else ()) for t in p.targets if self.of_kind(t, element)]

    def of_kind(self, name, element):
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

    def asks(self, ident, part, said=None, clause="", other=None, misfit="", without=()):
        """`<actor> <verb> <part>` of the operation `ident`: its frame, the part said as `said` (a part by default) with
        `clause` after it, the element `other` it is asked with, `misfit` after it, and those `without` it is asked
        without. The part and `other` are said in the frame's place for each, else as a parameter ("with a tag"); of
        several frames one with a place for both is taken first.
        One of `without` is never said in the frame: the first frame with no place for one, else its place and the
        preposition before it left out. With no `part`, the frame alone is said ("lists the notes").
        Without the verb's own object ("labels with a tag and without a note") the grammar reads
        no such request, and the requirement has no form."""
        service, _, name = ident.rpartition(".")
        found = self.model.services.get(service)
        op = found.operation(name) if found else None
        subject = op.object if op and op.object else part
        frames = self.frames("operation", ident, "<actor> %%s <%s>" % subject)

        def place(frame, element):
            return next((slot for slot in SLOT.findall(frame) if slot in (element, self.noun(element))), None)
        frame = max(frames, key=lambda f: (bool(place(f, part)), not any(place(f, w) for w in without),
                                           bool(other and place(f, other))))
        for slot in filter(None, [place(frame, w) for w in without]):
            frame = re.sub(r"(?: (?:%s))? <%s>" % ("|".join(spec_frames.PREPOSITIONS), re.escape(slot)), "", frame)
        given, places = [], {"actor": self.actor(op), "agent": self.actor(op)}
        for element, words in ((part, (said or introduced(self.noun(part))) + clause if part else ""),
                               (other, introduced(self.noun(other)) + misfit if other else "")):
            if element and place(frame, element) and place(frame, element) not in places:
                places[place(frame, element)] = words
            elif element:
                given.append(words)
        text = SLOT.sub(lambda slot: places.get(slot[1]) or introduced(self.noun(slot[1])), frame).rstrip(".")
        phrases = (["with " + " and ".join(given)] if given else []) + \
                  (["without " + " and ".join(introduced(self.noun(w)) for w in without)] if without else [])
        return " ".join([text] + [" and ".join(phrases)] * bool(phrases))

    def relates(self, obj, rel, target):
        """`<obj> <relation> <target>` with both introduced: "a job has a product actor"."""
        a, b = introduced(self.noun(obj)), introduced(self.noun(target))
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
            return " that is not in %s" % definite(found.term)
        return " that no %s holds" % self.noun(aggregate)

    def refuses(self, ident, named=None):
        return "then %s shall refuse the request%s." % (self.service(ident.rpartition(".")[0]),
                                                       " and name %s" % definite(self.noun(named)) if named else "")


def links(model, name):
    """(relation, target) of each relation of the object `name` that is kept: none marked `derived` (i1604)."""
    obj = model.objects.get(name)
    return [(rel, t) for rel in (obj.relations if obj else ()) if not rel.derived for t in rel.targets]
