"""Handlers of the front page's scenarios of features/pages.feature (i1555): the shop of pages_front_testing, with its
product or, where a Given says the shop has none, without, its batches merged one after another (i1573), and `work open
--json` run with no artifact name. Every Then
checks all the front page gives of what it names: each one the shop holds that the line is of, and no other."""
import json
import sys

import pages_front_testing as F

W = sys.modules["shop_work_queue_world"]
local = W.local


def mine(step):
    return (sys.modules["vocab"].vocab4.requested.capability(step.request.node) == "pages"
            and any("opens this front page" in text for text in W.scenario_texts(step)))


@local("WhenRuns")
def when_opened(step):
    if not mine(step):
        return False
    F.write(step.repo, product="this shop has no product" not in " / ".join(W.scenario_texts(step)))
    F.merges(step.repo)
    W.init(step.repo)
    step.context["front"] = step.run("work", "open", "--json")
    return None


def front(step):
    """The front page the run returned."""
    done = step.context["front"]
    assert done.gave("returned"), (step.text, done.stderr)
    page = json.loads(done.stdout)["content"]
    assert page["search_box"] == {"holds": None}, step.text      # every page has one (U21)
    assert page["home"] == {"for": "front page"}, step.text      # and this link (U22)
    return page


def linked(page, kind):
    """The artifacts of `kind` the front page links, in order, those beside a job statement left out."""
    return [link["for"] for link in page["links"] if link["kind"] == kind and "statement" not in link.get("marks", {})]


def recent(page):
    """What the front page gives of the batches merged last: (the batch, its merge date, its items)."""
    return [(batch["name"], batch["merge_date"], [item["name"] for item in batch["items"]]) for batch in page["merged"]]


@local("ThenPrints")
def then_returns(step):
    """`returns the page`, the purpose, each product actor, the numbers of requirements, the merge date of each batch
    merged last, the title of each item it delivered, or `the link l1`, whose Then that follows says what it is for."""
    if not mine(step):
        return False
    page = front(step)
    if " the number of requirements " in step.text:
        at, key = (1, "unbuilt") if "`unbuilt`" in step.text else (0, "requirements")
        assert {c["name"]: c[key] for c in page["capabilities"]} == {
            name: counts[at] for name, counts in F.CAPABILITIES.items()}, (step.text, page)
    elif " the purpose " in step.text:
        assert page["product"]["purpose"] == F.PRODUCT["purpose"], (step.text, page)
    elif " the product actor " in step.text:
        assert page["product"]["actors"] == F.PRODUCT["actors"], (step.text, page)
    elif " the merge date " in step.text:
        assert recent(page) == F.RECENT, (step.text, page)
    elif " the title " in step.text:
        assert [item["title"] for batch in page["merged"] for item in batch["items"]] == [
            F.title(item) for _, _, items in F.RECENT for item in items], (step.text, page)
    elif " the link " in step.text:
        assert page["links"], (step.text, page)
    else:
        assert " the page " in step.text and page["kind"] == "front page", (step.text, page)
    return None


@local("ThenPrintsNot")
def then_does_not_return(step):
    """No product actor but the product's; no link for a batch merged before the last five."""
    if not mine(step):
        return False
    if " the link " in step.text:
        page = front(step)
        assert recent(page) == F.RECENT, (step.text, page)      # the five after it are there
        assert not {link["for"] for link in page["links"]} & set(F.EARLIER), (step.text, page["links"])
        return None
    assert " the product actor " in step.text, step.text
    assert page_actors(step) == set(F.PRODUCT["actors"]), step.text
    return None


def page_actors(step):
    return set(front(step)["product"]["actors"])


@local("ThenDoes")
def then_does(step):
    """The page holds the product, each job statement, the purpose of each capability or `no product`; the links are for
    each capability, started epic, open batch, ready item, batch merged last or item it delivered, and no other; a link
    that marks a job statement is for each capability that serves the job, one that marks a purpose for its capability."""
    if not mine(step):
        return False
    page = front(step)
    marked = [(link["marks"], link["for"]) for link in page["links"] if "statement" in link.get("marks", {})]
    serving = [({"name": job, "statement": F.STATEMENTS[job]}, name) for job, some in F.SERVING.items() for name in some]
    purposes = {name: F.purpose(name) for name in F.CAPABILITIES}
    if "`no product`" in step.text:
        assert page["no_product"] is True and page["product"] is None, (step.text, page)
    elif " marks the purpose " in step.text:
        assert {link["for"]: link["marks"]["purpose"] for link in page["links"]
                if "purpose" in link.get("marks", {})} == purposes, (step.text, page["links"])
    elif " the purpose " in step.text:
        assert {c["name"]: c["purpose"] for c in page["capabilities"]} == purposes, (step.text, page)
    elif " holds the product " in step.text:
        assert page["product"]["id"] == F.PRODUCT["id"], (step.text, page)
    elif " the job statement " in step.text and " marks " not in step.text:
        assert {job["name"]: job["statement"] for job in page["product"]["jobs"]} == F.STATEMENTS, (step.text, page)
    elif " marks the job statement " in step.text:
        assert marked == serving, (step.text, page["links"])
    elif " is for this work page" in step.text:
        assert page["work"] == {"for": "work page"}, (step.text, page.get("work"))
    elif " is for the capability " in step.text:
        assert linked(page, "capability") == list(F.CAPABILITIES), (step.text, page["links"])
        assert marked == (serving if page["product"] else []), (step.text, page["links"])
    else:
        kind = next((kind for kind in F.IN_FLIGHT if " is for the %s " % kind in step.text), None)
        assert kind, step.text
        merged = {"batch": [batch for batch, _, _ in F.RECENT], "item": [i for _, _, items in F.RECENT for i in items]}
        assert linked(page, kind) == F.IN_FLIGHT[kind] + merged.get(kind, []), (step.text, page["links"])
    return None
