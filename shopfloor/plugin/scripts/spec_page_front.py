"""The front page of the shop (capability pages, i1555), the page of no one artifact: `opened(root)` gives the product the
shop has, its purpose, its actors and its jobs, each job in its own statement beside a link for each capability that
serves it; each live capability with how many requirements it has and how many are not built; and what is in flight, the
started epics, the open batches and the ready items, each a link, with its HTML. It is made from the files when it is
asked for, as every page is. A product file that does not read is said so in its place (`unread`)."""
import html
from dataclasses import dataclass, field

import product_store
from model_product import name_of
from plumbing import shop_files
from plumbing.shop_refused import Refused
from spec_page_names import order
from spec_page_shell import anchor, box_of, shell
from spec_pages import Shop, heading

ENDED = ("merged", "abandoned")     # the statuses of a batch that is open no more
STYLE = """
.purpose{font-size:1.3rem;line-height:1.5}.jobs,.shown{list-style:none;padding:0}.jobs li{margin:1rem 0}
.jobs small{display:block;color:#555}.shown li{margin:.4rem 0}.count{color:#555;margin-left:.5rem}"""


@dataclass
class Front:
    title: str
    product: dict | None = None         # its id, purpose and actors, and its jobs, each a name and a statement
    unread: str | None = None           # why the product file does not read
    capabilities: list = field(default_factory=list)    # each a name, a title and its numbers of requirements
    links: list = field(default_factory=list)
    html: str = ""

    def as_dict(self):
        return {"kind": "front page", "title": self.title, "product": self.product, "product_unread": self.unread,
                "search_box": box_of(), "capabilities": self.capabilities, "links": self.links}

    def link(self, artifact, shown, **marks):
        """The HTML link for `artifact`, read as `shown`, noted with the job statement it `marks`."""
        self.links.append({"for": artifact.name, "opens": artifact.name, "kind": artifact.kind,
                           "title": artifact.title, **marks})
        return anchor(artifact.name, shown)


def artifacts(shop, kind, folder):
    """The artifacts of `kind` of the shop whose files are in `folder`, in order; one that cannot be read is none."""
    names = [name for path, name in shop.files() if path.is_relative_to(folder) and "/" not in name]
    return sorted((found for found in map(shop.readable, names) if found and found.kind == kind), key=order)


def titled(shop):
    """What the shop calls itself: the title of its index file."""
    try:
        return heading(shop_files.read(shop.layout.index, shop.layout.folder)) or "This shop"
    except (shop_files.Refused, FileNotFoundError):
        return "This shop"


def read_product(front, root):
    """The product of the shop in `front`, None when it has none."""
    try:
        held = product_store.read(root)
    except Refused as why:
        front.unread = str(why)
        return
    if any(held[key] for key in ("id", "purpose", "actors", "jobs")):
        front.product = {"id": held["id"], "purpose": held["purpose"], "actors": held["actors"], "jobs": [
            {"name": name_of(job), "statement": said["statement"]} for job, said in held["jobs"].items()]}
        front.title = name_of(held["id"] or "") or front.title


def header(front):
    """The HTML of the product's name, its purpose and whom it is for, or of the shop's name."""
    product = front.product or {}
    out = ['<header><p class="kind">product <strong>%s</strong></p>' % html.escape(product["id"])
           if product.get("id") else "<header>", "<h1>%s</h1>" % html.escape(front.title)]
    if product.get("purpose"):
        out.append('<p class="purpose">%s</p>' % html.escape(product["purpose"]))
    if product.get("actors"):
        out.append("<p>For %s</p>" % html.escape(", ".join(product["actors"])))
    if front.unread:
        out.append("<p>The product is not shown: %s</p>" % html.escape(front.unread))
    return "\n".join([*out, "</header>"])


def jobs(front, shop, live):
    """The HTML of the product's jobs, each its statement with a link for each capability that serves it."""
    serving = {}
    for capability in live:
        for name in dict.fromkeys(name_of(job) for job in shop.serves(capability)):
            serving.setdefault(name, []).append(capability)
    out = []
    for job in front.product["jobs"]:
        links = [front.link(c, c.title, marks=job) for c in serving.get(job["name"], [])]
        out.append(html.escape(job["statement"] or job["name"]) +
                   ("<small>Served by %s</small>" % ", ".join(links) if links else ""))
    return section("What it is for", "jobs", out, "")


def capabilities(front, shop, live):
    """The HTML of the live capabilities, each with how many of its requirements are built and how many are not, those
    that have none folded after the others."""
    out, bare = [], []
    for capability in live:
        held = shop.requirements(capability).values()
        waiting = sum(r.fields["progress"] == "unbuilt" for r in held)
        front.capabilities.append({"name": capability.name, "title": capability.title, "requirements": len(held),
                                   "unbuilt": waiting})
        count = "%d of %d built" % (len(held) - waiting, len(held)) if held else "no requirement"
        (out if held else bare).append('%s <span class="count">%s</span>%s' % (
            front.link(capability, capability.title), count,
            ' <span class="unbuilt">%d not built yet</span>' % waiting if waiting else ""))
    if not out or not bare:
        return section("What it does", "shown", out or bare, "It has no capability yet.")
    return '%s\n<details class="details"><summary>%d more with no requirement</summary>\n%s\n</details>' % (
        section("What it does", "shown", out, ""), len(bare), listed("shown", bare))


def flying(front, title, some, none):
    """The HTML of the artifacts `some` in flight, each its name a link beside its title, or the words `none`."""
    return section(title, "shown", [
        front.link(a, a.name) + (" " + html.escape(a.title) if a.title != a.name else "") for a in some], none, "h3")


def section(title, style, entries, none, tag="h2"):
    """The HTML of a titled list; of no entry the words `none`, or nothing when there are none of these either."""
    if not entries and not none:
        return ""
    return "<%s>%s</%s>\n%s" % (tag, title, tag, listed(style, entries) if entries else "<p>%s</p>" % none)


def listed(style, entries):
    """The HTML list of `entries`, each HTML already."""
    return '<ul class="%s">\n%s\n</ul>' % (style, "\n".join("<li>%s</li>" % entry for entry in entries))


def opened(root, names=None):
    """The front page of the shop of `root`; `names`, its `reading` kept from one page to the next (spec_page_html)."""
    shop = names.shop() if names else Shop(root)
    lay, front = shop.layout, Front(titled(shop))
    read_product(front, root)
    live = sorted((c for c in artifacts(shop, "capability", lay.capabilities) if (c.status or "live") == "live"),
                  key=lambda c: c.title.casefold())
    shown = [jobs(front, shop, live)] if front.product else []
    shown += [capabilities(front, shop, live), "<h2>In flight</h2>"]
    shown.append(flying(front, "Started epics", [
        e for e in artifacts(shop, "epic", lay.epics) if e.status == "started"], "No epic is started."))
    shown.append(flying(front, "Open batch", [
        b for b in artifacts(shop, "batch", lay.batches) if b.status not in ENDED], "No batch is open."))
    shown.append(flying(front, "Ready items", [
        i for i in artifacts(shop, "item", lay.backlog) if i.status == "ready"], "No item is ready."))
    front.html = shell(front.title, "%s\n<main>\n%s\n</main>" % (header(front), "\n".join(filter(None, shown))), STYLE)
    return front
