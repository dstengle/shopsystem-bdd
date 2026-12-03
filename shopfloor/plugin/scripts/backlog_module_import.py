"""A module an item imports into the module of a capability (b1061, drafting r127-r129, applying r69, items r78).

`work line <item> --into <capability> --module-import <module>` keeps `- module `<module>` into <target>` in the
item's `### imports` block (backlog_import reads and writes it), the target the module of the capability
(backlog_model's `capability_module`, a capability the item makes among them); refused naming the module when the
domain model holds no `spec/modules/<module>.md`, when the target is the module itself or imports it already, and when
the item imports it into the target already (`import_module`). The lay (`lay`) adds the module to the target's model
file's `imports:` (the file made when the item makes its capability), so a line of the capability that uses a word of
the module reads it, the readiness bar's lay among them, with no v_m1."""
from collections import namedtuple

import spec_modules
from backlog_items import Refused, commit, label, one_line

ModuleImport = namedtuple("ModuleImport", "module target")
FLAGS = ("module_import",)


def add_arguments(p):
    """`work line`'s option that imports a module into the module of the capability --into names."""
    p.add_argument("--module-import", dest="module_import", metavar="MODULE", help="with --into: a module of the "
                   "domain model the item adds to the imports: of the module of the capability --into names once it "
                   "is laid")


def given(args):
    """True when the run is this module's."""
    return getattr(args, "module_import", None) is not None


def _refused(message, reason, module):
    return Refused("work line: %s" % message, reason=reason, names=["module:%s" % module])


def import_module(root, name, module, into):
    """`--module-import`: the import of `module` into the module of the capability `into`, kept in the item."""
    import backlog_model
    import backlog_module_move_lay as laid
    from backlog_retire import _opened
    from backlog_section import SECTION, render
    item, blocks = _opened(root, name)
    module = one_line(module, "module").strip()
    if not backlog_model.model_path(root, module).is_file():
        raise _refused("the domain model holds no module %s" % module, "module not in the domain model", module)
    if into is None:
        raise Refused("work line: --module-import takes --into, the capability whose module imports the module")
    target = backlog_model.capability_module(root, into, blocks)
    path = backlog_model.model_path(root, target)
    imported = laid._imported(path.read_text()) if path.is_file() else []
    if module == target or module in imported:
        raise _refused("the module %s imports the module %s already" % (target, module), "module already imported",
                       module)
    kept = ModuleImport(module, target)
    if kept in blocks.imports:
        raise _refused("%s imports the module %s into %s already" % (label(item), module, target),
                       "module already imported", module)
    blocks.imports.append(kept)
    item.sections[SECTION] = render(blocks)
    commit(root, item, "work line: %s imports the module %s into %s" % (label(item), module, target))
    return item, kept


def cmd(args):
    """`work line` with `--module-import` and `--into`, alone; what was done, printed."""
    from backlog_cli import PIECES
    others = [k for k in PIECES + ("retires", "reword", "remove", "group", "in_group") if getattr(args, k, None) is not None]
    if others:
        raise Refused("work line: --module-import takes --into and no other piece")
    item, kept = import_module(args.root, args.name, args.module_import, args.into)
    print("%s: imports the module %s into %s" % (label(item), *kept))
    return 0


def lay(into, blocks, files):
    """Each module the item imports added to its target's model file's `imports:` in `into/spec`, its path added to
    `files`."""
    import backlog_model
    import backlog_model_module
    import backlog_module_move_lay as laid
    for kept in getattr(blocks, "imports", ()):
        if not isinstance(kept, ModuleImport):
            continue
        backlog_model_module.made(into, kept.target, blocks)
        path = backlog_model.model_path(into, kept.target)
        if not path.is_file():
            raise Refused("the domain model holds no module %s to import the module %s into" % kept[::-1])
        text = path.read_text()
        if kept.module not in laid._imported(text):
            path.write_text(laid._with_imports(text, laid._imported(text) + [kept.module]))
            files.append(spec_modules.rel(into, kept.target))
