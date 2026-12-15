"""The page of a product feature (capability pages r63, r66-r71; i1624, i1626), the page the work page's Up next links
for each product feature: `opened(root, feature)` gives what `spec show feature` gives of it (product_show_feature), its
items read as every page reads them (`placed`), and its progress, how many of them are delivered of all; each job it
serves with the job statement the product file holds, the use cases and the queries it is made of by name; and each item
placed under it a link with its title and its status, under the delivered, those in a batch and those not started
(`GROUPS`). A product feature the product does not hold is refused. It is made from the files when it is asked for, as
every page is, and changes nothing. `address(feature)` is its path on the server (spec_page_server), the query
`FEATURE` of the front page's."""
import html
from dataclasses import dataclass, field
from urllib.parse import urlencode

import product_show_feature
import product_store
from spec_page_front import artifacts
from spec_page_shell import HOME, anchor, box_of, shell, whole
from spec_pages import Shop

FEATURE = "feature"
# each heading the items are shown under, with the statuses it holds (None: every status no other heading holds)
GROUPS = (("Delivered", ("delivered",)), ("In a batch", ("in-batch",)), ("Not started", None),
          ("Refused or withdrawn", ("refused", "withdrawn")))


def address(feature):
    """The path of the page of the product feature `feature`."""
    return "/?" + urlencode({FEATURE: feature})


@dataclass
class Feature:
    title: str
    shown: dict         # what `spec show feature` gives of it, with its jobs, use cases and queries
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
    page reads them, an item that does not read left out, with each job it serves and the job statement, its use case
    names and its query names, as the product file holds them; refused when the product does not hold it."""
    product = product_store.read(shop.layout.folder)
    declared = product.get("features", {}).get(feature)
    if declared is None:
        product_show_feature.show(shop.layout.folder, feature)      # its refusal, naming it
    items = [{"id": i.name, "title": i.title, "status": i.status}
             for i in artifacts(shop, "item", shop.layout.backlog) if i.fields.get("feature") == feature]
    jobs = product.get("jobs", {})
    return {"product feature": feature, "items": items, "count": len(items),
            "delivered": sum(1 for i in items if i["status"] == "delivered"),
            "jobs": [{"job": job, "statement": jobs.get(job, {}).get("statement", "")}
                     for job in declared.get("serves", [])],
            "use cases": list(declared.get("use_cases", [])), "queries": list(declared.get("queries", []))}


def grouped(items):
    """[(each heading of GROUPS, the items under it)], a heading with none left out."""
    named = {status for _, statuses in GROUPS if statuses for status in statuses}
    out = [(heading, [i for i in items if (i["status"] in statuses if statuses else i["status"] not in named)])
           for heading, statuses in GROUPS]
    return [(heading, its) for heading, its in out if its]


def listed(heading, names, none):
    shown = "<ul>%s</ul>" % "".join("<li>%s</li>" % html.escape(n) for n in names) if names else (
        '<p class="none">%s</p>' % none)
    return "<h2>%s</h2>\n%s" % (heading, shown)


def jobs_of(jobs):
    shown = "<ul>%s</ul>" % "".join('<li><span class="id">%s</span> %s</li>' % (
        html.escape(j["job"]), html.escape(j["statement"])) for j in jobs) if jobs else (
        '<p class="none">It serves no job.</p>')
    return "<h2>Jobs</h2>\n%s" % shown


def items_of(page, shop, items):
    parts = []
    for heading, its in grouped(items):
        rows = "\n".join(row(page, shop, item) for item in its)
        parts.append('<h3>%s</h3>\n<table>\n<tr><th>item</th><th>title</th><th>status</th></tr>\n%s\n</table>' % (
            heading, rows))
    return "<h2>Items</h2>\n%s" % ("\n".join(parts) or '<p class="none">No item is placed under it.</p>')


def opened(root, feature, names=None):
    """The page of the product feature `feature` of the shop of `root`; `names`, its `reading` kept from one page to the
    next (spec_page_html)."""
    shop = names.shop() if names else Shop(root)
    shown = placed(shop, feature)
    page = Feature(feature, shown)
    progress = '<p class="count">%d of %d items delivered</p>' % (shown["delivered"], shown["count"])
    body = "\n".join((progress, jobs_of(shown["jobs"]),
                      listed("Use cases", shown["use cases"], "It is made of no use case."),
                      listed("Queries", shown["queries"], "It is made of no query."),
                      items_of(page, shop, shown["items"])))
    page.html = shell(feature, '<header><p class="kind">product feature</p><h1>%s</h1></header>\n<main>\n%s\n'
                               '</main>' % (html.escape(feature), body), shop=shop)
    return page
