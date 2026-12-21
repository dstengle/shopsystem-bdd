"""The undelivered items an item depends on, laid before it by the readiness bar and by `spec parse --item` (b1099: items
r185-r189, parsing r60-r62), so that the item may use a word or a line one of them brings before it is merged: each
after those it depends on itself (`of`), its ids moved past the spec's, the item's and those laid before it (`laid`);
and what the bar refuses the item for when one of them does not pass (`unmet`). The bar reads them as its state before
the item, so what it says is of the item's own lines only."""
import copy

import backlog_items
import backlog_relied
from backlog_renumber import renumber
from backlog_section import SECTION, ids, read, render


def of(root, item):
    """The items `item` depends on, directly or not, that are not `delivered`, each once, after those it depends on
    itself. A dependency on an item there is not is passed over: the pick holds the item for it."""
    if not item.depends_on:
        return []
    by_name, found, seen = {i.name: i for i in backlog_items.items(root)}, [], {item.name}

    def walk(one):
        for name in one.depends_on:
            on = by_name.get(name)
            if on is None or name in seen or on.status == "delivered":
                continue
            seen.add(name)
            walk(on)
            found.append(on)
    walk(item)
    return found


def _carried(item, moved):
    """The item with each id its `Relied on by:` lines name of a line laid before it (`moved`: {id: id laid}) carried to
    the id laid; an id of its own is its own."""
    blocks = read(item, "the item %s" % item.name)
    own = set(ids(blocks))
    pairs = [(old, new) for old, new in moved.items() if old != new and old not in own]
    if pairs and any(g.relied for b in blocks for g in b.groups):
        blocks[:] = [b._replace(groups=backlog_relied.renumbered(b.groups, pairs)) for b in blocks]
        item = copy.deepcopy(item)
        item.sections[SECTION] = render(blocks)
    return item


def laid(root, item):
    """(copies of the items `of` gives, numbered to be laid in order before the item, the item over them)."""
    found = of(root, item)
    if not found:
        return [], item
    taken, moved, out = {}, {}, []
    renumber(root, copy.deepcopy(item), taken)      # the item keeps its ids: they give way to them
    for one in found:
        one = _carried(copy.deepcopy(one), moved)
        held = ids(read(one, "the item %s" % one.name))
        pairs = dict(renumber(root, one, taken))
        for old in held:
            moved.setdefault(old, pairs.get(old, old))
        out.append(one)
    return out, _carried(item, moved)


def alone(root, items):
    """`laid` of the one item of `items`, as (the items before it, [the item])."""
    before, item = laid(root, items[0])
    return before, [item]


def _said(item, reasons):
    return "it depends on %s, which does not meet the readiness bar: %s" % (backlog_items.label(item), "; ".join(reasons))


def unmet(root, item, bar):
    """A reason for each undelivered item `item` depends on that does not pass, by the reasons `bar(root, item,
    others)` gives of each, checked once over those it depends on, its ids moved past the spec's as `work ready` moves
    them; one over an item that does not pass does not pass either."""
    failed = {}

    def through(one):
        return [_said(*failed[name]) for name in one.depends_on if name in failed]
    for one in of(root, item):
        reasons = through(one)
        if not reasons:
            checked = copy.deepcopy(one)
            renumber(root, checked, {})
            before, checked = laid(root, checked)
            reasons = bar(root, checked, before)[0]
        if reasons:
            failed[one.name] = (one, reasons)
    return through(item)
