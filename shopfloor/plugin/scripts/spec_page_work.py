"""The work page of the shop (capability pages, i1623), the page of no one artifact, three columns of cards (i1728,
decision 0224): on the left the prioritized work and the Up next (spec_page_board, spec_page_upcoming); in the middle
each batch being built, one whose status is neither merged nor abandoned, a link beside its status, over each item of its
tasks a link with its title and its status; or, with none, the words `no batch being built` (`NONE`); on the right the
work completed (spec_page_board) and a link for each of the batches merged last, with its merge date where a commit holds
its merge.
What it shows is gathered by spec_page_work_data (i1843), whose lists `--json` gives too; here it is drawn.
It is made from the files when it is asked for, as every page is, and changes nothing. `ADDRESS` is its path on the
server (spec_page_server), the query `WORK` of the front page's."""
import html
from dataclasses import dataclass, field

import spec_page_board
import spec_page_upcoming
import spec_page_work_data
from spec_page_front import section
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

NONE = "no batch being built"
ADDRESS = WORK_ADDRESS


@dataclass
class Work:
    title: str
    data: dict      # each list of the page (spec_page_work_data)
    links: list = field(default_factory=list)
    html: str = ""

    def as_dict(self):
        return {"kind": "work page", "title": self.title, "home": HOME, "work": WORKS, "search_box": box_of(),
                "no_batch": None if self.data["building"] else NONE, **self.data, "links": self.links}

    def link(self, artifact, shown):
        """The HTML link for `artifact`, read as `shown`, noted."""
        self.links.append({"for": artifact.name, "opens": artifact.name, "kind": artifact.kind,
                           "title": artifact.shown})
        return anchor(artifact.name, shown)


def titled_link(work, artifact):
    """The HTML of the name of an artifact, a link, beside its title."""
    return work.link(artifact, artifact.name) + (
        " " + html.escape(artifact.shown) if artifact.shown != artifact.name else "")


def row(work, shop, item):
    name = item["name"]
    cells = (whole(html.escape(name)), "no item of this name can be read", "") if item["title"] is None else (
        whole(work.link(shop.readable(name), name)), whole(html.escape(item["title"]), False),
        '<span class="status">%s</span>' % html.escape(item["status"] or ""))
    return "<tr>%s</tr>" % "".join("<td>%s</td>" % cell for cell in cells)


def being_built(work, shop, batch):
    """The HTML of a batch being built, its status beside it, over a table of the items of its tasks."""
    head = '<h3>%s <span class="status">%s</span></h3>' % (
        titled_link(work, shop.readable(batch["name"])), html.escape(batch["status"] or ""))
    table = '<table>\n<tr><th>item</th><th>title</th><th>status</th></tr>\n%s\n</table>' % (
        "\n".join(row(work, shop, item) for item in batch["items"])) if batch["items"] else "<p>It holds no item.</p>"
    return "%s\n%s" % (head, table)


def merged_last(work, shop):
    """The HTML of the batches merged last, the newest first, each a link with its merge date."""
    out = [titled_link(work, shop.readable(batch["name"])) + (
        ' <span class="date">merged on %s</span>' % batch["merge_date"] if batch["merge_date"] else "")
           for batch in work.data["merged"]]
    return section("<h2>Merged last</h2>", "shown", out, "No batch is merged yet.")


def opened(root, names=None):
    """The work page of the shop of `root`; `names`, its `reading` kept from one page to the next (spec_page_html)."""
    shop = names.shop() if names else Shop(root)
    work = Work("The work of %s" % titled(shop), spec_page_work_data.gathered(shop))
    left = "\n".join([spec_page_board.prioritized(work, shop), spec_page_upcoming.upcoming(work, shop)])
    shown = [being_built(work, shop, batch) for batch in work.data["building"]]
    middle = "\n".join(["<h2>Being built</h2>", *(shown or ['<p class="none">There is %s.</p>' % NONE])])
    right = "\n".join([spec_page_board.completed(work, shop), merged_last(work, shop)])
    main = '<div class="board">\n%s\n</div>' % "\n".join(
        '<section class="column">\n%s\n</section>' % column for column in (left, middle, right))
    work.html = shell(work.title, '<header><p class="kind">work page</p><h1>%s</h1></header>\n<main>\n%s\n</main>' % (
        html.escape(work.title), main), shop=shop)
    return work
