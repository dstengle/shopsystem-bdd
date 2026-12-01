"""The 0.46 forms of a module's files (decision 0153), as the vocabulary defines them, read by the applying and
upgrades handlers: what keeps a model file from the model form (`model`: its id `module/<context>/<x>`, its kind
`module` or `port`, its `imports:`, no old field), a vocabulary file from the vocabulary form (`vocabulary`: its
`module:`, no old field) a capability file from the capability form (`capability`: its `module:` and
`specifies:`, no old field, no empty section but `## Behaviour`) and a file of `spec/` from the kind form (`kind`: the
`kind:` its vocabulary entry names for the file's folder, said here again, so that the plugin's table of file forms is
checked against the entry and not against itself), each [] when it conforms; the old field is
upgrades.module_field's `OLD`."""
import re

from upgrades.module_field import OLD

KINDS = {"spec/index.md": ("bounded-context",), "spec/universal.md": ("capability",),
         "spec/capabilities": ("capability",), "spec/vocabulary": ("vocabulary",), "spec/modules": ("module", "port"),
         "spec/decisions": ("design-decision",)}


def head(text):
    """The frontmatter of `text`, or ""."""
    return text[4:].split("\n---", 1)[0] if text.startswith("---\n") else ""


def _field(text, name):
    found = re.search(r"(?m)^%s:[ \t]*(\S.*?)[ \t]*$" % name, head(text))
    return found.group(1) if found else None


def _no_old_field(text):
    return ["an old %s: line" % OLD] if _field(text, OLD) is not None else []


def model(text, name):
    """What keeps the model file of the module `name` from the model form."""
    problems = _no_old_field(text)
    if not re.fullmatch(r"module/\S+/%s" % re.escape(name), _field(text, "id") or ""):
        problems.append("the id %r is no module/<context>/%s" % (_field(text, "id"), name))
    if _field(text, "kind") not in ("module", "port"):
        problems.append("the kind %r is neither module nor port" % _field(text, "kind"))
    if _field(text, "imports") is None:
        problems.append("no imports:")
    return problems


def vocabulary(text, name):
    """What keeps the vocabulary file of the module `name` from the vocabulary form."""
    return _no_old_field(text) + ([] if _field(text, "module") == name else ["the module %r" % _field(text, "module")])


def empty_sections(text):
    """The `## ` headings of `text` with nothing but blank lines under them."""
    found = re.finditer(r"(?ms)^## (.+?)[ \t]*\n(.*?)(?=^## |\Z)", text)
    return [m.group(1) for m in found if not m.group(2).strip()]


def capability(text):
    """What keeps the capability file `text` from the capability form."""
    problems = _no_old_field(text) + ["no %s:" % f for f in ("module", "specifies") if _field(text, f) is None]
    return problems + ["the empty section ## %s" % s for s in empty_sections(text) if s != "Behaviour"]


def kind(text, rel):
    """What keeps the file `rel` from the kind form."""
    allowed = KINDS.get(rel) or KINDS[rel.rpartition("/")[0]]
    return [] if _field(text, "kind") in allowed else ["the kind %r of %s is none of %s" % (_field(text, "kind"), rel,
                                                                                            ", ".join(allowed))]
