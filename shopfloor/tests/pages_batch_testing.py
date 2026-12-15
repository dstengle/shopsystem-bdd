"""The shop of pages_testing with two batches whose items are of several statuses, for pages_handlers_batch (i1625):
`write(root)` writes it. `BATCHES` says each batch with its status and its items, in the order of its tasks, `WAITING` the
one of them where an item waits on the person; `ITEMS` each item with its status, the product feature it moves forward
(or None) and the questions on it, `OUTSIDE` an item no batch holds whose question is on no item of a batch."""
import pages_testing as P
from plumbing import layout

ITEMS = {"i40": ("in-batch", "see-the-current-batch", []),
         "i41": ("needs-input", None, ["Should the lid stay on <while> it simmers?", "Is a ladle of 2 & more enough?"]),
         "i42": ("delivered", "stir-soup", []),
         "i44": ("in-batch", "stir-soup", []),
         "i45": ("delivered", None, [])}
OUTSIDE = {"i43": ("needs-input", None, ["Which pot is the big one?"])}
BATCHES = {"batch-14": ("building", ["i40", "i41", "i42"]), "batch-15": ("awaiting-merge", ["i44", "i45"])}
WAITING = "batch-14"


def title(name):
    return "What <%s> does & more" % name


def item(root, name, status, feature, questions):
    fields = (("status", status),) + ((("feature", feature),) if feature else ())
    asked = "\n## Question\n\n%s\n" % "\n".join("- " + q for q in questions) if questions else ""
    P._file(layout.default(root).backlog / ("%s.md" % name), "item", name, fields,
            "# %s\n\n## Notes\n\nFor the soup.\n%s" % (title(name), asked))


def batch(root, name, status, names):
    rows = "".join("| t%d | %s | running | %s-%s |\n" % (k, n, name, n) for k, n in enumerate(names, 1))
    P._file(layout.default(root).batches / name.partition("-")[2] / "plan.md", "batch", name,
            (("status", status), ("base", "main"), ("forked_from", "0b" * 20), ("branch", name), ("pull_request", "")),
            "# %s\n\n## Tasks\n\n| task | item | status | branch |\n|---|---|---|---|\n%s\n## Plan\n\nSoup.\n" % (
                name, rows))


def write(root):
    """The shop written in the context folder `root`."""
    P.write(root)
    for name, (status, feature, questions) in {**ITEMS, **OUTSIDE}.items():
        item(root, name, status, feature, questions)
    for name, (status, names) in BATCHES.items():
        batch(root, name, status, names)
