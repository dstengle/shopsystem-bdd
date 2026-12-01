"""`work line --capability` (b317): a capability new to the context written in an item, as a block of its
`## Requirements` (`### <name>`, then its `narrator:`, `group:` and `purpose:`; backlog_section reads and writes it),
refused when `spec/capabilities/<name>.md` exists; with `--module`, its `module:` line after them (b645, b790), and with `--port`
`kind: port` after that, the module a driven port (b701). Laid over a spec (`lay`), the block writes the capability file in
the capability form (its id under the context's, its title, narrator, group, `module:` and `specifies:`, `language:
codified-2`, `retired: []`, `## Purpose`, `## Behaviour`, no empty section: b920) and names it in its module's row of
the one table `| module | kind | capabilities |` under `spec/index.md`'s `## Composition` (b391; old tables `| capability | narrator |
group |` written in that form first), before its lines, terms and rows go into it as any block's do."""
import re
from pathlib import Path

import backlog_model_module
import model_forms
import spec_modules
from backlog_items import Refused, commit, find, label, one_line
from backlog_section import (
    CAP,
    INDEX,
    NEW_FIELDS,
    SECTION,
    UNIVERSAL,
    Block,
    read,
    render,
    takes,
)
from plumbing.shop_files import context_path
from upgrades.module_field import FIELDS

GROUPS = ("service", "guarantees")
COMMAND = "work line --capability"
HEADER = "| module | kind | capabilities |\n|---|---|---|"


def path_of(root, capability):
    return Path(root) / "spec" / "capabilities" / ("%s.md" % capability)


def check(root, item, capability, group):
    """Refused, naming the capability, when its name is no capability name, its file exists in `spec/`, or the item
    holds a block for it already; naming the other item and its batch when another item holds one (b450); or when
    the group is neither service nor guarantees."""
    if not CAP.match("### %s" % capability) or capability in (UNIVERSAL, INDEX):
        raise Refused("%s: %s is no capability name: lowercase words joined by -" % (COMMAND, capability))
    if path_of(root, capability).exists():
        raise Refused("%s: the capability %s exists: spec/capabilities/%s.md" % (COMMAND, capability, capability))
    if any(b.capability == capability for b in read(item, "the item %s" % item.name)):
        raise Refused("%s: %s holds a block of the capability %s already" % (COMMAND, label(item), capability))
    others = __import__("backlog_retract").holders(root, capability, besides=item.name)
    if others:
        raise Refused("%s: the capability %s is new on %s already; its lines go into that item"
                      % (COMMAND, capability, ", ".join(others)))
    if group not in GROUPS:
        raise Refused("%s: the group %s is neither %s" % (COMMAND, group, " nor ".join(GROUPS)))


def add(root, name, capability, narrator, group, purpose, module=None, port=False):
    """The new capability's block written into the item `name` and committed, with its `module:` line when the person
    names the module (b645: a module of spec/modules/ or a new one), and `kind: port` when that module is a driven port
    (b701: a new module, or one of spec/modules/ of that kind); the item."""
    item = find(root, name)
    takes(item, COMMAND)
    check(root, item, capability, group)
    if module is not None and (not CAP.match("### %s" % module) or module in (UNIVERSAL, INDEX)):
        raise Refused("%s: %s is no module name: lowercase words joined by -" % (COMMAND, module))
    if port:
        _port(root, module)
    new = (one_line(narrator, "narrator"), group, one_line(purpose, "purpose")) + ((module,) if module else ()) \
        + (("port",) if port else ())
    blocks = read(item, "the item %s" % item.name)
    blocks.append(Block(capability, [], [], new=new))
    item.sections[SECTION] = render(blocks)
    commit(root, item, "work line: %s a new capability %s" % (label(item), capability))
    return item


def _port(root, module):
    """Refused unless the driven port is named as a module that is new or of kind port in spec/modules/."""
    if module is None:
        raise Refused("%s: --port takes --module, the driven port the new capability is placed in" % COMMAND)
    kind = _field(spec_modules.path(root, module), "kind")
    if kind not in (None, "port"):
        raise Refused("%s: the module %s is of kind %s, no driven port: %s"
                      % (COMMAND, module, kind, spec_modules.rel(root, module)))


