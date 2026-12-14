"""The contract form (b547, checking r64-r66; the contracts design's C-1, decision 0117): what a bounded context
publishes at a version in its own words, `contract.toml`, prepared by `spec prepare --contract <version>` from its
domain model and requirements and printed, nothing written; `spec publish` keeps it (contract_publish, b348).

The form: `context` (the id of `spec/index.md`) and `version` at the top, a kept contract's `status` (`published` or
`superseded`), `requirements`, every requirement of the context as `<capability>#r<n>: <line>`, and `terms`, every
term of its own (no pack's) as `<term> (<part of speech>): <text>` (b348); a table `[objects."<object>"]` of each
object (`module`, `kind_of`, `attributes`, `lifecycles`, `relations`, each written as the model block writes it, a
relation `<phrase> → <object> (<cardinality>)`, the cardinality possibly blank, b981); a
table `[operations."<service>.<operation>"]` of each operation (`parameters`, each `<name> (<type>)`; `outcomes`, each
`<kind> → <phrase>`; `reasons`, its refusal's; `requirements`, the requirements that govern it as `spec annotate`
gathers them, `<capability>#r<n>: <line>`; `properties`, domain_model_props'); a table `[events."<phrase>"]` of each
event (`raised_by`, `properties`). Every value but the top's and `module`, `kind_of` and `raised_by` is a list of
strings. `render(root, version)` gives the contract's text, `problems(text)` what keeps a text (or its
bytes) from conforming, `readable(text)` the parts of it that conform (b621: what reads a held contract out of the form
never crashes on it).
"""
import json
import re
import tomllib

from plumbing import layout

TOP = {"context": str, "version": str}
OPTIONAL = {"status": str, "requirements": list, "terms": list}
TABLES = {"objects": {"module": str, "kind_of": str, "attributes": list, "lifecycles": list, "relations": list},
          "operations": {"parameters": list, "outcomes": list, "reasons": list, "requirements": list,
                         "properties": list},
          "events": {"raised_by": str, "properties": list}}
NAME = r"[^\s→|()](?:[^→|()]*[^\s→|()])?"
RELATION = re.compile(r"[^\s→](?:[^→]*[^\s→])? → %s(?: \| %s)* \([^()]*\)" % (NAME, NAME))


def _string(value):
    return json.dumps(value, ensure_ascii=False)


def _table(header, entries):
    out = ["", "[%s]" % header]
    for key, value in entries:
        if isinstance(value, str):
            out.append("%s = %s" % (key, _string(value)))
        elif value:
            out += ["%s = [" % key] + ["  %s," % _string(v) for v in value] + ["]"]
    return out


def _attribute(a):
    if a.type == "values":
        return "%s: %s" % (a.name, (" < " if a.ordered else " | ").join(a.values))
    if a.type == "object":
        return "%s → %s" % (a.name, " | ".join(a.targets))
    return "%s (%s)" % (a.name, a.type)


def _object(obj):
    return _table("objects.%s" % _string(obj.name), [
        ("module", obj.module or []), ("kind_of", obj.kind_of or []),
        ("attributes", [_attribute(a) for a in obj.attributes]),
        ("lifecycles", ["%s: %s" % (lc.attribute, "; ".join("%s → %s" % t for t in lc.transitions))
                        for lc in obj.lifecycles]),
        ("relations", ["%s → %s (%s%s)" % (r.phrase, " | ".join(r.targets), r.card, ", derived" if r.derived else "")
                       for r in obj.relations])])


def _parameter(p):
    if p.type == "values":
        return "%s (values: %s)" % (p.name, " | ".join(p.values))
    if p.type == "object":
        return "%s (object: %s)" % (p.name, " | ".join(p.targets))
    return "%s (%s)" % (p.name, p.type)


