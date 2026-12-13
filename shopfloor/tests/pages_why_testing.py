"""The shop of pages_testing where a requirement has every reason to be there (i1576), for pages_handlers_why and
tests/scripts/test_spec_page_why.py: `write(root)` writes it. `JOBS`, `QUOTES`, `DECISIONS` and `REVIEWS` say what the
page of `REQUIREMENT` is to give, in its order: the jobs its group serves with their job statements, the quotes and the
design-decisions its item cites with their titles, and the reviews of the merged batch that built it. Beside each the
shop holds one more that is no reason for that requirement: `OTHERS`, a job that the group of `OTHER` serves, a quote
and a design-decision the item does not cite, and a review of a batch that was abandoned."""
import pages_testing as P
from plumbing import layout

REQUIREMENT, OTHER = "kitchen#r2", "kitchen#r4"
WASHED = {"wash-up": "When the meal is over, the cook wants clean spoons."}
JOBS = {**P.JOBS, "set-table": "When guests come, the cook wants a spoon for each <guest>."}
QUOTES = {"quote-5": "the drawer should open quietly", "quote-9": "give me <the> spoon"}       # in its notes, its lines
DECISIONS = {"design-decision/drawers-are-oiled": "0009. Drawers are oiled"}
REVIEWS = ["batch-4/review-1", "batch-4/review-2", "batch-4/review-10"]
OTHERS = ["wash-up", "quote-10", "design-decision/drawers-are-square", "batch-5/review-1"]


def edit(path, old, new):
    text = path.read_text()
    assert old in text, (path, old)
    path.write_text(text.replace(old, new, 1))


def write(root):
    """The shop written in the context folder `root`."""
    P.write(root)
    lay = layout.default(root)
    item = lay.backlog / "i1.md"
    edit(item, "said so in quote-5.", "said so in quote-5, and quote-5 again, as decision 0009 has it.")
    edit(item, "### kitchen\n", "### kitchen\n\nSaid in quote-9.\n")
    item.write_text(item.read_text() + "\n## Answers\n\nNot for quote-10.\n")       # neither its notes nor its lines
    for number, words in (("9", "give me <the> spoon"), ("10", "never mind")):
        P._file(lay.quotes / (number + ".md"), "quote", "quote-" + number, (("date", "2026-12-12"),),
                "# quote-%s\n\n> %s\n" % (number, words))
    P._file(lay.decisions / "0010-drawers-are-square.md", "design-decision", "drawers-are-square",
            (("status", "accepted"),), "# 0010. Drawers are square\n")
    (lay.batches / "5").mkdir()
    (lay.batches / "5" / "plan.md").write_text((lay.batches / "4" / "plan.md").read_text().replace(
        "batch-4", "batch-5").replace("status: merged", "status: abandoned"))
    for batch, number in (("4", "2"), ("4", "10"), ("5", "1")):
        P._file(lay.batches / batch / ("review-%s.md" % number), "review", "batch-%s/review-%s" % (batch, number),
                (("batch", "batch-" + batch), ("result", "clean")), "# batch-%s review %s\n" % (batch, number))
    kitchen = lay.capability("kitchen")
    edit(kitchen, "serves: stir-soup\n", "serves: stir-soup, set-table\n")
    edit(kitchen, "### [g3] A drawer is closed\n", "### [g3] A drawer is closed\nserves: wash-up\n")
    lay.product.write_text(lay.product.read_text() + "".join(
        '\n[jobs."%s"]\nactors = ["the cook"]\nstatement = "%s"\nneeds = []\n' % job
        for job in (("set-table", JOBS["set-table"]), *WASHED.items())))
