"""The things the pages' reads are run over by test_query_requirements (i1865), in the shop of pages_testing: a text shown
by its artifact name and an artifact listing, each short enough to be its own one text part, and a name and a part that
are none. What is given in several parts is pages_parts_testing's."""
import pages_testing
from specification_reading_things import Thing

EPIC = ("---\nid: epic/ex.com/prod/ctx/epic-6\nkind: epic\nstatus: started\nquotes: [quote-5]\nitems: [i1, b3]\n---\n\n"
        "# A kitchen that works\n\n## Goal\n\nEvery drawer opens.\n")
QUOTES = "quote-5  2026-12-12  the drawer should open quietly\n"

THINGS = {
    "text": Thing("text", "epic-6", EPIC, {"text part": ("1", EPIC)}, {"text": "epic-99", "text part": "2"}),
    "artifact listing": Thing("artifact listing", "quotes", QUOTES, {"text part": ("1", QUOTES)},
                              {"artifact listing": "cupboards", "text part": "2"})}


def store(root):
    pages_testing.write(root)
