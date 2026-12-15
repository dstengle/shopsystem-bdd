"""The work page's Up next (capability pages r63, r64, r65, i1624): each started epic that holds an item, a link with its
title, over each product feature an item of the epic moves forward, a link to its page (spec_page_feature) with how many items of the shop move it
forward, how many of them are delivered and how many are in a batch, and the epic's items still to deliver that move it
forward; then the epic's items still to deliver that move no product feature forward, counted together. An item
`delivered`, `refused` or `withdrawn` is no more to deliver (`LEFT_OUT`). `upcoming(work, shop)` notes it in the work
page's `upcoming` and its links and gives its HTML."""
import html

import spec_page_feature
from spec_page_front import artifacts
from spec_page_shell import whole

LEFT_OUT = ("delivered", "refused", "withdrawn")
NONE = "No started epic holds an item."


def feature_of(item):
    return item.fields.get("feature") or None


def held(shop, epic):
    """The items the epic holds, in its order; a name that reads as no item left out."""
    names = epic.fields.get("items")
    found = (shop.readable(name) for name in dict.fromkeys(names if isinstance(names, list) else []))
    return [item for item in found if item and item.kind == "item"]


def told(item):
    return {"name": item.name, "title": item.shown, "status": item.status}


def entry(shop, every, epic, items):
    """What the page gives of the started `epic` holding `items`, `every` the items of the shop."""
    left = [item for item in items if item.status not in LEFT_OUT]
    features = []
    for feature in dict.fromkeys(f for f in map(feature_of, items) if f):
        its = [item.status for item in every if feature_of(item) == feature]
        features.append({"feature": feature, "items": len(its), "delivered": its.count("delivered"),
                         "in_batch": its.count("in-batch"),
                         "to_deliver": [told(item) for item in left if feature_of(item) == feature]})
    alone = [told(item) for item in left if feature_of(item) is None]
    return {"epic": epic.name, "title": epic.title, "features": features,
            "no_feature": {"items": len(alone), "to_deliver": alone}}


def linked_items(work, shop, told_items):
    return ", ".join(work.link(shop.readable(item["name"]), item["name"]) for item in told_items) or "none"


def drawn(work, shop, epic, told_epic):
    """The HTML of a started epic's part of the Up next."""
    head = "<h3>%s%s</h3>" % (work.link(epic, epic.name), " " + html.escape(epic.title) if epic.title != epic.name else "")
    rows = []
    for feature in told_epic["features"]:
        name = feature["feature"]
        opens = spec_page_feature.address(name)     # the page of the product feature (spec_page_feature)
        work.links.append({"for": name, "opens": opens, "kind": "product feature", "title": name})
        cells = (whole('<a href="%s">%s</a>' % (html.escape(opens), html.escape(name))), "%d of %d delivered" % (feature["delivered"], feature["items"]),
                 "%d in a batch" % feature["in_batch"], linked_items(work, shop, feature["to_deliver"]))
        rows.append("<tr>%s</tr>" % "".join("<td>%s</td>" % cell for cell in cells))
    table = ('<table>\n<tr><th>product feature</th><th>progress</th><th>in a batch</th><th>still to deliver</th></tr>'
             '\n%s\n</table>' % "\n".join(rows)) if rows else ""
    alone = told_epic["no_feature"]
    rest = '<p class="unfeatured">In no product feature: %d item%s: %s</p>' % (
        alone["items"], "s" * (alone["items"] != 1), linked_items(work, shop, alone["to_deliver"])) if alone[
            "items"] else ""
    return "\n".join(part for part in (head, table, rest) if part)


def upcoming(work, shop):
    """The HTML of the Up next, each started epic that holds an item noted in `work.upcoming`."""
    every = artifacts(shop, "item", shop.layout.backlog)
    out = []
    for epic in artifacts(shop, "epic", shop.layout.epics):
        items = held(shop, epic) if epic.status == "started" else []
        if items:
            work.upcoming.append(entry(shop, every, epic, items))
            out.append(drawn(work, shop, epic, work.upcoming[-1]))
    return "\n".join(["<h2>Up next</h2>", *(out or ['<p class="none">%s</p>' % NONE])])
