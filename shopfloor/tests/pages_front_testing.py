"""The shop of pages_testing with what its front page is to show (i1555), for pages_handlers_front and
tests/scripts/test_spec_page_front.py: `write(root, product=True)` writes it, with a product of two actors and three
jobs or with no product, a second live capability and a retired one, and epics, batches and items of several statuses.
`PRODUCT`, `STATEMENTS`, `SERVING`, `CAPABILITIES` and `IN_FLIGHT` say what the front page is to give of it.
`merges(root)` then commits it and merges more batches, each on its day (i1573): `RECENT` says which of them the front
page gives, and `EARLIER` which it does not."""
import os
import subprocess

import pages_testing as P
from plumbing import layout

PRODUCT = {"id": P.CONTEXT.rpartition("/")[0], "purpose": "A meal on <time>.", "actors": ["the cook", "the guest"]}
# {a job of the product: its job statement}; no capability serves the last, and a capability serves one it lacks
STATEMENTS = {**P.JOBS, "keep-food": "When the food is bought, the cook wants it kept, so they can cook it later.",
              "pay-bill": "When the meal is over, the guest wants the bill, so they can leave."}
SERVING = {"stir-soup": ["kitchen", "pantry"], "keep-food": ["pantry"], "pay-bill": []}
# {a live capability: (the number of its requirements, how many of them are not built)}
CAPABILITIES = {"kitchen": (3, 1), "pantry": (2, 2), "porch": (0, 0)}
RETIRED = "cellar"
# {a kind: the artifacts the front page links}, and one of each other status, which it does not
IN_FLIGHT = {"epic": ["epic-6", "epic-12"], "batch": ["batch-5", "batch-7"], "item": ["i8", "i10"]}
RESTING = ["epic-2", "epic-3", "batch-4", "batch-6", "i1", "b3", "i2", "i9"]
# the batches `merges` merges after batch-4, in that order, which is not their numbers': (its number, when it was merged,
# {an item: the status of its task}); five come after batch-12, and i11 was parked in batch-9 before batch-11 has it
MERGES = [(12, "2026-02-02T09:00:00Z", {"i17": "done"}), (9, "2026-02-03T09:00:00Z", {"i18": "done", "i11": "pending"}),
          (8, "2026-02-04T09:00:00Z", {"i16": "done"}), (13, "2026-02-05T09:00:00Z", {"i15": "done"}),
          (10, "2026-02-05T17:00:00Z", {"i13": "done", "i14": "pending"}),
          (11, "2026-02-06T09:00:00Z", {"i12": "done", "i11": "done"})]
NOT_DELIVERED = {"i14": "shaped", "i16": "withdrawn"}       # the others of their items are
# what the front page gives of them, newest first: (a batch, its merge date, its delivered items)
RECENT = [("batch-11", "2026-02-06", ["i12", "i11"]), ("batch-10", "2026-02-05", ["i13"]),
          ("batch-13", "2026-02-05", ["i15"]), ("batch-8", "2026-02-04", []), ("batch-9", "2026-02-03", ["i18"])]
EARLIER = ["batch-12", "batch-4"]


def title(item):
    return "What %s <brought>" % item


def purpose(capability):
    return "What the %s does." % capability


def _commit(root, when):
    """Everything in `root` committed at the time `when`."""
    for words in (["add", "-A"], ["commit", "-q", "-m", "a change"]):
        subprocess.run(["git", "-c", "user.name=someone", "-c", "user.email=someone@example.com",
                        "-c", "commit.gpgsign=false", *words], cwd=root, check=True, capture_output=True,
                       env={**os.environ, "GIT_COMMITTER_DATE": when, "GIT_AUTHOR_DATE": "2026-01-01T00:00:00Z"})


