"""The page of a product feature (capability pages r63, i1624), the page the work page's Up next links for each product
feature: `opened(root, feature)` gives what `spec show feature` gives of it (product_show_feature), its items read as
every page reads them (`placed`), each item placed under it a link with its title and its status, and its progress, how many of them are delivered of all; a product
feature the product does not hold refused. It is made from the files when it is asked for, as every page is, and
changes nothing. `address(feature)` is its path on the server (spec_page_server), the query `FEATURE` of the front
page's."""
import html
from dataclasses import dataclass, field
from urllib.parse import urlencode

import product_show_feature
import product_store
from spec_page_front import artifacts
from spec_page_shell import HOME, anchor, box_of, shell, whole
from spec_pages import Shop

FEATURE = "feature"


def address(feature):
    """The path of the page of the product feature `feature`."""
    return "/?" + urlencode({FEATURE: feature})


@dataclass
class Feature:
    title: str
    shown: dict         # what `spec show feature` gives of it
    links: list = field(default_factory=list)
    html: str = ""

    def as_dict(self):
        return {"kind": "product feature", "title": self.title, "home": HOME, "search_box": box_of(), **self.shown,
                "links": self.links}


def row(page, shop, item):
    found = shop.readable(item["id"])
    page.links.append({"for": item["id"], "opens": item["id"], "kind": found.kind if found else "item",
                       "title": item["title"]})
    cells = (whole(anchor(item["id"], item["id"])), whole(html.escape(item["title"] or ""), False),
             '<span class="status">%s</span>' % html.escape(item["status"] or ""))
    return "<tr>%s</tr>" % "".join("<td>%s</td>" % cell for cell in cells)


def placed(shop, feature):
    """What `spec show feature` gives of the product feature `feature` (product_show_feature), its items read as every
    page reads them, an item that does not read left out; refused when the product does not hold it."""
    if feature not in product_store.read(shop.layout.folder).get("features", {}):
        product_show_feature.show(shop.layout.folder, feature)      # its refusal, naming it
    items = [{"id": i.name, "title": i.title, "status": i.status}
             for i in artifacts(shop, "item", shop.layout.backlog) if i.fields.get("feature") == feature]
    return {"product feature": feature, "items": items, "count": len(items),
            "delivered": sum(1 for i in items if i["status"] == "delivered")}


def opened(root, feature, names=None):
    """The page of the product feature `feature` of the shop of `root`; `names`, its `reading` kept from one page to the
    next (spec_page_html)."""
    shop = names.shop() if names else Shop(root)
    shown = placed(shop, feature)
    page = Feature(feature, shown)
    rows = [row(page, shop, item) for item in shown["items"]]
    table = ('<table>\n<tr><th>item</th><th>title</th><th>status</th></tr>\n%s\n</table>' % "\n".join(rows)
             if rows else '<p class="none">No item is placed under it.</p>')
    progress = '<p class="count">%d of %d items delivered</p>' % (shown["delivered"], shown["count"])
    page.html = shell(feature, '<header><p class="kind">product feature</p><h1>%s</h1></header>\n<main>\n%s\n%s\n'
                               '</main>' % (html.escape(feature), progress, table), shop=shop)
    return page
