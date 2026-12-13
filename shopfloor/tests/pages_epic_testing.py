"""The shop of pages_testing with an epic that holds items of every status, for pages_handlers_epic and
tests/scripts/test_spec_page_epic.py (i1575): `write(root)` writes it, `ITEMS` says each item of the epic `EPIC`, in the
order its file holds them, with its status, `OUTSIDE` an item the epic does not hold, and `LEFT`, `DELIVERED` and
`DROPPED` the items of the epic as its page is to give them, one after the other."""
import pages_testing as P
from plumbing import layout

EPIC = "epic-12"
ITEMS = {"i20": "withdrawn", "i21": "delivered", "i22": "idea", "i23": "refused", "i24": "in-batch", "i25": "delivered",
         "i26": "shaped", "i27": "ready", "i28": "needs-input", "i29": "delivered"}
OUTSIDE = "i30"
LEFT, DELIVERED, DROPPED = ["i22", "i24", "i26", "i27", "i28"], ["i21", "i25", "i29"], ["i20", "i23"]


def title(name):
    return "What <%s> does & more" % name


def epic(root, names):
    """The epic written, holding the items `names`."""
    P._file(layout.default(root).epics / "12.md", "epic", EPIC,
            (("status", "started"), ("quotes", "[quote-5]"), ("items", "[%s]" % ", ".join(names))),
            "# The soup is served\n\n## Goal\n\nEvery guest has soup.\n")


def item(root, name, status):
    P._file(layout.default(root).backlog / ("%s.md" % name), "item", name, (("status", status),), "# %s\n" % title(name))


def write(root):
    """The shop written in the context folder `root`."""
    P.write(root)
    for name, status in {**ITEMS, OUTSIDE: "ready"}.items():
        item(root, name, status)
    epic(root, ITEMS)
