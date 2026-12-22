"""Handlers of the scenario of features/pages.feature on an item's notes (i1731, r90): the shop of pages_testing with the
item `i1` given several shaping notes, one line each under its `## Notes`, and `shop work open i1 --json` run. Its page
has a note entry for each shaping note, in the order they are written, and the front end shows a paragraph for each."""
import json
import sys

import front_end_testing
import pages_testing as P
from plumbing import layout

W = sys.modules["shop_work_queue_world"]
local = W.local
NOTES = ["It squeaked on Tuesday. The person said so in quote-5.", "Oiled on Wednesday, it squeaked no more.",
         "Rating: medium value; small.", "Moved to the left of the stove, out of the way."]


def mine(step):
    return (sys.modules["vocab"].vocab4.requested.capability(step.request.node) == "pages"
            and " a note entry " in " / ".join(W.scenario_texts(step)))


@local("WhenRuns")
def when_opened(step):
    if not mine(step):
        return False
    P.write(step.repo)
    item = layout.default(step.repo).backlog / "i1.md"
    item.write_text(item.read_text().replace(NOTES[0] + "\n", "\n".join(NOTES) + "\n", 1))
    W.init(step.repo)
    step.context["notes"] = step.run("work", "open", "i1", "--json")
    return None


def page(step):
    done = step.context["notes"]
    assert done.gave("returned"), (step.text, done.stderr)
    return json.loads(done.stdout)["content"]


@local("ThenPrints")
def then_returns(step):
    """`returns the page p1`: the page of the item opened."""
    if not mine(step):
        return False
    assert page(step)["opens"] == "i1", step.text
    return None


@local("ThenDoes")
@local("ThenDoesNot")
def then_entries(step):
    """The page has a note entry for each shaping note of the item, apart from the others and in their order: the
    first precedes every other and none precedes itself; the page the front end draws shows each as a paragraph of its
    own, in that order."""
    if not mine(step):
        return False
    entries = page(step)["notes"]
    assert [entry["text"] for entry in entries] == NOTES, (step.text, entries)
    if "drawn" not in step.context:
        with front_end_testing.served(step.repo) as address:
            step.context["drawn"] = front_end_testing.drawn(address + "/i1")["paragraphs"]
    shown = step.context["drawn"]
    assert [said for said in shown if any(note in said for note in NOTES)] == NOTES, (step.text, shown)
    return None