def _operation(service, op, governs):
    ident = "%s.%s" % (service, op.name)
    return _table("operations.%s" % _string(ident), [
        ("parameters", [_parameter(p) for p in op.parameters]),
        ("outcomes", [o.kind + (" → %s" % o.phrase if o.phrase else "") for o in op.outcomes]),
        ("reasons", [r for o in op.outcomes for r in o.reasons]),
        ("requirements", ["%s: %s" % pair for pair in governs.get(ident, [])]),
        ("properties", [p.text for p in op.properties])])


def _event(event):
    return _table("events.%s" % _string(event.phrase), [
        ("raised_by", "%s.%s" % (event.service, event.operation)),
        ("properties", [p.text for p in event.properties])])


def _terms(root):
    import spec_lexicon
    return ["%s (%s): %s" % (t.term, t.label or t.category, t.text) if t.text else "%s (%s)" % (t.term, t.label or
            t.category) for t in spec_lexicon.read(root).terms]


def render(root, version):
    """The contract of the context at `root` at `version`, in the contract form."""
    import adapter_annotate
    import domain_model
    from model_parse import frontmatter
    model = domain_model.load(root)
    head, _ = frontmatter(layout.located(root).index.read_text(encoding="utf-8"))
    governs = adapter_annotate.governing(root)
    out = ["context = %s" % _string(str(head.get("id", ""))), "version = %s" % _string(version)]
    lines = ["%s: %s" % (i, " ".join(t.split())) for i, t in adapter_annotate.requirement_lines(root)]
    out += _table("", [("requirements", lines), ("terms", _terms(root))])[2:]     # top-level keys, no header
    for name in sorted(model.objects):
        out += _object(model.objects[name])
    for name in sorted(model.services):
        for op in model.services[name].operations:
            out += _operation(name, op, governs)
    for event in model.events:
        out += _event(event)
    return "\n".join(out) + "\n"


def _typed(where, data, keys):
    for key, value in data.items():
        want = keys.get(key)
        if want is None:
            yield "%s: %s is no key of the contract form" % (where, key)
        elif not isinstance(value, want) or want is list and not all(isinstance(v, str) for v in value):
            yield "%s: %s is not %s" % (where, key, "a string" if want is str else "a list of strings")
        elif key == "relations":
            yield from ("%s: relations: '%s' is not <phrase> → <object> (<cardinality>)" % (where, v)
                        for v in value if not RELATION.fullmatch(v))


def _read(text):
    return tomllib.loads(text.decode("utf-8") if isinstance(text, bytes) else text)


def readable(text):
    """The contract `text` read, each part of it that does not conform to the contract form left out."""
    try:
        data = _read(text)
    except ValueError:
        return {}
    fits = lambda table, keys: {k: v for k, v in table.items() if not list(_typed("", {k: v}, keys))}
    out = fits(data, {**TOP, **OPTIONAL})
    for section, keys in TABLES.items():
        found = data.get(section, {})
        if isinstance(found, dict):
            out[section] = {name: fits(table, keys) for name, table in found.items() if isinstance(table, dict)}
    return out


def problems(text):
    """What keeps `text` from conforming to the contract form, each a sentence; none of a contract that conforms."""
    try:
        data = _read(text)
    except ValueError as e:     # no TOML, or no UTF-8
        return ["the contract does not read as TOML: %s" % e]
    out = ["the contract has no %s" % key for key in TOP if not isinstance(data.get(key), str)]
    out += list(_typed("the contract", {k: v for k, v in data.items() if k not in TABLES}, {**TOP, **OPTIONAL}))
    for section, keys in TABLES.items():
        found = data.get(section, {})
        if not isinstance(found, dict):
            out.append("%s is not a table" % section)
            continue
        for name, table in found.items():
            if not isinstance(table, dict):
                out.append("%s.%s is not a table" % (section, name))
            else:
                out += list(_typed("%s.%s" % (section, name), table, keys))
    return out


def prepare(root, version):
    """`spec prepare`: the contract printed, nothing written."""
    print(render(root, version), end="")
    return 0
