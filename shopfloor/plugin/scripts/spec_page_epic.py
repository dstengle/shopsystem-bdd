"""What the page of an epic shows beside its text (capability pages, i1575): `main(writer, head, body)`, its fields and its
goal, then how many of its items are delivered of how many (`counted`) and each of its items, a link with its title and its
status: those still to deliver first, then the delivered ones, folded when they are many, and last the refused and the
withdrawn, which are not counted, each part in the order the epic's file holds them (`GROUPS`). An item the shop does not
hold is said so after them all. `writer` is the page's (spec_page_html), which notes each link it writes; what the page
says of the items is noted in its `told`, for `--json`, in the order it gives them."""
import html

from spec_page_shell import whole

FOLD = 30       # the most delivered items the page shows unfolded
LEFT, DELIVERED, DROPPED, LOST = GROUPS = ("Still to deliver", "Delivered", "Refused or withdrawn", "Not found")


def group(item):
    """The heading `item` stands under, one of GROUPS; an item that is not found, None, the last."""
    if item is None:
        return LOST
    return {"delivered": DELIVERED, "refused": DROPPED, "withdrawn": DROPPED}.get(item.status, LEFT)


def grouped(writer):
    """{each of GROUPS: [(the name of an item of the epic, the item or None)]}."""
    names, out = writer.page.artifact.fields.get("items"), {title: [] for title in GROUPS}
    for name in dict.fromkeys(names if isinstance(names, list) else []):
        found = writer.shop.readable(name)
        item = found if found and found.kind == "item" else None
        out[group(item)].append((name, item))
    return out


def without_items(head):
    """The lines of the frontmatter without its `items`, which the page gives below with their titles."""
    out, inside = [], False
    for line in head:
        inside = line.startswith("items:") or inside and line[:1] in " \t-"
        out += [] if inside else [line]
    return out


def row(writer, name, item):
    cells = (whole(writer.link(name, item)), whole(html.escape(item.shown), False),
             '<span class="status">%s</span>' % html.escape(item.status or "")) if item else (
                 whole(html.escape(name)), "no item of this name can be read", "")
    return "<tr>%s</tr>" % "".join("<td>%s</td>" % cell for cell in cells)


def part(writer, title, items):
    """The HTML of the `items` under the heading `title`, the delivered ones folded when they are many."""
    shown = "<table>\n%s\n</table>" % "\n".join(row(writer, *each) for each in items)
    if title == DELIVERED and len(items) > FOLD:
        shown = '<details class="details"><summary>%d items</summary>\n%s\n</details>' % (len(items), shown)
    return "<h3>%s</h3>\n%s" % (title, shown)


def unlisted(page):
    """The artifacts the HTML of `page` names below as naming it: on an epic's, not the items it lists already (i1579);
    `--json` gives them all."""
    if page.artifact.kind != "epic":
        return page.back
    names = {item["name"] for item in page.told["items"]}
    listed = {link["opens"] for link in page.links if link["for"] in names}
    return [artifact for artifact in page.back if artifact.name not in listed]


def counted(told):
    """The words that say how many items an epic has and how many are delivered."""
    if not told["items_counted"]:
        return "It has no item to deliver."
    return "Delivered: %d of %d item%s" % (told["delivered"], told["items_counted"], "s" * (told["items_counted"] != 1))


def main(writer, head, body):
    """The HTML of an epic's fields and text, and of its items below them."""
    groups, told = grouped(writer), writer.page.told
    told.update(
        items=[{"name": name, "title": item and item.shown, "status": item and item.status}
               for items in groups.values() for name, item in items],
        items_counted=len(groups[LEFT]) + len(groups[DELIVERED]), delivered=len(groups[DELIVERED]))
    return "\n".join([
        writer.fields(without_items(head)), writer.blocks(body), "<h2>Items</h2>",
        '<p class="progress">%s</p>' % counted(told),
        *(part(writer, title, items) for title, items in groups.items() if items)])
