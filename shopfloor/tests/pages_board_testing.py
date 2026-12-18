"""The shop of pages_work_testing with items ready and shaped rated so that the backlog's rank order is not their numbers'
(i1728, `write`), and what the work page's prioritized work and work completed are to give of it: `PRIORITIZED`, the
items ready then shaped, each status's in rank order (the rated by score, then the unrated by number), and `COMPLETED`,
each item delivered by a merged batch, newest first, with the batch that delivered it and the day of its merge commit:
pages_front_testing's, i11 with batch-11, which delivered it after batch-9 parked it, and i1 with batch-4, merged in the
shop's first commit. `quiet(root)` leaves the shop no item ready or shaped and none delivered by a merged batch, for the
work page's other scenarios (pages_handlers_work), whose Thens are of the batches and their items alone."""
import pages_batch_testing as B
import pages_front_testing as F
import pages_testing as P
from plumbing import layout

# {an item: (its status, its value, its urgency, its size)}; i8, i10 (ready) and i9, i14 (shaped) are F's, unrated
RATED = {"i50": ("ready", "low-value", "low-urgency", "large"), "i51": ("ready", "high-value", "high-urgency", "small"),
         "i52": ("shaped", "medium-value", "medium-urgency", "medium"),
         "i53": ("shaped", "high-value", "medium-urgency", "small")}
PRIORITIZED = [("i51", "ready"), ("i50", "ready"), ("i8", "ready"), ("i10", "ready"),
               ("i53", "shaped"), ("i52", "shaped"), ("i9", "shaped"), ("i14", "shaped")]
COMPLETED = [(item, batch, day) for batch, day, items in F.RECENT for item in items] + [
    ("i17", "batch-12", "2026-02-02"), ("i1", "batch-4", "2026-02-01")]


def title(name):
    return "A rated item %s <to do>" % name


def write(root):
    """The rated items written in the context folder `root`."""
    for name, (status, *rating) in RATED.items():
        P._file(layout.default(root).backlog / ("%s.md" % name), "item", name, (
            ("status", status), ("provenance", "own"), *zip(("value", "urgency", "size"), rating)), "# %s\n" % title(name))


def quiet(root):
    """Each item ready, shaped or delivered that no batch being built holds set `idea`, left for the caller to commit."""
    for path in layout.default(root).backlog.glob("*.md"):
        text = path.read_text()
        if path.stem not in B.ITEMS:
            for status in ("ready", "shaped", "delivered"):
                text = text.replace("\nstatus: %s\n" % status, "\nstatus: idea\n")
        path.write_text(text)
