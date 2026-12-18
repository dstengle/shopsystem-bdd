"""Handlers of the work page's prioritized work and work completed scenarios of features/pages.feature (i1728, r81-r86):
the shop of pages_work_testing with the rated items of pages_board_testing, and `work open --work --json` run. Loaded
after pages_handlers_work.py, so its handlers are tried first, of a work page's scenario whose Givens are of an item
ready, shaped or delivered. Every Then checks all the work page gives of what it names: each one the shop holds that the
line is of, in its order, and no other."""
import json
import re
import sys

import pages_board_testing as T
import pages_work_testing as WT
from plumbing import layout

W = sys.modules["shop_work_queue_world"]
local = W.local
GIVEN = re.compile(r"the status of the item i\d is `(ready|shaped|delivered)`")


def said(step):
    return " / ".join(W.scenario_texts(step))


def mine(step):
    return (sys.modules["vocab"].vocab4.requested.capability(step.request.node) == "pages"
            and "opens this work page" in said(step) and bool(GIVEN.search(said(step))))


def done_part(step):
    """Whether the scenario is of the work completed, else of the prioritized work."""
    return "`delivered`" in said(step)


@local("WhenRuns")
def when_opened(step):
    if not mine(step):
        return False
    WT.write(step.repo, more=lambda root: (WT.nothing_up_next(root), T.write(root)))
    W.init(step.repo)
    step.context["work"] = step.run("work", "open", "--work", "--json")
    return None


def work(step):
    """The work page the run returned."""
    done = step.context["work"]
    assert done.gave("returned"), (step.text, done.stderr)
    page = json.loads(done.stdout)["content"]
    assert page["kind"] == "work page", (step.text, page)
    return page


def text_of(step, name):
    return (layout.default(step.repo).backlog / ("%s.md" % name)).read_text()


def title(step, name):
    """The title of the item `name`, its file's `# ` heading."""
    return next(line[2:].strip() for line in text_of(step, name).splitlines() if line.startswith("# "))


def prioritized(step):
    """The prioritized work: each item ready then shaped, in rank order, with its status and title, and no other."""
    page = work(step)
    assert [(i["name"], i["status"]) for i in page["prioritized"]] == T.PRIORITIZED, (step.text, page["prioritized"])
    return page


def completed(step):
    """The work completed: each item delivered by one of the five batches merged last, newest first, with its batch and merge date."""
    page = work(step)
    assert [(i["name"], i["batch"], i["merge_date"]) for i in page["completed"]] == T.COMPLETED, (
        step.text, page["completed"])
    return page


def linked(page, kind):
    return {link["for"] for link in page["links"] if link["kind"] == kind}


@local("ThenPrints")
def then_returns(step):
    """`returns the link l1` (or l2), whose Then that follows says what it is for; the title of each item, its merge
    date, or the item, in the page's order."""
    if not mine(step):
        return False
    page = completed(step) if done_part(step) else prioritized(step)
    part = page["completed"] if done_part(step) else page["prioritized"]
    if " the title " in step.text:
        shown = {i["name"]: i["title"] for i in part}
        held = {name: title(step, name) for name in shown}
        assert shown == held, (step.text, shown, held)
    elif " the link " in step.text:
        assert page["links"], (step.text, page)
    else:
        assert " the merge date " in step.text or " the item " in step.text, step.text
    return None


@local("ThenDoes")
def then_does(step):
    """The link is for each item the part gives, or for the batch that delivered each; an item precedes another in the
    part's order; the batch holds each item it is given with."""
    if not mine(step):
        return False
    page = completed(step) if done_part(step) else prioritized(step)
    names = [i["name"] for i in (page["completed"] if done_part(step) else page["prioritized"])]
    if " is for the item " in step.text:
        assert set(names) <= linked(page, "item"), (step.text, names, page["links"])
    elif " is for the batch " in step.text:
        assert {b for _, b, _ in T.COMPLETED} <= linked(page, "batch"), (step.text, page["links"])
    elif " precedes " in step.text:
        assert len(names) == len(set(names)) and len(names) > 1, (step.text, names)
    else:
        assert " holds the item " in step.text, step.text
    return None


@local("ThenK_A", "item")
def then_status(step):
    """`the status of the item i2 is v`: each item the prioritized work gives as of that status is so in its file."""
    if not mine(step) or step.attribute != "status":
        return False
    want = step.values[0].strip("`")
    names = [i["name"] for i in prioritized(step)["prioritized"] if i["status"] == want]
    assert names and all("\nstatus: %s\n" % want in text_of(step, n) for n in names), (step.text, names)
    return None
