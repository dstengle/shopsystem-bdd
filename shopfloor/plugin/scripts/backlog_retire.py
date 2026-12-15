"""A model element or a term an item retires (b672, drafting r75-r78, batches r133, r134).

The item keeps its retirements in a `### retirements` block of its `## Requirements` (backlog_section reads and writes
it, after the imports block), one bullet a retirement: `- model line `<element header>` in <module>` and `- term `<word>
→ <element>` in <layer>` (`- term `<word>` in <layer>` of an entry with no arrow, b1205). `work line <item> --into <capability> --retire-model "<element header>"` retires the element
the model file of the capability's module declares (backlog_model_module's `capability_module`), refused naming the model line when
that file does not declare it; `work line <item> --retire-term "<word>"` (or `"<word> → <element>"`) retires the
entry of a layer, shared.md among them, refused naming the term when no layer holds it (backlog_module_move's
`_entry`); `work line <item> --retire-module <module>` (`- module `<module>``) retires a module that holds nothing
(backlog_retire_module); `work retire capability` (`- capability `<capability>` by design-decision/<slug>`) a
capability that holds no live requirement (backlog_retire_capability). backlog_retire_lay lays the retirements and takes them out again."""
import re
from collections import namedtuple

from backlog_items import Refused, commit, find, label, one_line

HEAD = "### retirements"
LINE = re.compile(r"^- (model line|term) `(.+)` in ([a-z0-9]+(?:-[a-z0-9]+)*)$")
OLD = "area"     # a module's word in an item of a release before 0.46.0, which no upgrade step rewrites: read as `module`
MODULE = re.compile(r"^- (?:module|%s) `([a-z0-9]+(?:-[a-z0-9]+)*)`$" % OLD)
Retirement = namedtuple("Retirement", "kind what module")
FLAGS = ("retire_model", "retire_term", "retire_module")


def add_arguments(p):
    """`work line`'s options that retire a model element or a term."""
    p.add_argument("--retire-model", metavar="HEADER", help="with --into: an element header the model of the module "
                   "of the capability --into names declares (`object tag`), taken out of it with its members and the "
                   "vocabulary entries that mean it once the item is laid; `operation <service>.<operation>` "
                   "retires one operation of a service, with its adapter tables")
    p.add_argument("--retire-term", metavar="TERM", help="a vocabulary entry (its word, or `<word> → <element>`) "
                   "taken out of its layer once the item is laid")
    p.add_argument("--retire-module", dest="retire_module", metavar="MODULE", help="a module of the domain model that "
                   "holds no model line, no term and no capability with a requirement, taken out with its model file "
                   "and its layer once the item is laid")


def given(args):
    """True when the run is one of this module's."""
    return any(getattr(args, k, None) is not None for k in FLAGS)


class Lines:
    """The lines of the item's `### retirements` block, read one at a time by backlog_section's reader."""

    def __init__(self, retirements, refuse):
        self.retirements, self.refuse = retirements, refuse

    def line(self, line):
        if line == HEAD or not line.strip():
            return
        found, module = LINE.match(line.strip()), MODULE.match(line.strip())
        capability = __import__("backlog_retire_capability").read(line.strip())
        if not found and not module and not capability:
            self.refuse("a line of the retirements block that is no `- model line `<header>` in <module>`, "
                        "`- term `<word> → <element>` in <layer>`, `- module `<module>`` or `- capability "
                        "`<capability>` by design-decision/<slug>`: %s" % line)
        retirement = Retirement(*found.groups()) if found else Retirement("module", module.group(1), module.group(1)) \
            if module else Retirement("capability", *capability)
        if any(r[:2] == retirement[:2] for r in self.retirements):
            self.refuse("the retirement of the %s %s is there twice" % retirement[:2])
        self.retirements.append(retirement)


def render(retirements):
    return HEAD + "\n\n" + "\n".join(_line(r) for r in retirements) if retirements else ""


def _line(retirement):
    if retirement.kind == "capability":
        return __import__("backlog_retire_capability").line(retirement)
    return "- module `%s`" % retirement.what if retirement.kind == "module" else "- %s `%s` in %s" % retirement


def retire_model(root, name, header, into):
    """`--retire-model`: the retirement of the element `header` of the module of `into`, kept in the item."""
    from backlog_model import _at, _fence, capability_module, model_path
    item, blocks = _opened(root, name)
    header = one_line(header, "model line").strip()
    module = capability_module(root, into, blocks)
    path = model_path(root, module)
    found, operation = None, __import__("backlog_retire_operation")
    if path.is_file():
        lines, start, end = _fence(path.read_text(), path.name)
        if operation.named(header):      # one operation of a service (i1638)
            found = " ".join(header.split()) if operation.span(lines[start:end], header) else None
        else:
            at = _at(lines[start:end], header)
            found = lines[start + at] if at is not None else None
    if found is None:
        raise Refused("work line: the domain model holds no model line %s in the module %s" % (header, module),
                      reason="model line not in the domain model", names=["model line:%s" % header])
    return _kept(root, item, blocks, Retirement("model line", found, module))


def retire_term(root, name, term):
    """`--retire-term`: the retirement of the entry `term` of its layer, kept in the item."""
    from backlog_module_move import _entry
    item, blocks = _opened(root, name)
    entry = _entry(root, one_line(term, "term").strip())
    ref = " ".join((entry.ref or "").split())     # an entry with no arrow means no element: its word alone (b1205)
    return _kept(root, item, blocks, Retirement("term", "%s → %s" % (entry.term, ref) if ref else entry.term,
                                                entry.layer))


def _opened(root, name):
    from backlog_section import read, takes
    item = find(root, name)
    takes(item)
    return item, read(item, "the item %s" % item.name)


def _kept(root, item, blocks, retirement):
    from backlog_section import SECTION
    from backlog_section import render as rendered
    if any(r[:2] == retirement[:2] for r in blocks.retirements):
        raise Refused("work line: %s retires the %s %s already" % (label(item), retirement.kind, retirement.what))
    blocks.retirements.append(retirement)
    item.sections[SECTION] = rendered(blocks)
    commit(root, item, "work line: %s retires the %s %s" % (label(item), retirement.kind, retirement.what))
    return item, retirement


def cmd(args):
    """`work line` with `--retire-model` (and `--into`) or `--retire-term`, alone; what was done, printed."""
    from backlog_cli import PIECES
    flags = [k for k in FLAGS if getattr(args, k, None) is not None]
    others = [k for k in PIECES + ("retires", "reword", "remove", "group", "in_group")
              if getattr(args, k, None) is not None]
    if len(flags) != 1 or others or (flags[0] == "retire_model") != (args.into is not None):
        raise Refused("work line: --retire-model takes --into and --retire-term or --retire-module none, each alone")
    if flags[0] == "retire_module":
        item, retirement = __import__("backlog_retire_module").retire_module(args.root, args.name, args.retire_module)
        print("%s: retires the module %s" % (label(item), retirement.what))
        return 0
    if flags[0] == "retire_model":
        item, retirement = retire_model(args.root, args.name, args.retire_model, args.into)
    else:
        item, retirement = retire_term(args.root, args.name, args.retire_term)
    print("%s: retires the %s %s in %s" % (label(item), *retirement))
    return 0
