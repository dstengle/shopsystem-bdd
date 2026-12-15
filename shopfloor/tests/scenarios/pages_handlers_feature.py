"""Handlers of the product feature page's scenarios of features/pages.feature (i1626, r66-r71): the shop of
pages_work_testing with no batch open and the epics and product features of pages_upcoming_testing, and
`work open --feature <product feature> --json` run for each product feature it declares, or for one the product does not
hold. Every Then checks all each page gives of what it names: each one the shop holds that the line is of, and no
other."""
import json
import sys

import pages_batch_testing as B
import pages_front_testing as F
import pages_upcoming_testing as U
import pages_work_testing as T

W = sys.modules["shop_work_queue_world"]
local = W.local
MISSING = "no-such-feature"


def mine(step):
    return (sys.modules["vocab"].vocab4.requested.capability(step.request.node) == "pages"
            and any("opens the product feature" in text for text in W.scenario_texts(step)))


@local("WhenRuns")
def when_opened(step):
    if not mine(step):
        return False
    T.write(step.repo, open=False, more=U.write)
    W.init(step.repo)
    held = " does not hold the product feature " not in " / ".join(W.scenario_texts(step))
    step.context["features"] = {feature: step.run("work", "open", "--feature", feature, "--json")
                                for feature in (U.FEATURES if held else [MISSING])}
    return None


def pages(step):
    """{each product feature opened: the page the run returned}."""
    out = {}
    for feature, done in step.context["features"].items():
        assert done.gave("returned"), (step.text, feature, done.stderr)
        page = json.loads(done.stdout)["content"]
        assert page["kind"] == "product feature" and page["home"] == {"for": "front page"}, (step.text, page)
        out[feature] = page
    return out


def under(feature):
    """The items that move the product feature `feature` forward."""
    return sorted(name for name, (_, f) in U.every().items() if f == feature)


def each(step, got, want):
    """`got(page)` of every page is `want(feature)`, and one of them is not empty."""
    found = {feature: got(page) for feature, page in pages(step).items()}
    assert found == {feature: want(feature) for feature in found}, (step.text, found)
    assert any(found.values()), (step.text, found)


@local("ThenPrints")
def then_returns(step):
    """The product feature, the number of its items or of its delivered ones, each job it serves or its job
    statement, its use case names or query names, the title or the status of each of its items, or the link."""
    if not mine(step):
        return False
    text = step.text
    if " the number of items " in text:
        delivered = "`delivered`" in text
        each(step, lambda p: p["delivered" if delivered else "count"],
             lambda f: sum(1 for n in under(f) if U.every()[n][0] == "delivered") if delivered else len(under(f)))
    elif " the job statement " in text:
        each(step, lambda p: {j["job"]: j["statement"] for j in p["jobs"]},
             lambda f: {job: F.STATEMENTS[job] for job in U.FEATURES[f][0]})
    elif " the job " in text:
        each(step, lambda p: [j["job"] for j in p["jobs"]], lambda f: U.FEATURES[f][0])
    elif " the use case name " in text:
        each(step, lambda p: p["use cases"], lambda f: U.FEATURES[f][1])
    elif " the query name " in text:
        each(step, lambda p: p["queries"], lambda f: U.FEATURES[f][2])
    elif " the title " in text:
        each(step, lambda p: {i["id"]: i["title"] for i in p["items"]}, lambda f: {n: B.title(n) for n in under(f)})
    elif " the status of the item " in text:
        each(step, lambda p: {i["id"]: i["status"] for i in p["items"]},
             lambda f: {n: U.every()[n][0] for n in under(f)})
    elif " the link " in text:
        each(step, lambda p: sorted(link["for"] for link in p["links"]), under)
    else:
        assert " the product feature " in text, text
        each(step, lambda p: p["product feature"], lambda f: f)
    return None


@local("ThenDoes")
def then_does(step):
    """The link is for each item that moves the product feature forward, and no other; or the request is refused,
    naming the product feature."""
    if not mine(step):
        return False
    if step.term in ("refuse", "name"):
        for feature, done in step.context["features"].items():
            assert feature == MISSING and done.gave("refused"), (step.text, feature, done.stdout)
            if step.term == "name":
                assert feature in done.stderr, (step.text, done.stderr)
        return None
    assert " is for the item " in step.text, step.text
    each(step, lambda p: sorted(link["for"] for link in p["links"] if link["kind"] == "item"), under)
    return None
