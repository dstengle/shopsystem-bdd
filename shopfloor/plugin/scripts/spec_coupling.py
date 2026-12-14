"""`spec coupling` (b612, checking r145-r149): the specification service's report of the coupling between the modules
of the context's domain model (`spec/modules/`), each module a context the disentangling (decisions 0129-0133) will make.
A coupling is of the module depended on, by another module, and holds what couples them: each word the other module's
vocabulary layer borrows, an entry of it meaning an element of the module's model (r149, b762, `words`); each element of the module that an
element of the other's model refers to by its word (a relation's or an object attribute's target, a `kind of`, an
operation's object or a parameter naming an object, the operation an event is raised by), named by its kind and id
(r145, `elements`); each requirement of a capability of the other module whose logical form uses a term only the module's
layer holds (r146, `requirements`). The couplings most first (`couplings`), the content of a `returned` response
printed as text (`text`) or as the envelope under `--json`; each tracked Python file of the other module that imports
one of the module's, the module groups declared in `.shop/modules.toml` (r147, b744, decision 0151: spec_coupling_imports,
`imports`, each `<importer> -> <imported>`). A word two modules' layers each define for an element of their own is a
homonym, no reliance: held apart under `homonyms`, of the module of the word's later entry in file order (r148), and
left out of the figures that rank the couplings, so a coupling of homonyms only is listed with none of them."""
import re
from collections import defaultdict
from pathlib import Path

from plumbing import layout
from plumbing.domain_envelope import Response
from plumbing.frontmatter import module_of

KINDS = ("words", "elements", "requirements", "imports")
HELD = KINDS + ("homonyms",)


def _coupling(found, module, by):
    return found.setdefault((module, by), {"module": module, "by": by, **{k: set() for k in HELD}})


def _words(root, found):
    """r149: a word of a module's layer meaning an element another module's model holds, the coupling of that module by
    the word's; r148: a word two modules' layers each define for an element of their own, of each two of them a
    homonym of the coupling of the module of its later entry by the earlier's."""
    import spec_vocabulary
    earlier = defaultdict(list)
    for e in spec_vocabulary.entries(root):
        if e.layer == spec_vocabulary.SHARED or not e.element or not e.element.module:
            continue
        if e.element.module != e.layer:
            _coupling(found, e.element.module, e.layer)["words"].add(e.term)
            continue
        if e.layer in earlier[e.term]:
            continue
        for held in earlier[e.term]:
            _coupling(found, e.layer, held)["homonyms"].add(e.term)
        earlier[e.term].append(e.layer)


def _references(model):
    """(module referring, element referred to) of each reference of one model element to another's object or
    operation."""
    objects = model.objects
    for obj in objects.values():
        named = {t for r in obj.relations for t in r.targets} | {obj.kind_of, obj.form}
        named |= {t for a in obj.attributes if a.type == "object" for t in a.targets}
        yield from ((obj.module, ("object", n)) for n in named if n in objects)
    for service in model.services.values():
        for op in service.operations:
            named = {op.object} | {t for p in op.parameters if p.type == "object" for t in p.targets}
            yield from ((service.module, ("object", n)) for n in named if n in objects)
    for event in model.events:
        found = model.services.get(event.service)
        if found and found.operation(event.operation):
            yield event.module, ("operation", "%s.%s" % (event.service, event.operation))


def _elements(root, found):
    """r145: an element of a module another module's model refers to, the coupling of the module that holds it."""
    import domain_model
    model = domain_model.load(root)
    for by, (kind, name) in _references(model):
        element = model.resolve("%s %s" % (kind, name))
        if element and element.module and by and element.module != by:
            _coupling(found, element.module, by)["elements"].add("%s %s" % (kind, name))


def _requirements(root, found):
    """r146: a requirement of a module's capability that uses a term only another module's layer holds, the coupling
    of that module by the requirement's."""
    import spec_grammar4
    import spec_language
    import spec_lexicon
    import spec_lf
    import spec_read
    import spec_vocabulary
    from model_domain import uses
    layer_of = {e.where: e.layer for e in spec_vocabulary.entries(root)}
    held = defaultdict(set)
    for t in spec_lexicon.read(root).terms:
        if layer_of.get(t.where) not in (None, spec_vocabulary.SHARED):
            held[(t.category, t.term)].add(layer_of[t.where])
    vocab = None
    for path in sorted(layout.located(root).capabilities.glob("*.md")):
        cap = spec_read.capability(path, ("codified-2",))
        module = module_of(cap.frontmatter)
        if not module or cap.problems and not cap.groups:
            continue
        for group in cap.groups:
            for req in group.requirements:
                parsed = spec_language.parse(root, req.text)
                if parsed.tree is None:
                    continue
                vocab = vocab or spec_grammar4.load(root)[0]
                for word in sorted(uses(spec_lf.form(vocab, parsed.tree))):
                    modules = held.get(word, set())
                    for other in sorted(modules - {module}) if module not in modules else ():
                        _coupling(found, other, module)["requirements"].add("%s#%s" % (cap.name, req.id))


def _imports(root, found):
    """r147: a Python file of a module that imports another module's, the coupling of the imported file's module."""
    import spec_coupling_imports
    for module, by, said in spec_coupling_imports.imports(root):
        _coupling(found, module, by)["imports"].add(said)


def _natural(name):
    """`batches#r9` before `batches#r10`."""
    return [int(p) if p.isdigit() else p for p in re.split(r"(\d+)", name)]


def couplings(root):
    """Every coupling between the modules of the context at `root`, most first: each with its `module`, the module
    `by` that depends on it, and its sorted words, elements, requirements, imports and homonyms (no figure of the ranking)."""
    import domain_model
    found = {}
    if domain_model.exists(root):
        _words(root, found)
        _elements(root, found)
        _requirements(root, found)
        _imports(root, found)
    out = [{**c, **{k: sorted(c[k], key=_natural) for k in HELD}} for c in found.values()]
    return sorted(out, key=lambda c: (-sum(len(c[k]) for k in KINDS), c["module"], c["by"]))


def text(found):
    if not found:
        return "no coupling between the modules\n"
    lines = []
    for c in found:
        counts = ", ".join("%d %s" % (len(c[k]), k[:-1] if len(c[k]) == 1 else k)
                           for k in KINDS)
        lines.append("%s by %s: %s" % (c["module"], c["by"], counts))
        lines += ["  %s: %s" % (k[:-1], ", ".join(c[k])) for k in HELD if c[k]]
    return "\n".join(lines) + "\n"


def cmd(args):
    found = {"couplings": couplings(Path(args.root))}
    if not args.json:
        print(text(found["couplings"]), end="")
    return Response("returned", found)


def add_parser(sub):
    sub.add_parser("coupling", help="print the coupling between the modules of the domain model, most first")


COMMANDS = {"coupling": cmd}
