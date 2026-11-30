"""A driven port an item makes (b701, batches r151): a new capability's block that says `kind: port` (`work line
--capability <c> --module <a> --port`) applied as a module of kind port, its model file made by spec_apply's apply even
with no model lines (backlog_model_module's skeleton writes the kind), importing each module whose layer has a word the
item's lines of the port or its model lines of the port say, and imported in turn by the model file of each module a capability
block of the item is in whose lines say a word of the port's layer, so the apply raises no v_m1 (`lay`). Every other
module the item makes is applied alike (b830: `modules`), its model file made only when it imports a module. A word is said when
it, one of its forms or its plural stands whole in the text, as backlog_module_move_lay reads a moved word's users."""
import re
from pathlib import Path

import backlog_model
import backlog_model_module
import backlog_module_move_lay as laid
from backlog_items import Refused
from backlog_section import laid_group

SHARED = "shared"


def ports(blocks):
    """The modules the item's blocks make driven ports, in their order."""
    from backlog_section import NEW_FIELDS
    return list(dict.fromkeys(backlog_model_module._module(b) for b in blocks
                              if getattr(b, "new", None) and dict(zip(NEW_FIELDS, b.new)).get("kind") == "port"))


def _module(into, block, blocks):
    try:
        return backlog_model_module.capability_module(into, block.capability, blocks)
    except Refused:          # a capability of no module: its lines read no module's layer
        return None


def _text(into, module, blocks):
    """What the item says in `module`: the lines of its blocks of capabilities in the module and its model lines there."""
    lines = [laid_group(g) for b in blocks if _module(into, b, blocks) == module for g in b.groups]
    lines += [x for m in getattr(blocks, "models", ()) if m.module == module for x in m.lines]
    return "\n".join(lines)


def _says(text, module, into):
    """Whether `text` says a word of the layer of `module`."""
    words = laid._words(laid._all(into, module))
    if not words or not text:
        return False
    return bool(re.search(r"(?i)\b(?:%s)\b" % "|".join(re.escape(w) for w in sorted(words, key=len, reverse=True)),
                          text))


def _modules(into):
    return sorted(p.stem for p in (Path(into) / "spec" / "model").glob("*.md"))


def _imports(into, module, names, files):
    path = backlog_model.model_path(into, module)
    text = path.read_text()
    have = laid._imported(text)
    new = [n for n in names if n not in have and n != module]
    if new:
        path.write_text(laid._with_imports(text, have + new))
        files.append(laid._rel("model", module))


def modules(blocks):
    """The modules the item's blocks make (b830), its driven ports first, in their order."""
    made = [backlog_model_module._module(b) for b in blocks if getattr(b, "new", None)]
    return list(dict.fromkeys(ports(blocks) + made))


def _needed(into, module, blocks):
    """The modules whose layer the item says a word of in `module`, the module itself and the shared layer aside."""
    said = _text(into, module, blocks)
    return [a for a in _modules(into) if a not in (module, SHARED) and _says(said, a, into)]


def lay(into, blocks, files):
    """Each module the item makes laid over `into/spec` after its model lines, each path changed added to `files`: a
    driven port's model file made, and each made module importing the modules whose words its lines say, a core module's
    model file made only when it imports one (b830), and imported by each other module of the item that says its
    words."""
    made = ports(blocks)
    for port in made:
        if backlog_model_module.made(into, port, blocks):
            files.append(laid._rel("model", port))
    for module in modules(blocks):
        needed = _needed(into, module, blocks)
        if needed and backlog_model_module.made(into, module, blocks):
            files.append(laid._rel("model", module))
        if backlog_model.model_path(into, module).is_file():
            _imports(into, module, needed, files)
        users = {_module(into, b, blocks) for b in blocks} - {None, module}
        for user in sorted(a for a in users if backlog_model.model_path(into, a).is_file()):
            if _says(_text(into, user, blocks), module, into):
                _imports(into, user, [module], files)
