"""The operation table of an operation an item's model lines add (b489, batches r92): an operation a model line of the
item declares that the domain model did not hold before the lay, of which the item holds no operation table and does
not withhold it, and the CLI adapter contract holds no table nor lists under `[unexposed]`, given its table as `work
line --expose <service>.<operation>` writes it (adapter_tables' `of`, b482), so the lay raises no v_a1 (`lay`). The
readiness bar's reasons of an operation the item adds unoffered, and of one its CLI adapter block names that no model
holds (`reasons`)."""
import re

import adapter_tables
import backlog_adapter
import backlog_model

SERVICE = re.compile(r"^service\s+(.+?)\s*$")
OPERATION = re.compile(r"^\s+operation\s+([^(]+?)\s*\(")


def declared(blocks):
    """The operations `<service>.<operation>` the item's model lines declare, in their order."""
    out = []
    for block in getattr(blocks, "models", ()):
        service = None
        for line in block.lines:
            if (found := SERVICE.match(line)):
                service = found.group(1)
            elif (found := OPERATION.match(line)) and service:
                out.append("%s.%s" % (service, found.group(1)))
            elif line.strip() and not line[:1].isspace():
                service = None
    return list(dict.fromkeys(out))


def _held(into, unported=False):
    """The operations of the domain model at `into`, by `<service>.<operation>`; with `unported`, those of no driven
    port."""
    import adapter_cli_check
    import domain_model
    import spec_modules
    if not spec_modules.exists(into):
        return {}
    model = domain_model.read(into)
    ported = adapter_cli_check.ported(model) if unported else set()
    return {i: o for o in model.operations() if (i := "%s.%s" % (o.service, o.name)) not in ported}


def _given(blocks):
    """The operations the item's adapter blocks of the CLI port table or withhold."""
    return {i for b in getattr(blocks, "adapters", ()) if b.port == backlog_adapter.PORT
            for i in [t for t, _ in b.tables] + list(b.withheld)}


def unoffered(into, blocks):
    """The readiness bar's reason of each operation a model line of the item declares that the domain model at `into`
    does not hold (taken before the lay), of which the item holds no operation table and which it does not withhold
    (items r133, i1431), whatever the CLI adapter contract holds: the lay could write its default table, naming a
    command that may not exist; none in a context with no command line (context_cli, items r168)."""
    import context_cli
    wanted = declared(blocks)
    if wanted and context_cli.absent(into):
        return []
    before = set(_held(into)) if wanted else set()
    given = _given(blocks)
    return ["%s: the item's model lines add the operation, yet the item neither exposes nor withholds it: give it its "
            "table with `shop work line --expose` or withhold it with `shop work line --withhold %s`" % (ident, ident)
            for ident in wanted if ident not in before and ident not in given]


def unheld(into, blocks):
    """The readiness bar's reason of each operation the item's CLI adapter block exposes or withholds that neither the
    domain model at `into` (taken before the lay) nor a model line of the item holds (items r171, r172, i1700): its
    lay would write an entry of the adapter contract for no operation."""
    given = [(i, "exposes") for b in getattr(blocks, "adapters", ()) if b.port == backlog_adapter.PORT
             for i, _ in b.tables]
    given += [(i, "withholds") for b in getattr(blocks, "adapters", ()) if b.port == backlog_adapter.PORT
              for i in b.withheld]
    if not given:
        return []
    known = set(_held(into)) | set(declared(blocks))
    return ["%s: the item's cli adapter block %s the operation, yet neither the domain model nor the item's model "
            "lines hold it: take it out with `shop work line --drop-adapter %s`" % (ident, how, ident)
            for ident, how in given if ident not in known]


def reasons(into, blocks):
    """The readiness bar's reasons of the item's operations and adapter blocks: `unoffered`'s, then `unheld`'s."""
    return unoffered(into, blocks) + unheld(into, blocks)


def lay(into, blocks, files):
    """The item's model lines laid (backlog_model), then its adapter blocks (backlog_adapter), then the table of each
    operation the model lines add that nothing names in the CLI contract, the contract's path added to `files`; in a
    context with no command line (context_cli), the table of no operation they add, any the contract held taken out
    (applying r78), the item's tables and withholdings of other operations laid (applying r10, r11, r13)."""
    import context_cli
    wanted = declared(blocks)
    before = set(_held(into)) if wanted else set()
    absent = bool(wanted) and context_cli.absent(into)
    added = [i for i in wanted if i not in before]
    backlog_model.lay(into, blocks, files)
    backlog_adapter.lay(into, blocks, files, untabled=set(added) if absent else ())
    path = backlog_adapter.contract_path(into, backlog_adapter.PORT)
    new = added if absent else [i for i in added if i not in _given(blocks)]
    if not new or not path.is_file():
        return
    text = was = path.read_text(encoding="utf-8")
    held = {} if absent else _held(into, unported=True)
    for ident in new:
        if absent:
            text = adapter_tables.without(text, ident)
        elif ident in held and not adapter_tables.table(text, ident) and ident not in adapter_tables.unexposed(text):
            text = adapter_tables.with_table(text, adapter_tables.of(held[ident], text))
    if text != was:
        path.write_text(text, encoding="utf-8")
        files.append(path.relative_to(into).as_posix())
