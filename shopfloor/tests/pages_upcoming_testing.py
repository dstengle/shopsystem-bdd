"""The epics of the work page's Up next (i1624, i1687), for pages_handlers_work_upcoming: `write(root)` writes, beside
the shop of pages_work_testing, a started epic and a draft one holding items of several statuses, and items of no epic.
`to_deliver()` says what the page is to give of the started epic: the draft one it does not give at all."""
import pages_batch_testing as B
import pages_testing as P
from plumbing import layout

STARTED, DRAFT = "epic-20", "epic-21"
# {an epic: (its status, {an item it holds: its status})}
EPICS = {STARTED: ("started", {"i50": "ready", "i51": "delivered", "i52": "shaped", "i53": "withdrawn", "i54": "refused",
                               "i55": "in-batch", "i56": "idea"}),
         DRAFT: ("draft", {"i57": "ready"})}
OTHERS = {"i58": "delivered", "i59": "in-batch", "i60": "ready", "i61": "delivered"}
LEFT_OUT = ("delivered", "refused", "withdrawn")
# the started epic of pages_testing's shop: its items still to deliver
BASE = {"epic-6": ["b3"]}


def every():
    """{each item written: its status}."""
    return {**OTHERS, **{name: status for _, held in EPICS.values() for name, status in held.items()}}


def held():
    return EPICS[STARTED][1]


def to_deliver():
    """The items of the started epic still to deliver, in its order."""
    return [n for n, status in held().items() if status not in LEFT_OUT]


def write(root):
    """The epics and the items written in the context folder `root`."""
    lay = layout.default(root)
    for name, status in every().items():
        B.item(root, name, status, [])
    for name, (status, items) in EPICS.items():
        P._file(lay.epics / ("%s.md" % name.partition("-")[2]), "epic", name,
                (("status", status), ("quotes", "[quote-5]"), ("items", "[%s]" % ", ".join(items))),
                "# The <%s> epic\n\n## Goal\n\nA goal.\n" % status)
