"""The shop of pages_testing with what its front page is to show (i1555), for pages_handlers_front and
tests/scripts/test_spec_page_front.py: `write(root, product=True)` writes it, with a product of two actors and three
jobs or with no product, a second live capability and a retired one, and epics, batches and items of several statuses.
`PRODUCT`, `STATEMENTS`, `SERVING`, `CAPABILITIES` and `IN_FLIGHT` say what the front page is to give of it."""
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


def _capability(lay, name, fields, behaviour=""):
    P._file(lay.capability(name), "capability", name,
            (("title", name.capitalize()), ("language", "codified-2"), *fields),
            "# %s\n\n## Purpose\nWhat the %s does.\n\n## Behaviour\n%s" % (name.capitalize(), name, behaviour))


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
