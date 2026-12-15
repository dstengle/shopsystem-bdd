"""The backlog's upcoming work by epic and product feature (capability items r142, r143, i1618): each item not
`delivered` that an epic holds, under its epic and, within the epic, under the product feature it moves forward, an
item that moves none forward under its epic alone (`no product feature`). `work backlog` prints it as its last
section and gives it in `--json` as `upcoming`, each only once an epic holds such an item; an item no epic holds is
in no group."""
import backlog_items
import epic

NO_FEATURE = "no product feature"
HEADING = "## upcoming by epic and feature"


def epic_of(root):
    """{item name: the epic that holds it} of every epic of the context."""
    return {name: found for found in epic.epics(root) for name in found.items}


def groups(root, items):
    """[(the epic, [(product feature or None, [items in rank order])])]: the epics by number, within one the
    features in the order their first item comes, the items with no feature last."""
    holding = epic_of(root)
    out = {}
    for item in items:
        found = holding.get(item.name)
        if found is None or item.status == "delivered":
            continue
        out.setdefault(found.name, (found, {}))[1].setdefault(item.feature, []).append(item)
    return [(found, sorted(features.items(), key=lambda kv: kv[0] is None))
            for _, (found, features) in sorted(out.items(), key=lambda kv: epic.number(kv[0]))]


def text(root, items):
    """The section `work backlog` ends with, or "" when no epic holds an item not delivered."""
    found = groups(root, items)
    if not found:
        return ""
    lines = [HEADING]
    for held, features in found:
        lines += ["", "### %s" % epic.label(held), ""]
        lines += ["- %s: %s" % (feature or NO_FEATURE, ", ".join(backlog_items.label(i) for i in its))
                  for feature, its in features]
    return "\n".join(lines) + "\n"


def as_json(root, items):
    """[{"epic", "title", "features": [{"feature" (None for none), "items": [names]}]}]."""
    return [{"epic": held.name, "title": held.title,
             "features": [{"feature": feature, "items": [i.name for i in its]} for feature, its in features]}
            for held, features in groups(root, items)]
