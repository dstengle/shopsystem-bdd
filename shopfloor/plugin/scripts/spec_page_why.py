"""Why a requirement is there, in one place of its page (capability pages, i1576): `why(writer, items)`, under the heading
Why it is here, the job statement of each job its requirement group serves, the items that brought it with the merged
batches that delivered them, each quote and each design-decision those items cite with its title, and each review of
those batches. An item cites what its notes or its lines name as an artifact mention (spec_pages), nothing its other
sections or its fields name. `writer` is the page's (spec_page_html), which notes each link it writes; the jobs and what
is cited are noted in the page's `told`, for `--json`."""
import html
import itertools

import spec_page_capability
from product_layer import name_of

CITING = ("## Notes", "## Requirements")        # the sections of an item that hold its notes and its lines
CITED = {"quote": "The person said, in", "design-decision": "It stands on"}


def jobs(writer):
    """The HTML of each job the group of the page's requirement serves, with its job statement."""
    page = writer.page
    names = list(dict.fromkeys(name_of(job) for job in page.artifact.fields.get("serves", ())))
    held = spec_page_capability.statements(writer.shop.root) if names else {}
    page.told["jobs"] = [{"name": name, "statement": held.get(name) or None} for name in names]
    return ['<p class="serves">It serves the job %s</p>' % spec_page_capability.job_said(held, name) for name in names]


def origin(writer, items):
    """The HTML of each item of `items` that brought the requirement, with the batch that delivered it."""
    out = []
    for item in items:
        brought = "Brought by %s %s" % (writer.link(item.name, item), html.escape(item.shown))
        batches = [writer.link(batch.name, batch) for batch in writer.shop.history.delivered(item.name)]
        out.append("<p>%s%s</p>" % (brought, ", in " + ", ".join(batches) if batches else ""))
    return out


def cited(writer, item):
    """The quotes and the design-decisions the notes and the lines of `item` name, in their order."""
    lines = item.text.splitlines()
    starts = [at for at, level in writer.headings(lines) if level <= 2] + [len(lines)]
    text = "\n".join("\n".join(lines[start:end]) for start, end in itertools.pairwise(starts)
                     if lines[start].strip() in CITING)
    return [found for _, _, found in writer.shop.mentions(text) if found.kind in CITED]


def cites(writer, items):
    """The HTML of each quote, then of each design-decision, that `items` cite, once each, with its title."""
    found = {one.name: one for item in items for one in cited(writer, item)}.values()
    ordered = [one for kind in CITED for one in found if one.kind == kind]
    writer.page.told["cites"] = [{"name": one.name, "title": one.title} for one in ordered]
    return ["<p>%s %s: %s</p>" % (CITED[one.kind], writer.link(one.name, one), html.escape(one.title))
            for one in ordered]


def reviews(writer, items):
    """The HTML of a link for each review of the merged batches that delivered `items`."""
    batches = {batch.name: batch for item in items for batch in writer.shop.history.delivered(item.name)}
    found = [writer.link(review.name, review) for batch in batches.values() for review in writer.shop.reviews(batch)]
    return ["<p>Reviewed in %s</p>" % ", ".join(found)] if found else []


def why(writer, items):
    """The HTML, in parts, of why the page's requirement, which `items` brought, is there; none when nothing says."""
    said = jobs(writer) + origin(writer, items) + cites(writer, items) + reviews(writer, items)
    return ['<section class="why">\n<h2>Why it is here</h2>\n%s\n</section>' % "\n".join(said)] if said else []
