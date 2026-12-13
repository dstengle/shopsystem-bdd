"""Handlers of the old numbers' scenarios of features/pages.feature (i1577): the shop of pages_testing with the item `i4`,
whose notes hold the note of its renumbering, and `work open <artifact name> --json` run for the item or, where a Given
says what an old number stands for, for the requirement that has each number now. Beside what is not there, each Then
checks what stays: the link for the number right of the arrow, and the link back from it."""
import json
import sys

import pages_testing as P
from plumbing import layout

W = sys.modules["shop_work_queue_world"]
local = W.local

RENUMBERED = {"kitchen#r2": "kitchen#r3", "kitchen#r5": "kitchen#r4"}       # {the old number: the requirement's now}
NOTE = "renumbered by work batch start: kitchen#g2 -> kitchen#g3, %s" % ", ".join(
    "%s -> %s" % pair for pair in RENUMBERED.items())


def scenario(step):
    return " / ".join(W.scenario_texts(step))


def mine(step):
    return (sys.modules["vocab"].vocab4.requested.capability(step.request.node) == "pages"
            and "an old number o1" in scenario(step))


@local("WhenRuns")
def when_opened(step):
    if not mine(step):
        return False
    P.write(step.repo)
    backlog = layout.located(step.repo).backlog
    (backlog / "i4.md").write_text((backlog / "b3.md").read_text().replace("/b3\n", "/i4\n").replace(
        "Noted early.", "Noted early, from quote-5.\n%s" % NOTE))
    W.init(step.repo)
    names = [*RENUMBERED, *RENUMBERED.values()] if " stands for the artifact name " in scenario(step) else ["i4"]
    step.context["renumbered"] = [(name, step.run("work", "open", name, "--json")) for name in names]
    return None


@local("ThenPrintsNot")
def then_returns_none_for_the_old_number(step):
    """No link for an old number on the item's page, or no link back for the item on the page of the requirement that has
    the old number now."""
    if not mine(step):
        return False
    for name, done in step.context["renumbered"]:
        assert done.gave("returned"), (step.text, name, done.stderr)
        page = json.loads(done.stdout)["content"]
        if " the link back " in step.text:
            named = "i4" in [link["for"] for link in page["links_back"]]
            assert named == (name in RENUMBERED.values()), (step.text, name, page["links_back"])
        else:
            assert " the link " in step.text and NOTE in page["text"], (step.text, page)
            links = [link["for"] for link in page["links"]]
            assert links == ["quote-5", *RENUMBERED.values()], (step.text, name, page["links"])
    return None
