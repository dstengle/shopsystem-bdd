"""Handlers of the work page's Up next scenarios of features/pages.feature (i1624, i1687, r80): the shop of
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


@local("WhenRuns")
def when_opened(step):
    if not mine(step):
        return False
    T.write(step.repo, open=False, more=U.write)
    W.init(step.repo)
    step.context["work"] = step.run("work", "open", "--work", "--json")
    return None


def started(step):
    """What the Up next gives of the started epic of pages_upcoming_testing; it gives no other epic but the started
    one of pages_testing, with its items still to deliver."""
    found = {epic["epic"]: epic for epic in work(step)["upcoming"]}
    assert sorted(found) == sorted([U.STARTED, *U.BASE]), (step.text, found)
    for name, names in U.BASE.items():
        assert [i["name"] for i in found[name]["to_deliver"]] == names, (step.text, found[name])
    return found[U.STARTED]


@local("ThenPrints")
def then_returns(step):
    """The epic, or the items still to deliver of the started epic, each with its status, and no other."""
    if not mine(step):
        return False
    epic = started(step)
    if " the item " in step.text:
        assert [i["name"] for i in epic["to_deliver"]] == U.to_deliver(), (step.text, epic)
        assert {i["name"]: i["status"] for i in epic["to_deliver"]} == {n: U.held()[n] for n in U.to_deliver()}
    else:
        assert " the epic " in step.text and epic["title"], step.text
    return None


@local("ThenDoes")
def then_does(step):
    """The epic holds each item it gives."""
    if not mine(step) or " holds the item " not in step.text:
        return False
    names = [i["name"] for i in started(step)["to_deliver"]]
    assert names and set(names) <= set(U.held()), (step.text, names)
    return None