def merges(root):
    """The shop `write` wrote in `root` committed in a git repository, its batch-4 merged by then, and then MERGES, each
    batch merged by a commit of its own; a commit after them changes a plan whose batch stays merged."""
    if subprocess.run(["git", "rev-parse"], cwd=root, capture_output=True).returncode:
        subprocess.run(["git", "init", "-q", "-b", "main"], cwd=root, check=True)
    lay = layout.default(root)
    plans = {}
    for number, _, items in MERGES:
        plans[number] = lay.batches / str(number) / "plan.md"
        P._file(plans[number], "batch", "batch-%d" % number, (
            ("status", "awaiting-merge"), ("base", "main"), ("forked_from", "0a" * 20), ("branch", "batch-%d" % number)),
                "# batch-%d\n\n## Tasks\n\n| task | item | status | branch |\n|---|---|---|---|\n%s\n## Plan\n\nOne.\n" % (
                    number, "".join("| t%d | %s | %s | batch-%d-%s |\n" % (at, item, status, number, item)
                                    for at, (item, status) in enumerate(items.items(), 1))))
        for item in items:
            P._file(lay.backlog / (item + ".md"), "item", item,
                    (("status", NOT_DELIVERED.get(item, "delivered")),), "# %s\n" % title(item))
    _commit(root, "2026-02-01T09:00:00Z")
    for number, when, _ in MERGES:
        plans[number].write_text(plans[number].read_text().replace("status: awaiting-merge", "status: merged"))
        _commit(root, when)
    plans[9].write_text(plans[9].read_text() + "\nSaid later.\n")
    _commit(root, "2026-02-07T09:00:00Z")


def _capability(lay, name, fields, behaviour=""):
    P._file(lay.capability(name), "capability", name,
            (("title", name.capitalize()), ("language", "codified-2"), *fields),
            "# %s\n\n## Purpose\n%s\n\n## Behaviour\n%s" % (name.capitalize(), purpose(name), behaviour))


def write(root, product=True):
    """The shop written in the context folder `root`, with its product or, with `product` false, none."""
    P.write(root)
    lay = layout.default(root)
    _capability(lay, "pantry", (("retired", "[]"), ("unbuilt", "[r1, r2]")),
                "### [g1] Food is kept\nserves: job/%s/keep-food, stir-soup\n- [r1] When the cook keeps the food, the "
                "pantry service shall keep the food.\n\n### [g2] Food is found\nserves: keep-food, sweep-floor\n- [r2] "
                "When the cook finds the food, the pantry service shall return the food.\n" % PRODUCT["id"])
    _capability(lay, "porch", (("retired", "[]"), ("unbuilt", "[]")))
    _capability(lay, RETIRED, (("status", "retired"), ("retired", "[g1, r1]"), ("unbuilt", "[]")))
    for number, status in ((2, "draft"), (3, "closed"), (12, "started")):
        P._file(lay.epics / ("%d.md" % number), "epic", "epic-%d" % number,
                (("status", status), ("quotes", "[quote-5]"), ("items", "[]")),
                "# The %s <epic>\n\n## Goal\n\nA goal.\n" % status)
    for number, status in ((5, "awaiting-merge"), (6, "abandoned"), (7, "building")):
        P._file(lay.batches / str(number) / "plan.md", "batch", "batch-%d" % number,
                (("status", status), ("base", "main")), "# batch-%d\n" % number)
    for number, status in ((8, "ready"), (9, "shaped"), (10, "ready")):
        P._file(lay.backlog / ("i%d.md" % number), "item", "i%d" % number, (("status", status),),
                "# An item that is %s & waits\n" % status)
    if product:
        lay.product.write_text('id = "%s"\npurpose = "%s"\nactors = ["the cook", "the guest"]\n' % (
            PRODUCT["id"], PRODUCT["purpose"]) + "".join(
                '\n[jobs."%s"]\nactors = ["the cook"]\nstatement = "%s"\nneeds = []\n' % job
                for job in STATEMENTS.items()))
    else:
        lay.product.unlink()
