"""The work page of the shop (capability pages, i1623), the page of no one artifact: `opened(root)` is what
`shop work open --work --json` gives of it, the lists spec_page_work_data gathers (i1843), a link for each artifact they
name that can be read, in their order, and the words `no batch being built` (`NONE`) where there is none.
A browser is answered with the front end (spec_page_app, i1844), which draws the same lists, asked for at an address of
their own, as three columns of cards (decision 0224). It is made from the files when it is asked for, as every page is,
and changes nothing. `ADDRESS` is its path on the server (spec_page_server), the query `WORK` of the front page's."""
from dataclasses import dataclass, field

import spec_page_work_data
from spec_page_shell import HOME, WORK, WORK_ADDRESS, WORKS, box_of  # noqa: F401  (WORK)
from spec_pages import Shop

NONE = "no batch being built"
ADDRESS = WORK_ADDRESS


@dataclass
class Work:
    title: str
    data: dict      # each list of the page (spec_page_work_data)
    links: list = field(default_factory=list)

    def as_dict(self):
        return {"kind": "work page", "title": self.title, "home": HOME, "work": WORKS, "search_box": box_of(),
                "no_batch": None if self.data["building"] else NONE, **self.data, "links": self.links}


def named(data):
    """The name of each artifact the page links, in the order of its lists; an item that cannot be read is none."""
    yield from (item["name"] for item in data["prioritized"])
    for epic in data["upcoming"]:
        yield epic["epic"]
        yield from (item["name"] for item in epic["to_deliver"])
    for batch in data["building"]:
        yield batch["name"]
        yield from (item["name"] for item in batch["items"] if item["title"] is not None)
    for item in data["completed"]:
        yield from (item["name"], item["batch"])
    yield from (batch["name"] for batch in data["merged"])


def link(artifact):
    return {"for": artifact.name, "opens": artifact.name, "kind": artifact.kind, "title": artifact.shown}


def opened(root):
    """The work page of the shop of `root`."""
    shop = Shop(root)
    data = spec_page_work_data.gathered(shop)
    return Work("The work of %s" % data["shop"], data, [link(shop.readable(name)) for name in named(data)])
