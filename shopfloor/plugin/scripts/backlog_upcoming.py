"""The backlog's upcoming work by epic (capability items r174, i1618, i1687): each item not `delivered` that an epic
holds, under its epic, in rank order. `work backlog` prints it as its last section and gives it in `--json` as
`upcoming`, each only once an epic holds such an item; an item no epic holds is in no group."""
import backlog_items
import epic

HEADING = "## upcoming by epic"


def epic_of(root):
    """{item name: the epic that holds it} of every epic of the context."""
    return {name: found for found in epic.epics(root) for name in found.items}


def groups(root, items):
    """[(the epic, [items in rank order])]: the epics by number."""
    holding = epic_of(root)
    out = {}
    for item in items:
        found = holding.get(item.name)
        if found is not None and item.status != "delivered":
            out.setdefault(found.name, (found, []))[1].append(item)
    return [held for _, held in sorted(out.items(), key=lambda kv: epic.number(kv[0]))]


def text(root, items):
    """The section `work backlog` ends with, or "" when no epic holds an item not delivered."""
    found = groups(root, items)
    if not found:
        return ""
    lines = [HEADING]
    for held, its in found:
        lines += ["", "### %s" % epic.label(held), ""] + ["- %s" % backlog_items.label(i) for i in its]
    return "\n".join(lines) + "\n"


def as_json(root, items):
    """[{"epic", "title", "items": [names]}]."""
    return [{"epic": held.name, "title": held.title, "items": [i.name for i in its]} for held, its in groups(root, items)]
