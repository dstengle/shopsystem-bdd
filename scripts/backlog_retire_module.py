"""A module an item retires (b898, drafting r114-r118, applying r48-r50): a module that holds nothing.

`work line <item> --retire-module <module>` keeps `- module `<module>`` in the item's `### retirements` block (backlog_retire),
refused naming the module when the domain model holds no `spec/modules/<module>.md`, naming the model line when its model
fence declares one, naming the term when its layer holds an entry, and naming the requirement `<cap>#r<n>` when a
capability of the module (its `module:`, else its own name when that has a model file) holds a live one (`retire_module`). The lay (`lay`) takes out
the module's model file and its layer, the module out of every other model file's `imports:`, and `module:` and
`specifies:` out of each capability of the module, which holds only retired ids; the Composition is written again by
the apply (spec_composition)."""
import re
from pathlib import Path

import spec_modules
from backlog_items import Refused
from upgrades.module_field import FIELDS

FIELD = re.compile(r"(?m)^(%s|specifies):[^\n]*\n" % "|".join(FIELDS))


def capabilities(root, module):
    """The capability files of `module`: their `module:`, else their own name when it names a module with a model file
    (spec_read's `module_of`)."""
    import spec_read
    return [p for p in sorted((Path(root) / "spec" / "capabilities").glob("*.md"))
            if spec_read.module_of(root, p) == module]


def _held(root, module):
    """The first thing the module holds, as (reason, name, message), or None when it holds nothing."""
    import backlog_model
    import spec_read
    import spec_vocabulary
    path = backlog_model.model_path(root, module)
    lines, start, end = backlog_model._fence(path.read_text(), path.name)
    found = backlog_model.chunks(lines[start:end])
    if found:
        return "module holding a model line", "model line:%s" % found[0][0], "the model line %s" % found[0][0]
    term = next((e.term for e in spec_vocabulary.entries(root) if e.layer == module), None)
    if term is not None:
        return "module holding a term", "term:%s" % term, "the term %s" % term
    for cap in capabilities(root, module):
        rid = next((m.group(1) for _, line in spec_read.numbered(cap.read_text(), "Behaviour")
                    for m in [spec_read.REQ.match(line)] if m), None)
        if rid is not None:
            ident = "%s#%s" % (cap.stem, rid)
            return "module holding a requirement", "requirement:%s" % ident, "the requirement %s" % ident
    return None


def retire_module(root, name, module):
    """`--retire-module`: the retirement of the module `module`, which holds nothing, kept in the item."""
    import backlog_model
    from backlog_items import one_line
    from backlog_retire import Retirement, _kept, _opened
    item, blocks = _opened(root, name)
    module = one_line(module, "module").strip()
    if not backlog_model.model_path(root, module).is_file():
        raise Refused("work line: the domain model holds no module %s" % module, reason="module not in the domain model",
                      names=["module:%s" % module])
    held = _held(root, module)
    if held is not None:
        raise Refused("work line: the module %s holds %s; it is retired once it holds nothing" % (module, held[2]),
                      reason=held[0], names=[held[1]])
    return _kept(root, item, blocks, Retirement("module", module, module))


def lay(into, module, files):
    """The module `module` taken out of `into/spec`, each path changed added to `files`."""
    import backlog_model
    import backlog_module_move_lay as laid
    model = backlog_model.model_path(into, module)
    if not model.is_file():
        raise Refused("the domain model holds no module %s to retire" % module)
    model.unlink()
    files.append(spec_modules.rel(into, module))
    layer = backlog_model.vocabulary_path(into, module)
    if layer.is_file():
        layer.unlink()
        files.append(laid._rel(module))
    for path in sorted(model.parent.glob("*.md")):
        text = path.read_text()
        if module in laid._imported(text):
            path.write_text(laid._with_imports(text, [n for n in laid._imported(text) if n != module]))
            files.append(spec_modules.rel(into, path.stem))
    for path in capabilities(into, module):
        text = path.read_text()
        end = text.find("\n---\n", 4)
        head = FIELD.sub("", text[:end + 1])
        if head != text[:end + 1]:
            path.write_text(head + text[end + 1:])
            files.append(path.relative_to(into).as_posix())