def add_arguments(p):
    """`work line`'s options of a new capability's module (b645) and of that module a driven port (b701)."""
    p.add_argument("--module", dest="module", metavar="MODULE", help="with --capability: the module the new "
                   "capability is placed in, a module of spec/modules/ or a new one (default: the capability's own name)")
    p.add_argument("--port", action="store_true", help="with --capability and --module: the module named is a "
                   "driven port (of kind port)")


def cmd(args):
    """`work line <item> --capability <name> --narrator <who> [--group service|guarantees] [--module <module>]
    <purpose>`."""
    others = [k for k in ("into", "in_group", "retires", "reword", "remove", "term", "relation", "given", "universal",
                          "upstream", "recodify") if getattr(args, k) is not None] + (["no_line"] if args.no_line else [])
    if args.narrator is None or args.text is None or others:
        raise Refused("%s: takes --narrator and the capability's purpose, with --group service or guarantees "
                      "(default service), and no other piece" % COMMAND)
    item = add(args.root, args.name, args.capability, args.narrator, args.group or "service", args.text,
               getattr(args, "module", None), getattr(args, "port", False))
    print("%s: a new capability %s" % (label(item), args.capability))
    return 0


def block_module(block):
    """The module of the model the capability's lines are read in: the block's own when it names one, else the
    capability's name."""
    return dict(zip(NEW_FIELDS, block.new)).get("module") or block.capability


def kind(block):
    """The kind of the capability's module the block makes: `port` of a driven port (b701), else module."""
    return dict(zip(NEW_FIELDS, block.new)).get("kind") or "module"


def specifies(block, root=None):
    """What the capability is about: the service its module's model declares (backlog_model_module's `service`, b850), or its guarantees."""
    fields = dict(zip(NEW_FIELDS, block.new))
    if fields["group"] != "service":
        return "the %s guarantees" % block.capability
    return "service %s" % backlog_model_module.service(root, block_module(block), block.capability)


def text(root, block):
    """The capability file the block makes, in the capability form: its id under spec/index.md's
    `bounded-context/<path>`, its kind (model_forms), its `module:` and `specifies:`, and no empty section
    (`## Terms` is made when a term is laid)."""
    path = context_path(root)
    fields = dict(zip(NEW_FIELDS, block.new))
    title = block.capability.replace("-", " ").capitalize()
    return ("---\nid: capability/%s/%s\nkind: %s\ntitle: %s\nnarrator: %s\ngroup: %s\nmodule: %s\nspecifies: %s\n"
            "language: codified-2\nretired: []\n---\n\n# %s\n\n## Purpose\n%s\n\n## Behaviour\n"
            % (path, block.capability, model_forms.kind_of("capability"), title, fields["narrator"], fields["group"],
               block_module(block), specifies(block, root), title, fields["purpose"]))


def _cells(row):
    return [c.strip() for c in row.strip().strip("|").split("|")]


def _composition(text):
    """The body's span of `## Composition` in spec/index.md's `text`, or None."""
    found = re.search(r"(?ms)^## Composition[ \t]*\n(.*?)(?=^## |\Z)", text)
    return found.span(1) if found else None


def _old(body):
    """Whether the Composition section's `body` holds the old tables `| capability | narrator | group |`."""
    rows = re.findall(r"(?m)^\|.*\|[ \t]*$", body)
    return bool(rows) and _cells(rows[0])[0] == "capability"


def _field(path, name):
    """The frontmatter field `name` of the file at `path`, or None."""
    head = re.match(r"(?s)---\n(.*?)\n---", path.read_text()) if path.exists() else None
    found = re.search(r"(?m)^%s:[ \t]*(\S.*?)[ \t]*$" % name, head.group(1)) if head else None
    return found.group(1) if found else None


