"""The front page of the shop (capability pages, i1555), the page of no one artifact: `opened(root)` gives the product the
shop has, its purpose, its actors and its jobs, each job in its own statement beside a link for each capability that
serves it, or the words that no product is described; each live capability beside its purpose, with how many requirements
it has and how many are not built; what is in flight, the started epics, the open batches and the ready items, each a
link; and what changed recently, the batches merged last, each with its merge date and the items it delivered (i1573);
with its HTML, which has under the product one line of links to the sections on the page (`contents`, i1581). It is made
from the files when it is asked for, as every page is. A product file that does not read is said so in its place
(`unread`)."""
import html
from dataclasses import dataclass, field

import product_store
import spec_batch_merges
from plumbing.shop_refused import Refused
from product_layer import name_of
from spec_page_html import Noting, Page, Writer, split
from spec_page_names import order
from spec_page_shell import HOME, anchor, box_of, shell, titled
from spec_pages import Shop
from spec_requirement_history import done

ENDED = ("merged", "abandoned")     # the statuses of a batch that is open no more
RECENT = 5      # how many of the batches merged last the page gives
NONE = "no product"
STYLE = """
.purpose{font-size:1.3rem;line-height:1.5}.jobs,.shown{list-style:none;padding:0}.jobs li{margin:1rem 0}
.jobs small{display:block;color:#555}.shown li{margin:.4rem 0}.count{color:#555;margin-left:.5rem}
.what{color:#444;font-size:.95rem;line-height:1.4}.what>*{margin:0}.what>*+*{margin-top:.3rem}
.contents{display:flex;flex-wrap:wrap;gap:.2rem 1.2rem;margin:1rem 0}.date{color:#555;margin-left:.5rem}"""


@dataclass
class Front:
    title: str
    product: dict | None = None         # its id, purpose and actors, and its jobs, each a name and a statement
    unread: str | None = None           # why the product file does not read
    capabilities: list = field(default_factory=list)    # each a name, a title, a purpose and its numbers of requirements
    merged: list = field(default_factory=list)      # the batches merged last: a name, a merge date, the items delivered
    links: list = field(default_factory=list)
    sections: list = field(default_factory=list)    # the sections on the page, in order: each an id and a title
    html: str = ""

    def as_dict(self):
        return {"kind": "front page", "title": self.title, "product": self.product, "product_unread": self.unread,
                "no_product": self.no_product, "home": HOME, "search_box": box_of(), "capabilities": self.capabilities,
                "merged": self.merged, "links": self.links}

    @property
    def no_product(self):
        """Whether the shop has no product, which one that does not read is not."""
        return self.product is None and self.unread is None

    def link(self, artifact, shown, **marks):
        """The HTML link for `artifact`, read as `shown`, noted with the job statement or the purpose it `marks`."""
        self.links.append({"for": artifact.name, "opens": artifact.name, "kind": artifact.kind,
                           "title": artifact.title, **marks})
        return anchor(artifact.name, shown)

    def headed(self, title):
        """The HTML heading of the section `title`, noted with the id the link to it names."""
        ident = title.lower().replace(" ", "-")
        self.sections.append((ident, title))
        return '<h2 id="%s">%s</h2>' % (ident, title)


def artifacts(shop, kind, folder):
    """The artifacts of `kind` of the shop whose files are in `folder`, in order; one that cannot be read is none."""
    names = [name for path, name in shop.files() if path.is_relative_to(folder) and "/" not in name]
    return sorted((found for found in map(shop.readable, names) if found and found.kind == kind), key=order)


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
    if front.no_product:
        out.append("<p>In this shop %s is described yet.</p>" % NONE)
    return "\n".join([*out, contents(front), "</header>"])


def contents(front):
    """The HTML of the line of links to the sections on the page: links within it, so none of an artifact."""
    return '<nav class="contents" aria-label="On this page">%s</nav>' % " ".join(
        '<a href="#%s">%s</a>' % section for section in front.sections)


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
    return section(front.headed("What it is for"), "jobs", out, "") if out else ""


