"""Handlers of the work page's scenarios of features/pages.feature (i1623): the shop of pages_work_testing, with batches
being built or, where the Givens are only of batches merged or abandoned, with none, and `work open --work --json` run.
Every Then checks all the work page gives of what it names: each one the shop holds that the line is of, and no other."""
import json
import sys

import pages_batch_testing as B
import pages_board_testing as Q
import pages_work_testing as T

W = sys.modules["shop_work_queue_world"]
local = W.local
NONE = "no batch being built"


def mine(step):
    return (sys.modules["vocab"].vocab4.requested.capability(step.request.node) == "pages"
            and any("opens this work page" in text for text in W.scenario_texts(step)))


def said(step):
    return " / ".join(W.scenario_texts(step))


@local("WhenRuns")
def when_opened(step):
    if not mine(step):
        return False
    T.write(step.repo, open="is not `merged`" in said(step) or " precedes " in said(step), more=T.nothing_up_next)
    Q.quiet(step.repo)      # no prioritized work and no work completed (i1728): every link is of the batches
    for key, value in (("user.name", "someone"), ("user.email", "someone@example.com"), ("commit.gpgsign", "false")):
        W.git(step.repo, "config", key, value)     # the shop's history is written: its files changed since, committed
    W.init(step.repo)
    step.context["head"] = W.head(step.repo)
    step.context["work"] = step.run("work", "open", "--work", "--json")
    return None


def work(step):
    """The work page the run returned."""
    done = step.context["work"]
    assert done.gave("returned"), (step.text, done.stderr)
    page = json.loads(done.stdout)["content"]
    assert page["kind"] == "work page", (step.text, page)
    assert page["search_box"] == {"holds": None} and page["home"] == {"for": "front page"}, step.text    # U21, U22
    return page


def linked(page, kind):
    return [link["for"] for link in page["links"] if link["kind"] == kind]


def items(page):
    """{each item of a batch being built: what the page gives of it}."""
    return {item["name"]: item for batch in page["building"] for item in batch["items"]}


@local("ThenChangesNothing")
def then_changes_nothing(step):
    if not mine(step):
        return False
    work(step)
    assert all(run["changed"] == [] for run in W.runs(step)), step.text
    assert W.head(step.repo) == step.context["head"] and W.git(step.repo, "status", "--porcelain") == "", step.text
    return None


@local("ThenPrints")
def then_returns(step):
    """`returns the page p1`, the status of each batch being built, the title or the status of each of its
    items, or `the link l1`, whose Then that follows says what it is for."""
    if not mine(step):
        return False
    page = work(step)
    want = {name: B.ITEMS[name] for names in T.items().values() for name in names}
    if " the status of the batch " in step.text:
        assert {batch["name"]: batch["status"] for batch in page["building"]} == T.OPEN, (step.text, page)
    elif " the status of the item " in step.text:
        assert {n: i["status"] for n, i in items(page).items()} == {n: w[0] for n, w in want.items()}, (step.text, page)
    elif " the title " in step.text:
        assert {n: i["title"] for n, i in items(page).items()} == {n: B.title(n) for n in want}, (step.text, page)
    elif " the link " in step.text:
        assert page["links"], (step.text, page)
    else:
        assert " the page " in step.text, step.text
    return None


@local("ThenPrintsNot")
def then_returns_not(step):
    """No link for a batch merged before the last three."""
    if not mine(step):
        return False
    page = work(step)
    assert " the link " in step.text and [b["name"] for b in page["merged"]] == T.RECENT, (step.text, page)
    assert not set(linked(page, "batch")) & set(T.EARLIER), (step.text, page["links"])
    return None


@local("ThenDoes")
def then_does(step):
    """The page holds `no batch being built`; the links are for each batch being built and each of the last three
    merged, or for each item of a batch being built, and no other."""
    if not mine(step):
        return False
    page = work(step)
    if "`%s`" % NONE in step.text:
        assert page["no_batch"] == NONE and page["building"] == [], (step.text, page)
    elif " is for the batch " in step.text:
        assert [b["name"] for b in page["merged"]] == T.RECENT, (step.text, page)
        batches = linked(page, "batch")
        assert sorted(batches) == sorted([*T.OPEN, *T.RECENT]) and len(batches) == len(set(batches)), (
            step.text, page["links"])
    else:
        assert " is for the item " in step.text, step.text
        assert sorted(linked(page, "item")) == sorted(n for names in T.items().values() for n in names), (
            step.text, page["links"])
    return None
