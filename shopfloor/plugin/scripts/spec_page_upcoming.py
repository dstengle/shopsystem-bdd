"""The work page's Up next (capability pages r80, i1624, i1687): each started epic that holds an item, a link with its
title, over the epic's items still to deliver, each a link, counted. An item `delivered`, `refused` or `withdrawn` is
no more to deliver (`LEFT_OUT`). `upcoming(work, shop)` notes it in the work page's `upcoming` and its links and gives
its HTML."""
import html

from spec_page_front import artifacts

LEFT_OUT = ("delivered", "refused", "withdrawn")
NONE = "No started epic holds an item."


def held(shop, epic):
    """The items the epic holds, in its order; a name that reads as no item left out."""
    names = epic.fields.get("items")
    found = (shop.readable(name) for name in dict.fromkeys(names if isinstance(names, list) else []))
    return [item for item in found if item and item.kind == "item"]


def told(item):
    return {"name": item.name, "title": item.shown, "status": item.status}


def entry(epic, items):
    """What the page gives of the started `epic` holding `items`: its items still to deliver."""
    return {"epic": epic.name, "title": epic.title,
            "to_deliver": [told(item) for item in items if item.status not in LEFT_OUT]}


def linked_items(work, shop, told_items):
    return ", ".join(work.link(shop.readable(item["name"]), item["name"]) for item in told_items) or "none"


def drawn(work, shop, epic, told_epic):
    """The HTML of a started epic's part of the Up next."""
    head = "<h3>%s%s</h3>" % (work.link(epic, epic.name), " " + html.escape(epic.title) if epic.title != epic.name else "")
    left = told_epic["to_deliver"]
    rest = '<p class="to-deliver">Still to deliver: %d item%s: %s</p>' % (
        len(left), "s" * (len(left) != 1), linked_items(work, shop, left))
    return "\n".join((head, rest))


def upcoming(work, shop):
    """The HTML of the Up next, each started epic that holds an item noted in `work.upcoming`."""
    out = []
    for epic in artifacts(shop, "epic", shop.layout.epics):
        items = held(shop, epic) if epic.status == "started" else []
        if items:
            work.upcoming.append(entry(epic, items))
            out.append(drawn(work, shop, epic, work.upcoming[-1]))
    return "\n".join(["<h2>Up next</h2>", *(out or ['<p class="none">%s</p>' % NONE])])
