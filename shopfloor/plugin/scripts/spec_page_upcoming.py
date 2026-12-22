"""How the work page draws its Up next (capability pages r80, i1624, i1687), from the `upcoming` spec_page_work_data
gathered: each started epic that holds an item, a link with its title, over the epic's items still to deliver, each a
link, counted. `upcoming(work, shop)` notes the links in the work page and gives its HTML."""
import html

NONE = "No started epic holds an item."


def linked_items(work, shop, told_items):
    return ", ".join(work.link(shop.readable(item["name"]), item["name"]) for item in told_items) or "none"


def drawn(work, shop, told_epic):
    """The HTML of a started epic's part of the Up next."""
    epic = shop.readable(told_epic["epic"])
    head = "<h3>%s%s</h3>" % (work.link(epic, epic.name), " " + html.escape(epic.title) if epic.title != epic.name else "")
    left = told_epic["to_deliver"]
    rest = '<p class="to-deliver">Still to deliver: %d item%s: %s</p>' % (
        len(left), "s" * (len(left) != 1), linked_items(work, shop, left))
    return f"{head}\n{rest}"


def upcoming(work, shop):
    """The HTML of the Up next."""
    out = [drawn(work, shop, epic) for epic in work.data["upcoming"]]
    return "\n".join(["<h2>Up next</h2>", *(out or ['<p class="none">%s</p>' % NONE])])
