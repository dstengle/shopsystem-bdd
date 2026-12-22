"""What the page of an epic says of its items (capability pages, i1575), for `--json`: `tell(writer)` notes in the page's
`told` how many of them are delivered of how many, and each with its title and its status: those still to deliver first,
then the delivered ones, then the refused and the withdrawn, which are not counted, each part in the order the epic's
file holds them (`GROUPS`), and last an item the shop does not hold; `writer`, the page's (spec_page_html), notes the
link of each. The front end draws the page from its data (spec_page_artifact_data, i1846), in the same parts."""
LEFT, DELIVERED, DROPPED, LOST = GROUPS = ("Still to deliver", "Delivered", "Refused or withdrawn", "Not found")


def group(item):
    """The part `item` is in, one of GROUPS; an item that is not found, None, the last."""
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


def tell(writer):
    """What the page of the epic says of its items, noted with their links."""
    groups = grouped(writer)
    items = [each for some in groups.values() for each in some]
    writer.page.told.update(
        items=[{"name": name, "title": item and item.shown, "status": item and item.status} for name, item in items],
        items_counted=len(groups[LEFT]) + len(groups[DELIVERED]), delivered=len(groups[DELIVERED]))
    for name, item in items:
        if item:
            writer.link(name, item)