def purpose_of(capability):
    """The lines of the purpose of a capability: those of its `## Purpose`, up to the next section."""
    _, body = split(capability.text)
    heads = [at for at, level in Writer.headings(body) if level <= 2] + [len(body)]
    start = next((n for n, at in enumerate(heads[:-1]) if body[at].strip() == "## Purpose"), None)
    return [] if start is None else "\n".join(body[heads[start] + 1:heads[start + 1]]).strip().splitlines()


def capabilities(front, shop, live):
    """The HTML of the live capabilities, each beside its purpose, in which nothing is a link, with how many of its
    requirements are built and how many are not, those that have none folded after the others."""
    out, bare = [], []
    for capability in live:
        held = shop.requirements(capability).values()
        waiting = sum(r.fields["progress"] == "unbuilt" for r in held)
        lines = purpose_of(capability)
        purpose = "\n".join(lines)
        front.capabilities.append({"name": capability.name, "title": capability.title, "purpose": purpose,
                                   "requirements": len(held), "unbuilt": waiting})
        count = "%d of %d built" % (len(held) - waiting, len(held)) if held else "no requirement"
        link = front.link(capability, capability.title, **({"marks": {"purpose": purpose}} if purpose else {}))
        (out if held else bare).append('%s <span class="count">%s</span>%s%s' % (
            link, count, ' <span class="unbuilt">%d not built yet</span>' % waiting if waiting else "",
            '\n<div class="what">%s</div>' % Writer(Noting(), Page(capability.name, capability)).blocks(lines)
            if lines else ""))
    heading = front.headed("What it does")
    if not out or not bare:
        return section(heading, "shown", out or bare, "It has no capability yet.")
    return '%s\n<details class="details"><summary>%d more with no requirement</summary>\n%s\n</details>' % (
        section(heading, "shown", out, ""), len(bare), listed("shown", bare))


def named(front, artifact):
    """The HTML of the name of an artifact, a link, beside its title."""
    return front.link(artifact, artifact.name) + (
        " " + html.escape(artifact.title) if artifact.title != artifact.name else "")


def flying(front, title, some, none):
    """The HTML of the artifacts `some` in flight, each its name a link beside its title, or the words `none`."""
    return section("<h3>%s</h3>" % title, "shown", [named(front, a) for a in some], none)


def recent(front, shop, batches):
    """The HTML of the batches merged last, the newest first, each with its merge date, where a commit holds its merge,
    over the items it delivered."""
    out = []
    for batch, day in spec_batch_merges.last(shop, batches, RECENT):
        items = [item for item in map(shop.readable, done(batch)) if item and item.status == "delivered"]
        front.merged.append({"name": batch.name, "merge_date": day,
                             "items": [{"name": item.name, "title": item.title} for item in items]})
        out.append(named(front, batch) + (' <span class="date">merged on %s</span>' % day if day else "") + (
            "\n" + listed("shown", [named(front, item) for item in items]) if items else ""))
    return section(front.headed("What changed recently"), "shown", out, "No batch is merged yet.")


def section(heading, style, entries, none):
    """The HTML of a list under its `heading`, HTML already; of no entry the words `none`."""
    return "%s\n%s" % (heading, listed(style, entries) if entries else "<p>%s</p>" % none)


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
    shown += [capabilities(front, shop, live), front.headed("In flight")]
    shown.append(flying(front, "Started epics", [
        e for e in artifacts(shop, "epic", lay.epics) if e.status == "started"], "No epic is started."))
    batches = artifacts(shop, "batch", lay.batches)
    shown.append(flying(front, "Open batch", [b for b in batches if b.status not in ENDED], "No batch is open."))
    shown.append(flying(front, "Ready items", [
        i for i in artifacts(shop, "item", lay.backlog) if i.status == "ready"], "No item is ready."))
    shown.append(recent(front, shop, batches))
    front.html = shell(front.title, "%s\n<main>\n%s\n</main>" % (header(front), "\n".join(filter(None, shown))), STYLE,
                       shop=shop)
    return front
