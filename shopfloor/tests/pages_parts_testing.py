"""The shop of pages_testing with a text of each kind too long for one answer, and with more quotes, handoffs and records
than one answer lists (i1865, `write`), for pages_handlers_parts and tests/scripts/test_spec_page_show.py: `LONG` says
the file of each long text by its artifact name, `VIEWED` those shown by a view, `SHORT` the file of one of each kind that fits, `SEARCHES` what each
artifact listing gives of a search phrase and `LISTINGS` how many entries each has. `parted` reads an answer given in
parts: the part, and the number of the next one or None."""
import re

import pages_testing as P
from plumbing import layout

LIMIT = 30000       # the vocabulary's answer limit
MANY = 700          # the quotes, the handoffs and the records written beside the others
LINES = "".join("Line %d of a long text, which goes on.\n" % n for n in range(2000))
ONE_LINE = "word " * 13000 + "\n"
NOTICE = re.compile(r"\n\[part (\d+) of (\d+)\. The next part: (shop work .+ --part (\d+))\]\n\Z")

# {an artifact name: its file, from the layout}
LONG = {"epic-16": lambda lay: lay.epics / "16.md", "batch-14": lambda lay: lay.batches / "14" / "plan.md",
        "batch-14/review-1": lambda lay: lay.batches / "14" / "review-1.md",
        "handoff-18": lambda lay: lay.handoffs / "18.md",
        "2026-12-13-a-long-record": lambda lay: lay.records / "2026-12-13-a-long-record.md",
        "2026-12-13-batch-14": lambda lay: lay.records / "measurements" / "2026-12-13-batch-14.md"}
VIEWED = ("i11", "quote-15")    # shown by a view of their own, not as their file is
SHORT = {"epic-6": lambda lay: lay.epics / "6.md", "batch-4": lambda lay: lay.batches / "4" / "plan.md",
         "batch-4/review-1": lambda lay: lay.batches / "4" / "review-1.md",
         "handoff-8": lambda lay: lay.handoffs / "8.md",
         "2026-12-14-a-record": lambda lay: lay.records / "2026-12-14-a-record.md",
         "record/%s/2026-12-14-a-record" % P.CONTEXT: lambda lay: lay.records / "2026-12-14-a-record.md",
         "2026-12-14-a-design": lambda lay: lay.records / "2026-12-14-a-design" / "design.md",
         "2026-12-14-batch-4": lambda lay: lay.records / "measurements" / "2026-12-14-batch-4.md",
         "measurement/%s/2026-12-14-batch-4" % P.CONTEXT:
             lambda lay: lay.records / "measurements" / "2026-12-14-batch-4.md"}
# {an artifact listing: {a search phrase: (the entries it gives, some it leaves out)}}
SEARCHES = {"quotes": {"open QUIETLY": (["quote-5"], ["quote-15", "quote-1000"])},
            "handoffs": {"drawer next": (["handoff-8"], ["handoff-18", "handoff-1000"])},
            "records": {"weighed spoons": (["2026-12-14-a-record"], ["2026-12-14-a-design", "2026-12-13-record-1000"])}}
LISTINGS = {"quotes": MANY + 2, "handoffs": MANY + 2, "records": MANY + 5}


def write(root):
    P.write(root)
    lay = layout.default(root)
    file, idea = P._file, (("status", "idea"), ("provenance", "own"), ("value", ""), ("urgency", ""), ("size", ""),
                           ("depends_on", "[]"))
    file(lay.backlog / "i11.md", "item", "i11", idea, "# A long item\n\n## Notes\n\n" + LINES)
    file(LONG["epic-16"](lay), "epic", "epic-16", (("status", "started"), ("quotes", "[]"), ("items", "[]")),
         "# A long epic\n\n## Goal\n\n" + LINES)
    file(LONG["batch-14"](lay), "batch", "batch-14",
         (("status", "merged"), ("base", "main"), ("forked_from", "0a" * 20), ("branch", "batch-14"), ("pull_request", "")),
         "# batch-14\n\n## Tasks\n\n| task | item | status | branch |\n|---|---|---|---|\n"
         "| t1 | b3 | done | batch-14-b3 |\n\n## Plan\n\n" + LINES)
    file(LONG["batch-14/review-1"](lay), "review", "batch-14/review-1", (("batch", "batch-14"), ("result", "clean")),
         "# batch-14 review 1\n\n" + ONE_LINE)
    for n in (18, *range(1000, 1000 + MANY)):
        file(lay.handoffs / ("%d.md" % n), "handoff", "handoff-%d" % n, (("status", "taken"), ("date", "2026-12-11")),
             "# handoff-%d\n\n## Summary\n\nThe cupboard is painted, as was said.\n%s" % (n, LINES if n == 18 else ""))
    for n in (15, *range(1000, 1000 + MANY)):
        file(lay.quotes / ("%d.md" % n), "quote", "quote-%d" % n,
             (("session", "s1"), ("message", "m1"), ("date", "2026-12-11")),
             "# quote-%d\n\n> paint the cupboard, and be done by noon\n\n## Messages\n\n### the person, "
             "2026-12-11T10:00:00+00:00, m1, cited\n\n```text\n%s```\n" % (
                 n, "paint the cupboard, and be done by noon\n" + (LINES if n == 15 else "")))
    for name, title, body in (("2026-12-14-a-record", "What the kitchen holds", "The spoons were weighed.\n"),
                              ("2026-12-13-a-long-record", "A long record", LINES),
                              *(("2026-12-13-record-%d" % n, "The cupboard, again", "Painted.\n")
                                for n in range(1000, 1000 + MANY))):
        file(lay.records / (name + ".md"), "record", name, (("date", name[:10]),), "# %s\n\n%s" % (title, body))
    file(SHORT["2026-12-14-a-design"](lay), "record", "2026-12-14-a-design", (("date", "2026-12-14"),),
         "# A design\n\nOf a drawer.\n")
    for name, body in (("2026-12-14-batch-4", "Built in an hour.\n"), ("2026-12-13-batch-14", ONE_LINE)):
        file(lay.records / "measurements" / (name + ".md"), "measurement", name, (("date", name[:10]),),
             "# Measurement of %s\n\n%s" % (name[11:], body))
    (lay.records / "README.md").write_text("# Records\n\nThe spoons weighed, and all the rest.\n")


def parted(stdout):
    """(the part, the number of the next part or None, how many there are or None) of an answer."""
    notice = NOTICE.search(stdout)
    if not notice:
        return stdout, None, None
    assert int(notice[4]) == int(notice[1]) + 1 and len(stdout) <= LIMIT, notice[0]
    return stdout[:notice.start()], int(notice[4]), int(notice[2])


def names(stdout):
    """The artifact names of the listing entries of an answer."""
    return [line.split()[0] for line in parted(stdout)[0].splitlines()]
