"""Handlers of the old numbers' scenarios of features/pages.feature (i1577, i1578): the shop of pages_testing with the
item `i4`, whose notes hold the note of its renumbering, or two where one shaping note precedes another, and `work open
<artifact name> --json` run for the item or, where the Then is of a link back, for the requirement that has each number
now. Beside what is not there, each Then checks what stays: the link for the number right of the arrow, and the link back
from it."""
import json
import sys

import pages_testing as P
from plumbing import layout

W = sys.modules["shop_work_queue_world"]
local = W.local

RENUMBERED = {"kitchen#r2": "kitchen#r3", "kitchen#r5": "kitchen#r4"}       # {the old number: the requirement's now}
NOTE = "renumbered by work batch start: kitchen#g2 -> kitchen#g3, %s" % ", ".join(
    "%s -> %s" % pair for pair in RENUMBERED.items())
# renumbered twice: kitchen#r3, right of an arrow in the first note, is left of one in the later note
TWICE = ("renumbered by work batch start: kitchen#r5 -> kitchen#r3, kitchen#r1 -> kitchen#r2\nReturned once.\n"
         "renumbered by work batch start: kitchen#r3 -> kitchen#r4")
NOW = ["kitchen#r2", "kitchen#r4"]      # the numbers TWICE leaves the item's requirements


def scenario(step):
    return " / ".join(W.scenario_texts(step))


def mine(step):
    return (sys.modules["vocab"].vocab4.requested.capability(step.request.node) == "pages"
            and "an old number o1" in scenario(step))


def noted(step):
    """(the notes of the item's renumbering, the numbers its requirements have now) of the scenario."""
    return (TWICE, NOW) if " precedes the shaping note " in scenario(step) else (NOTE, [*RENUMBERED.values()])


@local("WhenRuns")
def when_opened(step):
    if not mine(step):
        return False
    P.write(step.repo)
    backlog = layout.located(step.repo).backlog
    (backlog / "i4.md").write_text((backlog / "b3.md").read_text().replace("/b3\n", "/i4\n").replace(
        "Noted early.", "Noted early, from quote-5.\n%s" % noted(step)[0]))
    W.init(step.repo)
    names = [*RENUMBERED, *RENUMBERED.values()] if " the link back " in scenario(step) else ["i4"]
    step.context["renumbered"] = [(name, step.run("work", "open", name, "--json")) for name in names]
    return None


@local("ThenPrintsNot")
def then_returns_none_for_the_old_number(step):
    """No link for an old number on the item's page, or no link back for the item on the page of the requirement that has
    the old number now."""
    if not mine(step):
        return False
    notes, now = noted(step)
    for name, done in step.context["renumbered"]:
        assert done.gave("returned"), (step.text, name, done.stderr)
        page = json.loads(done.stdout)["content"]
        if " the link back " in step.text:
            named = "i4" in [link["for"] for link in page["links_back"]]
            assert named == (name in now), (step.text, name, page["links_back"])
        else:
            assert " the link " in step.text and notes in page["text"], (step.text, page)
            links = [link["for"] for link in page["links"]]
            assert links == ["quote-5", *now], (step.text, name, page["links"])
    return None
