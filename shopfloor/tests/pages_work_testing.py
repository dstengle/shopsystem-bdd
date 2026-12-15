"""The shop of pages_front_testing, its batches merged one after another, for pages_handlers_work (i1623): `write(root)`
writes it with the two batches of pages_batch_testing being built beside its own open ones, or, `open` false, with no
batch open, each of its own open batches abandoned. `OPEN` says each batch the work page is to give as being built, with
its status; `RECENT` the batches merged last it links, the newest first, and `EARLIER` those merged before them, which
it does not."""
import pages_batch_testing as B
import pages_front_testing as F
import pages_testing as P
from plumbing import layout

LAST = 3
OWN_OPEN = {"batch-5": "awaiting-merge", "batch-7": "building"}     # pages_front_testing's
OPEN = {**OWN_OPEN, **{name: status for name, (status, _) in B.BATCHES.items()}}
RECENT = [name for name, _, _ in F.RECENT[:LAST]]
EARLIER = [name for name, _, _ in F.RECENT[LAST:]] + F.EARLIER


def items():
    """{each batch being built: the items of its tasks, in order}."""
    return {name: B.BATCHES[name][1] if name in B.BATCHES else [] for name in OPEN}


def nothing_up_next(root):
    """pages_testing's started epic closed, so the work page's Up next (i1624) gives no epic and links none of its
    items: every item it links is then one of a batch being built."""
    path = layout.default(root).epics / "6.md"
    path.write_text(path.read_text().replace("status: started", "status: closed"))


def write(root, open=True, more=None):
    """The shop written in the context folder `root` and committed, its batches merged by then; `more(root)`, where
    given, writes more of it before it is committed."""
    F.write(root)
    if more:
        more(root)
    lay = layout.default(root)
    if open:
        for name, (status, feature, questions) in B.ITEMS.items():
            B.item(root, name, status, feature, questions)
        for name, (status, names) in B.BATCHES.items():
            B.batch(root, name, status, names)
    else:
        for name in OWN_OPEN:
            P._file(lay.batches / name.partition("-")[2] / "plan.md", "batch", name,
                    (("status", "abandoned"), ("base", "main")), "# %s\n" % name)
    F.merges(root)
