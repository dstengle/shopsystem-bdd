"""Handlers of the scenarios of features/pages.feature that open a batch (i1625): the shop of pages_batch_testing, whose
batches hold items of several statuses, and `work open batch-<n> --json` run for each batch the Givens are true of
(`opened`): the one where an item waits on the person, the other where none does, or both. The item a scenario names
stands for each item of the batch opened its Givens are true of (`meant`), and a Then is checked on every page."""
import json
import sys

import pages_batch_testing as B

W = sys.modules["shop_work_queue_world"]
local = W.local
NOTHING_WAITS = "nothing waits on the person"


def mine(step):
    return (sys.modules["vocab"].vocab4.requested.capability(step.request.node) == "pages"
            and "the artifact name a1 identifies the batch b1" in " / ".join(W.scenario_texts(step)))


def opened(step):
    """The batches the scenario's Givens are true of."""
    said = " / ".join(W.scenario_texts(step))
    if "no item in the batch b1 whose status is `needs-input`" in said:
        return [name for name in B.BATCHES if name != B.WAITING]
    if "the status of the item i1 is `needs-input`" in said:
        return [B.WAITING]
    return list(B.BATCHES)


@local("WhenRuns")
def when_opened(step):
    if not mine(step):
        return False
    B.write(step.repo)
    W.init(step.repo)
    step.context["batches"] = [(name, step.run("work", "open", name, "--json")) for name in opened(step)]
    return None


def pages(step):
    """(the batch opened, its page) of each run."""
    out = []
    for name, done in step.context["batches"]:
        assert done.gave("returned"), (step.text, name, done.stderr)
        page = json.loads(done.stdout)["content"]
        assert page["opens"] == name and page["kind"] == "batch", (step.text, page)
        out.append((name, page))
    assert out, step.text
    return out


def meant(step, name):
    """The items of the batch `name` the Givens on the item i1 are true of."""
    waits = "the status of the item i1 is `needs-input`" in " / ".join(W.scenario_texts(step))
    return [i for i in B.BATCHES[name][1] if not waits or B.ITEMS[i][0] == "needs-input"]


def question(step):
    """The text of the question a Then names: q1 and q2 the first and second on the item, q3 the one on none of them."""
    number = int(step.text.rstrip()[-1])
    return B.OUTSIDE["i43"][2][0] if number == 3 else B.ITEMS["i41"][2][number - 1]


def asked(page):
    return [q for waiting in page["waiting"] for q in waiting["questions"]]


@local("ThenPrints")
def then_returns(step):
    """Returns the status of the batch, the link l1, the title, the status of the item, the item, the product feature,
    a question, or `nothing waits on the person`."""
    if not mine(step):
        return False
    for name, page in pages(step):
        items = {item["name"]: item for item in page["items"]}
        want = meant(step, name)
        if " the status of the batch " in step.text:
            status = B.BATCHES[name][0]
            assert page["status"] == status and status in page["stages"] and page["next"], (step.text, page)
        elif " the link " in step.text:
            assert set(want) <= {link["opens"] for link in page["links"]}, (step.text, page["links"])
        elif " the title " in step.text:
            assert {n: items[n]["title"] for n in want} == {n: B.title(n) for n in want}, (step.text, items)
        elif " the status of the item " in step.text:
            assert {n: items[n]["status"] for n in want} == {n: B.ITEMS[n][0] for n in want}, (step.text, items)
        elif " the product feature " in step.text:
            assert {n: items[n]["feature"] for n in want} == {n: B.ITEMS[n][1] for n in want}, (step.text, items)
            assert any(items[n]["feature"] for n in want), (step.text, items)
        elif " the question " in step.text:
            assert question(step) in asked(page), (step.text, page["waiting"])
        elif "`%s`" % NOTHING_WAITS in step.text:
            assert page["nothing_waits"] == NOTHING_WAITS and page["waiting"] == [], (step.text, page)
        else:
            assert " the item i1" in step.text, step.text
            assert list(items) == B.BATCHES[name][1], (step.text, items)
            if B.ITEMS[want[0]][0] == "needs-input":
                assert [w["name"] for w in page["waiting"]] == want, (step.text, page["waiting"])
    return None


@local("ThenPrintsNot")
def then_returns_not(step):
    """Does not return the question on an item no batch holds."""
    if not mine(step):
        return False
    for _, page in pages(step):
        assert " the question " in step.text and question(step) not in asked(page), (step.text, page["waiting"])
    return None


@local("ThenDoes")
def then_is_for(step):
    """The link is for each item of the batch, written with it in its row."""
    if not mine(step) or " is for the item " not in step.text:
        return False
    for name, page in pages(step):
        links = [link for link in page["links"] if link["opens"] in B.ITEMS]
        assert sorted({link["opens"] for link in links}) == sorted(meant(step, name)), (step.text, page["links"])
        assert all(link["for"] == link["opens"] for link in links), (step.text, links)
    return None
