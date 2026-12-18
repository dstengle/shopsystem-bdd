"""The work page of the shop (capability pages, i1623), the page of no one artifact, three columns of cards (i1728,
decision 0224): on the left the prioritized work and the Up next (spec_page_board, spec_page_upcoming); in the middle
each batch being built, one whose status is neither merged nor abandoned, a link beside its status, over each item of its
tasks a link with its title and its status; or, with none, the words `no batch being built` (`NONE`); on the right the
work completed (spec_page_board) and a link for each of the batches merged last (`LAST`), with its merge date where a
commit holds its merge.
It is made from the files when it is asked for, as every page is, and changes nothing. `ADDRESS` is its path on the
server (spec_page_server), the query `WORK` of the front page's."""
import html
from dataclasses import dataclass, field

import spec_batch_merges
import spec_page_batch
import spec_page_board
import spec_page_upcoming
from spec_page_front import ENDED, artifacts, section
from spec_page_html import split
from spec_page_shell import (  # noqa: F401  (WORK)
    HOME,
    WORK,
    WORK_ADDRESS,
    WORKS,
    anchor,
    box_of,
    shell,
    titled,
    whole,
)
from spec_pages import Shop

LAST = 3      # how many of the batches merged last the page links
NONE = "no batch being built"
ADDRESS = WORK_ADDRESS


@dataclass
class Work:
    title: str
    building: list = field(default_factory=list)    # each batch being built: a name, a status and its items
    merged: list = field(default_factory=list)      # the batches merged last: a name and a merge date
    upcoming: list = field(default_factory=list)    # each started epic with its items to deliver (spec_page_upcoming)
    prioritized: list = field(default_factory=list)     # each item ready or shaped, in order (spec_page_board)
    completed: list = field(default_factory=list)       # each item delivered, newest first, with its batch and day
    links: list = field(default_factory=list)
    html: str = ""

    def as_dict(self):
        return {"kind": "work page", "title": self.title, "home": HOME, "work": WORKS, "search_box": box_of(),
                "building": self.building, "no_batch": None if self.building else NONE, "merged": self.merged,
                "upcoming": self.upcoming, "prioritized": self.prioritized, "completed": self.completed,
                "links": self.links}

    def link(self, artifact, shown):
        """The HTML link for `artifact`, read as `shown`, noted."""
        self.links.append({"for": artifact.name, "opens": artifact.name, "kind": artifact.kind,
                           "title": artifact.shown})
        return anchor(artifact.name, shown)


def titled_link(work, artifact):
    """The HTML of the name of an artifact, a link, beside its title."""
    return work.link(artifact, artifact.name) + (
        " " + html.escape(artifact.shown) if artifact.shown != artifact.name else "")


def row(work, name, item):
    cells = (whole(work.link(item, name)), whole(html.escape(item.shown), False),
             '<span class="status">%s</span>' % html.escape(item.status or "")) if item else (
                 whole(html.escape(name)), "no item of this name can be read", "")
    return "<tr>%s</tr>" % "".join("<td>%s</td>" % cell for cell in cells)


def being_built(work, shop, batch):
    """The HTML of a batch being built, its status beside it, over a table of the items of its tasks."""
    _, body = split(batch.text)
    found = [(name, shop.readable(name)) for name in spec_page_batch.names(body)]
    items = [(name, item if item and item.kind == "item" else None) for name, item in found]
    work.building.append({"name": batch.name, "status": batch.status, "items": [
        {"name": name, "title": item and item.shown, "status": item and item.status} for name, item in items]})
    head = '<h3>%s <span class="status">%s</span></h3>' % (titled_link(work, batch), html.escape(batch.status or ""))
    table = '<table>\n<tr><th>item</th><th>title</th><th>status</th></tr>\n%s\n</table>' % (
        "\n".join(row(work, *each) for each in items)) if items else "<p>It holds no item.</p>"
    return "%s\n%s" % (head, table)


def merged_last(work, shop, batches):
    """The HTML of the batches merged last, the newest first, each a link with its merge date."""
    out = []
    for batch, day in spec_batch_merges.last(shop, batches, LAST):
        work.merged.append({"name": batch.name, "merge_date": day})
        out.append(titled_link(work, batch) + (' <span class="date">merged on %s</span>' % day if day else ""))
    return section("<h2>Merged last</h2>", "shown", out, "No batch is merged yet.")


def opened(root, names=None):
    """The work page of the shop of `root`; `names`, its `reading` kept from one page to the next (spec_page_html)."""
    shop = names.shop() if names else Shop(root)
    work = Work("The work of %s" % titled(shop))
    batches = artifacts(shop, "batch", shop.layout.batches)
    left = "\n".join([spec_page_board.prioritized(work, shop), spec_page_upcoming.upcoming(work, shop)])
    shown = [being_built(work, shop, batch) for batch in batches if batch.status not in ENDED]
    middle = "\n".join(["<h2>Being built</h2>", *(shown or ['<p class="none">There is %s.</p>' % NONE])])
    right = "\n".join([spec_page_board.completed(work, shop, batches), merged_last(work, shop, batches)])
    main = '<div class="board">\n%s\n</div>' % "\n".join(
        '<section class="column">\n%s\n</section>' % column for column in (left, middle, right))
    work.html = shell(work.title, '<header><p class="kind">work page</p><h1>%s</h1></header>\n<main>\n%s\n</main>' % (
        html.escape(work.title), main), shop=shop)
    return work
