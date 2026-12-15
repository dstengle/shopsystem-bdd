"""Handlers of the work page's Up next scenarios of features/pages.feature (i1624, r63-r65): the shop of
pages_work_testing with no batch open and the epics of pages_upcoming_testing, and `work open --work --json` run. Loaded
after pages_handlers_work.py, so its handlers are tried first, of a work page's scenario whose Givens name an epic.
Every Then checks all the Up next gives of what it names: each one the shop holds that the line is of, and no other."""
import json
import sys

import pages_upcoming_testing as U
import pages_work_testing as T

W = sys.modules["shop_work_queue_world"]
local = W.local


def mine(step):
    texts = W.scenario_texts(step)
    return (sys.modules["vocab"].vocab4.requested.capability(step.request.node) == "pages"
            and any("opens this work page" in text for text in texts) and any(" the epic " in t for t in texts))


def work(step):
    """The work page the run returned."""
    done = step.context["work"]
    assert done.gave("returned"), (step.text, done.stderr)
    page = json.loads(done.stdout)["content"]
    assert page["kind"] == "work page", (step.text, page)
    return page


def linked(page, kind):
    return [link["for"] for link in page["links"] if link["kind"] == kind]


@local("WhenRuns")
def when_opened(step):
    if not mine(step):
        return False
    T.write(step.repo, open=False, more=U.write)
    W.init(step.repo)
    step.context["work"] = step.run("work", "open", "--work", "--json")
    return None


def upcoming(step):
    """{each epic the Up next gives: what it gives of it}."""
    return {epic["epic"]: epic for epic in work(step)["upcoming"]}


def started(step):
    """What the Up next gives of the started epic of pages_upcoming_testing; it gives no other epic but the started
    one of pages_testing, with its items moving no product feature forward."""
    found = upcoming(step)
    assert sorted(found) == sorted([U.STARTED, *U.BASE]), (step.text, found)
    for name, names in U.BASE.items():
        assert found[name]["features"] == [] and [i["name"] for i in found[name]["no_feature"]["to_deliver"]] == names, (
            step.text, found[name])
    return found[U.STARTED]


def given(step):
    """{each product feature the started epic's entry gives: the names of its items still to deliver}."""
    return {f["feature"]: [i["name"] for i in f["to_deliver"]] for f in started(step)["features"]}


@local("ThenPrints")
def then_returns(step):
    """The epic, the items still to deliver, the product features, the link or the numbers of items of a feature."""
    if not mine(step):
        return False
    epic = started(step)
    counts = {f["feature"]: (f["items"], f["delivered"], f["in_batch"]) for f in epic["features"]}
    want = U.features()
    if " the number of items " in step.text:
        at = 2 if "`in-batch`" in step.text else 1 if "`delivered`" in step.text else 0
        assert {f: c[at] for f, c in counts.items()} == {f: c[at] for f, c in want.items()}, (step.text, counts)
        assert any(c[at] for c in want.values()), step.text
    elif " the item " in step.text:
        names = [i["name"] for i in epic["no_feature"]["to_deliver"]]
        assert names == U.unfeatured() and epic["no_feature"]["items"] == len(names), (step.text, epic)
        assert given(step) == U.to_deliver(), (step.text, epic)
    elif " the product feature " in step.text or " the link " in step.text:
        assert list(counts) == list(want), (step.text, epic)
    else:
        assert " the epic " in step.text and epic["title"], step.text
    return None


@local("ThenDoes")
def then_does(step):
    """A link for each product feature of the started epic's items, and no other; the epic holds each item it gives,
    under the product feature the item moves forward."""
    if not mine(step):
        return False
    page = work(step)
    if " is for the product feature " in step.text:
        assert sorted(linked(page, "product feature")) == sorted(U.features()), (step.text, page["links"])
    elif " holds the item " in step.text:
        names = [n for its in given(step).values() for n in its] + [
            i["name"] for i in started(step)["no_feature"]["to_deliver"]]
        assert names and set(names) <= set(U.held()), (step.text, names)
    else:
        assert " moves forward the product feature " in step.text, step.text
        assert all(U.held()[n][1] == f for f, its in given(step).items() for n in its), (step.text, given(step))
    return None
