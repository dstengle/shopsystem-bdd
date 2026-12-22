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

The requirements a query gives, a use case that reads an element, are spec_derive_reads' (i1884): `every` holds them
beside the aggregates', and `of_use_case` gives those of one use case, of either kind.
"""
import domain_model
import spec_derive_reads
import spec_grammar4
import spec_held
import spec_language
import spec_lf
from plumbing.shop_refused import Refused
from spec_derive_words import Derived, Words, definite, introduced, links, slug

BASES = ("reference", "cardinality", "form", "dependent", "presence")
REQUIRED = ("one", "one or more")


def _form(model, name):
    return model.objects[name].form if name in model.objects else ""


def _added(words, aggregate, held, case):
    """(basis, what it is derived from, text) of what adding the part gives."""
    model, part, op, outside = words.model, case.element, case.operation, words.outside(aggregate)
    for rel, target in links(model, part):
        taken = words.accepted(op, target)
        if not taken:       # a request of the operation cannot say the other one (i1609)
            continue
        other = words.kin(part, op) or part if target == part else target if target in taken else taken[0]
        if target in held:
            yield "reference", slug(target), "If %s, %s" % (words.asks(op, part, other=other, misfit=outside),
                                                              words.refuses(op, other))
        if target == part:      # one that requires another of its kind would leave no first
            continue
        if rel.card in REQUIRED and len(rel.targets) == 1:
            yield "cardinality", slug(target), "If %s, %s" % (words.asks(op, part, without=(other,)), words.refuses(op))
        if target not in held and _form(model, target):
            misfit = " that does not conform to %s" % definite(words.noun(_form(model, target)))
            yield "form", slug(target), "If %s, %s" % (words.asks(op, part, other=other, misfit=misfit),
                                                        words.refuses(op, other))
    if _form(model, part):
        misfit = " that does not conform to %s" % definite(words.noun(_form(model, part)))
        yield "form", slug(part), "If %s, %s" % (words.asks(op, part, clause=misfit), words.refuses(op, part))


def _linked(words, rel, part, op):
    """The refusal of removing a part while another of its kind is linked to it: "a need that a job needs", the one that
    links named where the removed one has a word of its own, as nothing else tells the two apart."""
    kin = words.kin(part, op, *(c.operation for c in words.model.use_cases if c.element == part and c.change != "reads"))
    verb, said = words.verb(part, rel, part), words.noun(kin or part)
    if verb:
        clause = " that %s %s" % (introduced(words.noun(part)), verb)
        return "If %s, %s" % (words.asks(op, part, said=introduced(said), clause=clause),
                               words.refuses(op, part if kin else None))
    return "While %s, if %s, %s" % (words.relates(part, rel, kin or part), words.asks(op, part, said=definite(said)),
                                    words.refuses(op))


def _removed(words, aggregate, held, case):
    """(basis, what it is derived from, text) of what removing the part gives."""
    part, op = case.element, case.operation
    for other in held:
        for rel, target in links(words.model, other):
            if target == part and other == part:
                yield "dependent", slug(other, rel.phrase), _linked(words, rel, part, op)
            elif target == part:
                asked = words.asks(op, part, said=definite(words.noun(part)))
                yield "dependent", slug(other, rel.phrase), "While %s, if %s, %s" % (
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
        if case.element not in held or case.change == "reads":
            continue
        rules = _added if case.change == "adds" else _removed
        for basis, source, text in rules(words, aggregate, held, case):
            name = "/".join([slug(aggregate), basis, slug(case.operation)] + ([source] if source else []))
            out.setdefault(name, Derived(name, basis, case.operation, text))
    return list(out.values())


def every(root):
    """The derived requirements of every aggregate and of every query the domain model declares, once a held state."""
    return spec_held.memo(root, ("spec_derive.every",), lambda: _every(root, domain_model.load(root)))


def _every(root, model):
    return [d for name in dict.fromkeys(a.name for a in model.aggregates) for d in derive(root, name)] + \
        spec_derive_reads.derive(Words(root, model))


def of_use_case(root, operation):
    """Every derived requirement of the use case of `operation`, `<service>.<operation>`; one the domain model does not
    declare refused, naming it."""
    operation = " ".join(operation.split())
    if operation not in [case.operation for case in domain_model.load(root).use_cases]:
        raise Refused("no domain model declares the use case {names}", reason="use case outside the domain model",
                      names=["use case:%s" % operation])
    return [d for d in every(root) if d.operation == operation]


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
    aggregate and query the domain model declares; one whose words the vocabulary does not say yet has no form."""
    out = {}
    for d, form, _ in forms(root):
        if form is not None:
            out.setdefault(spec_lf.show(form), []).append(d.name)
    return out
