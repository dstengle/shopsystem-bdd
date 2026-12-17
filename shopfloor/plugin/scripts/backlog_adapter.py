"""An item's operation tables and withheld operations (b355, drafting r31-r34, batches r79-r80): how an adapter
requests an operation, drafted in the item and laid into the adapter contract `spec/adapters/<port>.toml` by `work
batch start`.

The item keeps them in a `### <port> adapter` block of its `## Requirements` (backlog_section reads and writes it, after
the model blocks): an optional `withheld: [<service>.<operation>, ...]` line, the operations no command of the adapter
requests, then a ` ```toml ` fence of operation tables in the contract's own syntax. `work line <item> --expose
"<tables>"` keeps one operation's tables (`[operations."<service>.<operation>"]` with its command and its
parameters) in place of that operation's own (given `<service>.<operation>` alone, the tables adapter_tables' `of`
writes from the domain model's operation), refused when the domain model, with the item's model lines laid, has no
such operation; `work line <item> --withhold <service>.<operation>` keeps the operation withheld, its table out;
`work line <item> --drop-adapter <service>.<operation>` takes the operation out of the block, table and withholding.
`lay` puts each table into the contract in place of the operation's own and out of `[unexposed]`, and each withheld
operation into `[unexposed]` with its table out (the contract made when missing)."""
import re
import shutil
import tempfile
from collections import namedtuple
from pathlib import Path

import adapter_tables
from backlog_items import Refused, commit, find, label
from plumbing import layout

HEAD = re.compile(r"^### ([a-z0-9]+) adapter$")
WITHHELD = re.compile(r"^withheld: \[([^\]]*)\]$")
FENCE, CLOSE = "```toml", "```"
PORT = "cli"
AdapterBlock = namedtuple("AdapterBlock", "port tables withheld", defaults=((), ()))


def add_arguments(p):
    """`work line`'s options of the adapter contract."""
    p.add_argument("--expose", metavar="TABLES", help='the tables of one operation for the CLI adapter contract, '
                   '`[operations."<service>.<operation>"]` with its command and parameters, kept in place of its own; '
                   'or the operation `<service>.<operation>` alone, its tables written from the domain model\'s '
                   'operation (its command after the operation, each parameter an option with an example)')
    p.add_argument("--withhold", metavar="SERVICE.OPERATION", help="an operation no command of the CLI adapter "
                   "requests, kept under the contract's [unexposed] with its table out")
    p.add_argument("--drop-adapter", metavar="SERVICE.OPERATION", help="an operation taken out of the item's CLI "
                   "adapter block, its table or its withholding, so its batch writes no entry for it")


class Lines:
    """The lines of the item's `### <port> adapter` blocks, read one at a time by backlog_section's reader."""

    def __init__(self, blocks, refuse):
        self.blocks, self.refuse, self.fence = blocks, refuse, None

    def head(self, port):
        if any(b.port == port for b in self.blocks):
            self.refuse("the %s adapter block is there twice" % port)
        self.blocks.append(AdapterBlock(port))

    def line(self, line):
        block = self.blocks[-1]
        if self.fence is not None:
            if line.strip() == CLOSE:
                text = "\n".join(self.fence)
                tables = tuple((i, adapter_tables.table(text, i)) for i in adapter_tables.operations(text))
                self.blocks[-1], self.fence = block._replace(tables=tables), None
            else:
                self.fence.append(line.rstrip())
        elif not line.strip():
            return
        elif (m := WITHHELD.match(line)) and not block.withheld and not block.tables:
            self.blocks[-1] = block._replace(withheld=tuple(w.strip() for w in m.group(1).split(",") if w.strip()))
        elif line.strip() == FENCE and not block.tables:
            self.fence = []
        else:
            self.refuse("a line of an adapter block that is no `withheld:` line or ```toml fence: %s" % line)


def render(block):
    parts = ["### %s adapter" % block.port]
    parts += ["withheld: [%s]" % ", ".join(block.withheld)] if block.withheld else []
    parts += ["%s\n%s\n%s" % (FENCE, "\n\n".join(t for _, t in block.tables), CLOSE)] if block.tables else []
    return "\n\n".join(parts)


def _at(blocks, port):
    found = next((n for n, b in enumerate(blocks.adapters) if b.port == port), None)
    if found is None:
        blocks.adapters.append(AdapterBlock(port))
        found = len(blocks.adapters) - 1
    return found


def model(root, blocks):
    """The domain model, with the item's model lines laid on a copy."""
    import backlog_model
    import domain_model
    import spec_modules
    if not getattr(blocks, "models", ()):
        model = domain_model.read(root) if spec_modules.exists(root) else domain_model.Model()
    else:
        copy = Path(tempfile.mkdtemp(prefix="expose-"))
        try:
            layout.located(root).copy_spec(copy)
            backlog_model.lay(copy, blocks, [])
            model = domain_model.read(copy)
        finally:
            shutil.rmtree(copy, ignore_errors=True)
    return model


def operations(root, blocks):
    """The operations `<service>.<operation>` of the domain model, with the item's model lines laid on a copy."""
    return {"%s.%s" % (o.service, o.name): o for o in model(root, blocks).operations()}


