"""The shop of pages_testing with artifacts of several kinds that come more or less near to one search phrase (i1867,
`write`), for pages_handlers_shop_listing and tests/scripts/test_spec_page_shop_listing.py: `FOUND` says what the shop
listing gives of the phrase `PHRASE`, in order, `LEFT` words of those artifacts no passage gives, and `read` reads the
lines of an answer."""
from collections import namedtuple

import pages_testing as P
from plumbing import layout

Found = namedtuple("Found", "name kind title closeness passage")       # passage: "" where the listing gives none
PHRASE = "kettle"
FAR = " ".join("w%d" % n for n in range(40))        # words enough to stand between two passages

# in the order of the listing, which is neither that of their kinds nor that of their names
FOUND = [
    Found("design-decision/kettle", "design-decision", "0010. Where water boils", "whole name", ""),
    Found("i21", "item", "Kettle", "whole title", ""),
    Found("2026-12-15-on-water", "record", "Kettle", "whole title", "Weighed: the kettle, full."),
    Found("i22", "item", "The kettle sings", "name and title", ""),
    Found("2026-12-15-kettles", "record", "Kettles, compared", "name and title", ""),
    Found("i20", "item", "Of a stove", "words",
          "…w30 w31 w32 w33 w34 w35 w36 w37 w38 w39 Kettles w0 w1 w2 w3 w4 w5 w6 w7 w8 w9…"),
    Found("epic-9", "epic", "Warm water", "words", "## Goal A kettle for each cook."),
    Found("handoff-9", "handoff", "handoff-9", "words", "## Summary Buy the kettle."),
    Found("2026-12-15-batch-4", "measurement", "Measurement of batch-4", "words", "One kettle boiled."),
]
LEFT = ["the kettle again", "Boil it."]     # the second place of the word in i20; what an artifact without a passage says


def write(root):
    P.write(root)
    lay, file = layout.default(root), P._file
    idea = (("status", "idea"), ("provenance", "own"), ("value", ""), ("urgency", ""), ("size", ""), ("depends_on", "[]"))
    for name, title, notes in (("i20", "Of a stove", "%s Kettles %s the kettle again" % (FAR, FAR)),
                               ("i21", "Kettle", "Boil it."), ("i22", "The kettle sings", "Boil it.")):
        file(lay.backlog / (name + ".md"), "item", name, idea, "# %s\n\n## Notes\n\n%s\n" % (title, notes))
    file(lay.decisions / "0010-kettle.md", "design-decision", "kettle", (("status", "accepted"), ("tier", "judgement")),
         "# 0010. Where water boils\n\n## Decision\n\nBoil it.\n")
    file(lay.epics / "9.md", "epic", "epic-9", (("status", "started"), ("quotes", "[]"), ("items", "[]")),
         "# Warm water\n\n## Goal\n\nA kettle for each cook.\n")
    file(lay.handoffs / "9.md", "handoff", "handoff-9", (("status", "open"), ("date", "2026-12-15")),
         "# handoff-9\n\n## Summary\n\nBuy the kettle.\n")
    for name, title, said in (("2026-12-15-on-water", "Kettle", "Weighed: the kettle, full."),
                              ("2026-12-15-kettles", "Kettles, compared", "Boil it.")):
        file(lay.records / (name + ".md"), "record", name, (("date", "2026-12-15"),), "# %s\n\n%s\n" % (title, said))
    file(lay.records / "measurements" / "2026-12-15-batch-4.md", "measurement", "2026-12-15-batch-4",
         (("date", "2026-12-15"),), "# Measurement of batch-4\n\nOne kettle boiled.\n")


def read(stdout):
    """[(the artifact name, the artifact kind, the artifact title, the matched passage or "")] of an answer's lines."""
    out = []
    for line in stdout.splitlines():
        entry, _, passage = line.partition("  |  ")
        out.append((*entry.split("  ", 2), passage))
    return out
