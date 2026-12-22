"""The readiness bar's reasons of the violations an item's lay brings (b77, b333, b477, b721, b731, r525; items r253,
i1709, i1713; the batch's: v_graph_unbound, left out by readiness_bar, and the node binding of an operation the item
retires, by `_left`, i1898): each violation of a `model.lp` rule in its copy with its lines laid in, not in the copy's
before the lay, named by what of the item it names (a requirement, a model line's element, an operation or an outcome of
the bound check, a transition of its own line, a `graph:` pair it writes), and one it names nothing of by the rule
and the violation detail, its arguments as batch_violations names them, so a laid specification holding a violation
is never readied."""
import re

import backlog_graph
import backlog_lines
import readiness_bound

# The rules of a node binding left of an operation the item retires (items r253): only the batch writes the graph adapter
# contract, so the batch's finish check refuses it. Implemented in model.lp, not here (model_rules.skipped).
SKIPPED_RULES = {"v_graph_binding_no_operation", "v_graph_binding_unrequested"}


def _left(new):
    """The violations of `new` left to the batch: those of a node binding whose operation the lay takes out of the
    model. No item writes a binding, so one newly of no operation is of an operation the item retires; one only newly
    unrequested, its operation still declared, is named."""
    retired = {args[0] for name, args in new if name in SKIPPED_RULES and len(args) == 2}      # (binding, operation)
    return {(name, args) for name, args in new if name in SKIPPED_RULES and args[0] in retired}


def reasons(blocks, new, labels, facts):
    """A reason for each violation of `new` ((code, args), the lay's) not left to the batch (`_left`), named by what of
    the item it names, else by the rule and its violation detail (r253); `facts` those the copy's violations were
    solved over."""
    new = new - _left(new)
    mine = {"%s#%s" % (b.capability, g.id) for b in blocks for g in b.groups} | set(backlog_lines.ids(blocks))
    ops = readiness_bound.operations(model_elements(blocks), facts, mine)

    def named(found):
        out = []
        for name, args in sorted(found):
            short = [a.rsplit("/", 1)[-1] for a in args]       # capability/<context>/<name>#g<n> as <name>#g<n>
            for k, node in enumerate(short):
                if node in mine:
                    others = short[:k] + short[k + 1:]
                    out.append("%s: %s %s%s" % (node, name, labels.get(name, ""),
                                                ": with %s" % ", ".join(others) if others else ""))
            if name.startswith("v_m") and not set(short) & mine:    # a domain model rule over its model lines (b477)
                out += _modelled(blocks, name, labels.get(name, ""), args)
        out += readiness_bound.reasons(found, ops, labels)
        out += readiness_bound.transitions(found, facts, mine, labels)     # v_m9 of its own line (b731)
        out += backlog_graph.undeclared(blocks, found, labels, mine)      # a live requirement's pair (r525)
        return out
    unnamed = ["the specification with its lines laid in: %s %s: %s" % (name, labels.get(name, ""), ", ".join(args))
               for name, args in sorted(new) if not named({(name, args)})]     # r253
    return list(dict.fromkeys(named(new) + unnamed))


def model_elements(blocks):
    """{qualified id: what the refusal calls it} of each element the item's model lines declare or restate: an
    object or a service by its name, an operation as `<service>.<operation>` (b477)."""
    import backlog_model
    found = {}
    for model in getattr(blocks, "models", ()):
        for header, members in backlog_model.chunks(model.lines):
            kind, _, rest = header.partition(" ")
            name = rest.split(" kind of ", 1)[0].strip()
            if kind not in ("object", "service") or not name:
                continue
            found.setdefault(name, "%s %s" % (kind, name))
            for member in members if kind == "service" else ():
                op = re.match(r"\s*operation\s+([\w-]+)", member)
                if op:
                    found["%s.%s" % (name, op.group(1))] = "operation %s.%s" % (name, op.group(1))
    return found


def _modelled(blocks, name, label, args):
    """The reason of a violation the lay brings that names an element of the item's model lines (the most specific
    one: an operation before its service), naming the model line by its element and the rule, else none."""
    elements = model_elements(blocks)
    for arg in args:
        hit = elements.get(arg) or next((elements[e] for e in sorted(elements, key=len, reverse=True)
                                         if arg.startswith(e + ".")), None)
        if hit:
            others = [a for a in args if a != arg]
            return ["the model line of %s (%s model): %s %s%s" % (
                hit, ", ".join(m.module for m in blocks.models), name, label,
                ": with %s" % ", ".join(others) if others else "")]
    return []
