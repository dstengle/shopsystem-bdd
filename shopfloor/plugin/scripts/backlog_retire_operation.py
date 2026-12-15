"""One operation of a service retired from the domain model (i1638, drafting r145, r146, applying r74).

`work line <item> --into <capability> --retire-model "operation <service>.<operation>"` retires the operation line
(`  operation <operation>(...)`, with its continuation lines) of the service the model of the capability's module
declares, as `--retire-model` retires a whole element (backlog_retire); refused naming the model line when the service
does not declare the operation. Its lay takes the operation line out of the service, and the operation's tables
`[operations."<service>.<operation>"]` (and the operation out of `[unexposed]`) out of every adapter contract; the
vocabulary entries that mean the operation go as an element's do (backlog_retire_lay)."""
import re

import adapter_tables
import backlog_model
from plumbing import layout

HEADER = re.compile(r"^operation ([^.()]+?)\.([^.()]+)$")


def named(header):
    """(service, operation) of a model line `operation <service>.<operation>`, or None."""
    found = HEADER.match(" ".join(header.split()))
    return (found.group(1).strip(), found.group(2).strip()) if found else None


def _indent(line):
    return len(line) - len(line.lstrip(" "))


def span(body, header):
    """(start, end) of the operation's line and its continuation lines in the model lines `body`, or None."""
    service, operation = named(header)
    at = backlog_model._at(body, "service %s" % service)
    if at is None:
        return None
    end = backlog_model._end(body, at)
    start = next((n for n in range(at + 1, end) if re.match(r"operation %s\s*\(" % re.escape(operation),
                                                            body[n].strip())), None)
    if start is None:
        return None
    stop = start + 1
    while stop < end and (not body[stop].strip() or _indent(body[stop]) > _indent(body[start])):
        stop += 1
    while stop > start + 1 and not body[stop - 1].strip():
        stop -= 1
    return start, stop


def lay(into, retirement, files):
    """The operation line taken out of the module's model and its tables out of each adapter contract, each path
    changed added to `files`; False when the module's service declares no such operation."""
    import backlog_module_move_lay as laid
    import spec_modules
    path, lines, start, end = laid._body(into, retirement.module)
    found = span(lines[start:end], retirement.what)
    if found is None:
        return False
    path.write_text("\n".join(lines[:start + found[0]] + lines[start + found[1]:]))
    files.append(spec_modules.rel(into, retirement.module))
    ident = "%s.%s" % named(retirement.what)
    lay_out = layout.located(into)
    folder = lay_out.adapter_contracts
    for contract in sorted(folder.glob("*.toml")) if folder.is_dir() else ():
        text = contract.read_text()
        changed = adapter_tables.without(text, ident) if ident in adapter_tables.operations(text) else text
        if ident in adapter_tables.unexposed(changed):
            changed = adapter_tables.listed(changed, ident, False)
        if changed != text:
            contract.write_text(changed)
            files.append(lay_out.relative(contract))
    return True