def _changed(root, name, change):
    from backlog_section import SECTION, read, takes
    from backlog_section import render as rendered
    item = find(root, name)
    takes(item)
    blocks = read(item, "the item %s" % item.name)
    at = _at(blocks, PORT)
    said = change(blocks, at)
    item.sections[SECTION] = rendered(blocks)
    commit(root, item, "work line: %s %s" % (label(item), said))
    return item, said


def expose(root, name, text):
    """`work line <item> --expose <tables>`: one operation's tables kept in the item in place of its own; given the
    operation `<service>.<operation>` alone, its tables written from the domain model's operation (b482)."""
    alone = bool(adapter_tables.IDENT.match(text.strip()))
    ident, tables = (text.strip(), None) if alone else adapter_tables.one(text)

    def change(blocks, at):
        nonlocal tables
        found = operations(root, blocks).get(ident)
        if found is None:
            raise Refused("work line: the operation table %s names no operation of the domain model" % ident)
        if alone:
            path = contract_path(root, PORT)
            tables = adapter_tables.of(found, path.read_text(encoding="utf-8") if path.is_file() else "")
        block = blocks.adapters[at]
        blocks.adapters[at] = block._replace(
            tables=tuple(t for t in block.tables if t[0] != ident) + ((ident, tables),),
            withheld=tuple(w for w in block.withheld if w != ident))
        return "the operation table of %s" % ident
    return _changed(root, name, change)


def withhold(root, name, ident):
    """`work line <item> --withhold <service>.<operation>`: the operation kept withheld in the item, its table out."""
    ident = ident.strip()
    if not adapter_tables.IDENT.match(ident):
        raise Refused("work line: --withhold takes an operation `<service>.<operation>`, not %s" % ident)

    def change(blocks, at):
        block = blocks.adapters[at]
        blocks.adapters[at] = block._replace(tables=tuple(t for t in block.tables if t[0] != ident),
                                             withheld=tuple(w for w in block.withheld if w != ident) + (ident,))
        return "the operation %s withheld" % ident
    return _changed(root, name, change)


def drop(root, name, ident):
    """`work line <item> --drop-adapter <service>.<operation>`: the operation taken out of the item's CLI adapter
    block, its tables and its withholding (drafting r149, r150), the block gone once it holds nothing; an operation
    the item neither exposes nor withholds changes nothing."""
    ident = ident.strip()
    if not adapter_tables.IDENT.match(ident):
        raise Refused("work line: --drop-adapter takes an operation `<service>.<operation>`, not %s" % ident)
    from backlog_section import read
    item = find(root, name)
    if not any(b.port == PORT and ident in [t for t, _ in b.tables] + list(b.withheld)
               for b in read(item, "the item %s" % item.name).adapters):
        return item, "the item neither exposes nor withholds %s: nothing changed" % ident

    def change(blocks, at):
        block = blocks.adapters[at]
        block = block._replace(tables=tuple(t for t in block.tables if t[0] != ident),
                               withheld=tuple(w for w in block.withheld if w != ident))
        if block.tables or block.withheld:
            blocks.adapters[at] = block
        else:
            del blocks.adapters[at]
        return "the operation %s taken out of the cli adapter" % ident
    return _changed(root, name, change)


def cmd(args):
    """`work line --expose`, `--withhold` and `--drop-adapter`: one of them, and no other piece."""
    from backlog_cli import PIECES
    given = [v for v in (args.expose, args.withhold, args.drop_adapter) if v is not None]
    if len(given) != 1 or args.into or args.retires or args.retirement_list \
            or any(getattr(args, k) is not None for k in PIECES):
        raise Refused("work line: give one of --expose, --withhold and --drop-adapter, with no --into, line or other "
                      "piece")
    if args.expose is not None:
        item, said = expose(args.root, args.name, args.expose)
    elif args.withhold is not None:
        item, said = withhold(args.root, args.name, args.withhold)
    else:
        item, said = drop(args.root, args.name, args.drop_adapter)
    print("%s: %s" % (label(item), said))
    return 0


def contract_path(into, port):
    return layout.located(into).adapter_contracts / ("%s.toml" % port)


def lay(into, blocks, files, untabled=()):
    """The item's adapter blocks laid into `into`'s contracts, each path changed added to `files`; the CLI tables of
    the operations in `untabled` left out (those the item's model lines add in a context with no command line,
    backlog_adapter_ops, applying r78), the rest of the block laid (applying r10, r11, r13)."""
    for block in getattr(blocks, "adapters", ()):
        kept = [t for t in block.tables if block.port != PORT or t[0] not in untabled]
        if block.tables and not kept and not block.withheld:
            continue
        path = contract_path(into, block.port)
        text = path.read_text(encoding="utf-8") if path.is_file() else ""
        for ident, tables in kept:
            text = adapter_tables.listed(adapter_tables.with_table(text, tables), ident, False)
        for ident in block.withheld:
            text = adapter_tables.listed(adapter_tables.without(text, ident), ident, True)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        files.append(path.relative_to(into).as_posix())
