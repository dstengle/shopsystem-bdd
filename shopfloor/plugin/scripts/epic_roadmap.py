"""The roadmap (capability epics, b1209): what the person reads to steer the work by epic, `work epic roadmap`. Each
epic that is not closed, in the person's rank order (an epic with no rank after the ranked ones, by number), with its
items, each after the items of the epic it depends on and otherwise by value, the highest first; then the open items
that are in no epic, in the same order. A closed epic is left out."""
import json

import backlog_items
import epic
from backlog_place import OPEN
from backlog_view import cell

VALUES = ("high-value", "medium-value", "low-value")


def by_value(item):
    """An item's place among items of no dependency between them: its value, the highest first, then its number."""
    value = VALUES.index(item.value) if item.value in VALUES else len(VALUES)
    return value, backlog_items.number(item.name)


def by_rank(found):
    return found.rank is None, found.rank or 0, epic.number(found.name)


def roadmap(root):
    """([(each epic that is not closed, its items in order)] in rank order, the open items in no epic in order)."""
    every = {i.name: i for i in backlog_items.items(root)}
    held = sorted((e for e in epic.epics(root) if e.status != "closed"), key=by_rank)
    in_epics = {name for e in epic.epics(root) for name in e.items}
    loose = [i for i in every.values() if i.name not in in_epics and i.status in OPEN]
    return ([(e, epic.ordered([backlog_items.find(root, n) for n in e.items], by_value)) for e in held],
            epic.ordered(loose, by_value))


def _table(items):
    return ["| id | status | value | title |", "|---|---|---|---|"] + [
        "| %s | %s | %s | %s |" % (i.name, i.status, i.value or "unrated", cell(i.title)) for i in items]


def shown(held, loose):
    """The lines of `work epic roadmap`: each epic with its status, rank and items, then the items in no epic."""
    out = []
    for found, items in held:
        rank = "rank %d" % found.rank if found.rank is not None else "unranked"
        out += ["## %s (%s, %s)" % (epic.label(found), found.status, rank), ""]
        out += (_table(items) if items else ["No item is in %s." % found.name]) + [""]
    if not held:
        out += ["No epic is open.", ""]
    out += ["## In no epic", ""]
    return out + (_table(loose) if loose else ["Every open item is in an epic."])


def as_dict(held, loose):
    def row(i):
        return {"id": i.name, "status": i.status, "value": i.value, "title": i.title}
    return {"epics": [{"id": e.name, "title": e.title, "status": e.status, "rank": e.rank,
                       "items": [row(i) for i in items]} for e, items in held],
            "in no epic": [row(i) for i in loose]}


def cmd_roadmap(args):
    held, loose = roadmap(args.root)
    print(json.dumps(as_dict(held, loose)) if args.json else "\n".join(shown(held, loose)))
    return 0
