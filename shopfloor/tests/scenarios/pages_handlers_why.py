"""Handlers of the scenarios of features/pages.feature that say why a requirement is there (i1576): the shop of
pages_why_testing written and `work open <capability>#r<n> --json` run for the requirement its item wrote. Each Then is
checked of every job, quote, design-decision and review that is a reason for the requirement, and of no other."""
import json
import sys

import pages_why_testing as Y

W = sys.modules["shop_work_queue_world"]
local = W.local


def mine(step):
    said = " / ".join(W.scenario_texts(step))
    return (sys.modules["vocab"].vocab4.requested.capability(step.request.node) == "pages"
            and "artifact name a1 identifies the requirement " in said
            and any(words in said for words in (" serves the job ", " cites the quote ", " cites the design-decision ",
                                                " has the review ")))


@local("WhenRuns")
def when_opened(step):
    if not mine(step):
        return False
    Y.write(step.repo)
    W.init(step.repo)
    step.context["why"] = step.run("work", "open", Y.REQUIREMENT, "--json")
    return None


def page(step):
    """The page of the requirement the run returned."""
    done = step.context["why"]
    assert done.gave("returned"), (step.text, done.stderr)
    found = json.loads(done.stdout)["content"]
    assert found["opens"] == Y.REQUIREMENT, (step.text, found)
    return found


def cited(step):
    """What the item of the scenario cites of the kind its Givens name: {the artifact: its title}."""
    return Y.QUOTES if " cites the quote " in " / ".join(W.scenario_texts(step)) else Y.DECISIONS


@local("ThenPrints")
def then_returns(step):
    """Returns the page, `the link l1`, whose Then that follows says what it is for, or the artifact title of what the
    item cites."""
    if not mine(step):
        return False
    got = page(step)
    if " the artifact title " in step.text:
        titles = {one["name"]: one["title"] for one in got["cites"]}
        assert {name: titles.get(name) for name in cited(step)} == cited(step), (step.text, got)
    elif " the link " in step.text:
        assert got["links"], (step.text, got)
    else:
        assert " the page " in step.text, step.text
    return None


@local("ThenDoes")
def then_does(step):
    """The page holds the job statements; the links are for the quotes, the design-decisions or the reviews."""
    if not mine(step):
        return False
    got = page(step)
    opens = [link["opens"] for link in got["links"]]
    if " holds the job statement " in step.text:
        assert {job["name"]: job["statement"] for job in got.get("jobs", [])} == Y.JOBS, (step.text, got)
    elif " is for the quote " in step.text:
        assert [name for name in opens if name.startswith("quote-")] == list(Y.QUOTES), (step.text, opens)
    elif " is for the design-decision " in step.text:
        assert [name for name in opens if name.startswith("design-decision/")] == list(Y.DECISIONS), (step.text, opens)
    elif " is for the review " in step.text:
        assert [name for name in opens if "/review-" in name] == Y.REVIEWS, (step.text, opens)
    else:
        return False
    return None
