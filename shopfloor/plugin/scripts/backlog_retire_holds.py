"""An element retired out of every aggregate that holds it (applying r79, i1704): a model line retirement of an object,
an actor or a service takes the element's name out of each `holds:` line of an aggregate in the model fence of every
module, and a `holds:` line left with no element out with it, so that an apply never leaves an aggregate holding an
element no model declares (spec check's v_aggregate_undeclared)."""
import re

import spec_modules

ELEMENTS = ("object", "actor", "service")      # the kinds an aggregate may hold (domain_model_aggregates' model_element)
HOLDS = re.compile(r"^(\s+)holds:(.*)$")


def element(header):
    """The name of the element the model line `header` declares, or None of a line of no kind an aggregate holds."""
    kind, _, name = " ".join(header.split()).partition(" ")
    if kind not in ELEMENTS:
        return None
    return re.sub(r" kind of .*$", "", name).split(":")[0].strip() or None


def _without(lines, name):
    """The lines of a module's file with `name` out of every `holds:` line of an aggregate in its model fence."""
    out, fenced, aggregate = [], False, False
    for line in lines:
        if line.strip().startswith("```"):
            fenced, aggregate = line.strip() == "```model", False
        elif fenced and line.strip() and not line[0].isspace():
            aggregate = line.split(" ", 1)[0] == "aggregate"
        found = HOLDS.match(line) if fenced and aggregate else None
        if found:
            parts = [p.strip() for p in found.group(2).split(";") if p.strip()]
            if name in parts:
                kept = [p for p in parts if p != name]
                if kept:
                    out.append("%sholds: %s" % (found.group(1), "; ".join(kept)))
                continue
        out.append(line)
    return out


def lay(into, header, files):
    """The element the retired model line `header` declares taken out of every aggregate holding it, in the context
    folder `into`; each model file changed added to `files`."""
    name = element(header)
    if name is None:
        return
    for path in spec_modules.files(into):
        lines = path.read_text().split("\n")
        changed = _without(lines, name)
        if changed != lines:
            path.write_text("\n".join(changed))
            rel = spec_modules.rel(into, path.stem)
            if rel not in files:
                files.append(rel)