MODULE = re.compile(r"(?m)\A### (\S+) \(([^()\s]+)\)[ \t]*$")


def _converted(root, body, block):
    """The old tables' `body` written in the index form (b391, f1 of batch-51): its prose before the first heading
    or table kept, then one table `| module | kind | capabilities |`, a row for each module of the capabilities the
    old tables name whose file names its module (upgrades.module_field), in the order they name them), its kind from
    spec/modules/<module>.md's `kind`, else its `### <module> (<kind>)` heading's, else module, the new capability named last in its module's row; then every
    subsection that is no `### <module> (<kind>)` table (the Retired lists), verbatim."""
    modules, kinds = {}, {}
    names = re.findall(r"(?m)^\|[ \t]*`([^`|]+)`[ \t]*\|", body) + [block.capability]
    for name in names:
        named = (_field(path_of(root, name), f) for f in FIELDS)
        where = block_module(block) if name == block.capability else next(filter(None, named), None)
        if where and name not in modules.setdefault(where, []):
            modules[where].append(name)
    subsections = [m.group(0) for m in re.finditer(r"(?ms)^###[ \t].*?(?=^###[ \t]|\Z)", body)]
    kept = []
    for sub in subsections:
        heading = MODULE.match(sub)
        if heading and _old(sub):
            kinds[heading.group(1)] = heading.group(2)
        else:
            kept.append(sub.rstrip("\n") + "\n")
    rows = ["| %s | %s | %s |" % (a, _field(spec_modules.path(root, a), "kind") or kinds.get(a, "module"), ", ".join(n))
            for a, n in modules.items()]
    lead = re.split(r"(?m)^(?:###|\|)", body, maxsplit=1)[0].rstrip("\n")
    return ((lead + "\n\n" if lead.strip() else "\n") + "\n".join(["%s\n%s\n" % (HEADER, "\n".join(rows))] + kept)
            + ("\n" if body.endswith("\n\n") else ""))


def _with(body, block, root):
    """The Composition section's `body` with the capability named in its module's row of the table `| module | kind |
    capabilities |` (the row, and the table, made when missing); old tables `| capability | narrator | group |`
    written in the index form first (`_converted`)."""
    if _old(body):
        return _converted(root, body, block)
    rows = list(re.finditer(r"(?m)^\|.*\|[ \t]*$", body))
    if not rows:
        return body.rstrip("\n") + ("\n\n" if body.strip() else "\n") + "%s\n%s\n" % (HEADER, _row(block))
    for row in rows[2:]:
        cells = _cells(row.group(0))
        if cells[0] == block_module(block):
            names = [n for n in cells[2].split(",") if n.strip()] + [" %s" % block.capability]
            cells[2] = ",".join(names).strip()
            return body[:row.start()] + "| %s |" % " | ".join(cells) + body[row.end():]
    at = rows[-1].end()
    return body[:at] + "\n" + _row(block) + body[at:]


def respecify(into, block):
    """`specifies:` written again once the item's model lines are laid, so a service they declare is read (b850)."""
    import spec_held
    spec_held.invalidate(into)
    path = path_of(into, block.capability)
    path.write_text(re.sub(r"(?m)^specifies: .*$", lambda _: "specifies: %s" % specifies(block, into),
                           path.read_text(), count=1))


def _row(block):
    return "| %s | %s | %s |" % (block_module(block), kind(block), block.capability)


def lay(into, block, files):
    """The capability file written into `into/spec` and the capability named in its module's row of `## Composition`
    (`_with`; the section made at the end of spec/index.md when it has none); spec/index.md added to `files`."""
    path_of(into, block.capability).write_text(text(into, block))
    index = Path(into) / "spec" / "index.md"
    was = index.read_text()
    span = _composition(was)
    if span:
        now = was[:span[0]] + _with(was[span[0]:span[1]], block, into) + was[span[1]:]
    else:
        now = was.rstrip("\n") + "\n\n## Composition\n\n%s\n%s\n" % (HEADER, _row(block))
    index.write_text(now)
    files.append("spec/index.md")
