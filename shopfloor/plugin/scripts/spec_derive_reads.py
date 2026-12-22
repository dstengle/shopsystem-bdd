"""The requirements a query gives (i1884, aggregates r14-r18; decision 0217): of each `use case <service>.<operation>: reads
<element>`, what its operation line says already, as requirements in the grammar, by their `basis`:

- `whole`: asked for with no other parameter, the element is returned;
- `part`: a parameter takes another element that the element has a relation to: with one of it, that one is returned, or,
  of an operation that does not take the element read, the element that has the relation to it ("every note that carries
  the tag");
- `absence`: a reason of the operation's refusal says that a thing does not exist (`<thing> that does not exist`) or that
  a part is not in it (`<part> outside the <thing>`): refused, naming the thing or the part. Another reason gives none.

An operation that takes no parameter of the element is asked by the one that has it (`read terms(module)`, which reads
`term`: "every term in the module"); one that takes neither, by its frame alone. A name begins with the element read
(`capability/part/specification.read-capability/section`). The words are spec_derive_words'; a flag is no thing of the
model, so nothing is said of one."""
import re

from spec_derive_words import Derived, definite, links, slug

BASES = ("whole", "part", "absence")
ABSENT = re.compile(r"(.+) that does not exist")
OUTSIDE = re.compile(r"(.+) outside the (.+)")
EVERY = ("every ", "each ")


def _operation(model, ident):
    service, _, name = ident.rpartition(".")
    return model.services[service].operation(name) if service in model.services else None


def _asked(words, op, case):
    """The thing the operation is asked for: the element read, or the kind of it a parameter takes; else what a parameter
    takes that has the element; else None. What is only `of` the element has it not: a tag of a note is the note's."""
    taken = words.accepted(case.operation, case.element)
    if taken:
        return taken[0]
    held = ((t, _relation(words, t, case.element)) for p in op.parameters for t in p.targets)
    return next((t for t, rel in held if rel and rel.phrase != "of"), None)


def _relation(words, whole, part):
    """The relation the model line of `whole` itself declares to `part`, else to what `part` is a kind of; None with none.
    One of what `whole` is a kind of is no part of it: any file holds a text a person may search for."""
    held = links(words.model, whole)
    return next((rel for rel, target in held if target == part), None) or \
        next((rel for rel, target in held if words.of_kind(part, target)), None)


def _held(words, whole, part, asked=None):
    """What follows a part that is of the thing asked for, itself or `asked`, a kind of it: "of the capability", "in the
    module"."""
    rel, thing = _relation(words, whole, part), definite(words.noun(asked or whole))
    verb = rel and words.verb(whole, rel, part)
    if verb == "holds":
        return " in " + thing
    return " of " + thing if verb in (None, "has") else " that %s %s" % (thing, verb)


def _unheld(words, whole, part):
    """What follows a part that is not of the thing: "that the module does not hold"."""
    rel = _relation(words, whole, part)
    verb = rel and words.verb(whole, rel, part)
    entry = words.entries.get(("relation", "%s.%s" % (whole, rel.phrase))) if rel else None
    base = {None: "have" if rel else "hold", "has": "have", "holds": "hold"}.get(verb) or (entry.term if entry else verb)
    return " that %s does not %s" % (definite(words.noun(whole)), base)


def _whole(words, op, case, asked):
    others = [p.targets[0] if p.targets else p.name for p in op.parameters if p.type != "flag" and asked not in p.targets]
    asks = words.asks(case.operation, asked, without=others)
    if asked and words.accepted(case.operation, case.element):
        return asks, definite(words.noun(asked))
    return asks, _returned(words, op, case, asked)


def _returned(words, op, case, asked):
    """The element read, of an operation that does not take it: "every term in the module", "every note"."""
    several = any(o.kind == "returned" and o.phrase.startswith(EVERY) for o in op.outcomes)
    noun = words.noun(case.element)
    return ("every " + noun if several else definite(noun)) + (_held(words, asked, case.element) if asked else "")


def _linked(words, element, target):
    """What follows an element that links to the target: "that carries the tag", "in the folder"."""
    rel = _relation(words, element, target)
    verb, thing = words.verb(element, rel, target), definite(words.noun(target))
    return " that %s %s" % (verb, thing) if verb else " %s %s" % (rel.phrase, thing)


def _rules(words, op, case):
    """(basis, what it is derived from, text) of what the query gives."""
    ident, asked = case.operation, _asked(words, op, case)
    returns = "When %%s, %s shall return %%s." % words.service(op.service)
    yield "whole", "", returns % _whole(words, op, case, asked)
    taken = words.accepted(ident, case.element)
    for target in dict.fromkeys(t for p in op.parameters for t in p.targets):
        if target in (asked, case.element) or not _relation(words, case.element, target):
            continue
        misfit = _held(words, case.element, target, asked) if taken else ""
        yield "part", slug(target), returns % (
            words.asks(ident, asked, other=target, misfit=misfit),
            definite(words.noun(target)) if taken else
            _returned(words, op, case, asked) + _linked(words, case.element, target))
    for reason in [r for o in op.outcomes if o.kind == "refused" for r in o.reasons]:
        absent, outside = ABSENT.fullmatch(reason), OUTSIDE.fullmatch(reason)
        if not absent and not outside:
            continue
        thing = (absent or outside).group(1)
        misfit = " that does not exist" if absent else _unheld(words, outside.group(2), thing)
        asks = words.asks(ident, thing, clause=misfit) if thing == asked or not asked else \
            words.asks(ident, asked, other=thing, misfit=misfit)
        yield "absence", slug(thing), "If %s, %s" % (asks, words.refuses(ident, thing))


def derive(words):
    """Every derived requirement of each query the domain model declares, in the model's order; none of one for an
    operation it does not declare, which `spec check` names (v_use_case_no_operation)."""
    out = {}
    for case in words.model.use_cases:
        op = _operation(words.model, case.operation)
        if case.change != "reads" or op is None:
            continue
        for basis, source, text in _rules(words, op, case):
            name = "/".join([slug(case.element), basis, slug(case.operation)] + ([source] if source else []))
            out.setdefault(name, Derived(name, basis, case.operation, text))
    return list(out.values())
