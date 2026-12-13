"""Handlers of the search's scenarios of features/pages.feature (i1558): the shop of pages_testing, and `work open
--search <search phrase> --json` run for each phrase of SEARCHES, which says what each one matches, or where a Given says
it matches no text for each of UNMATCHED. Of an artifact name that identifies no text, which pages_handlers opens, what
the refusal offers beside its reason: the search box that holds the name and the link for the front page."""
import json
import sys

import pages_testing as P

W = sys.modules["shop_work_queue_world"]
local = W.local


def scenario(step):
    return " / ".join(W.scenario_texts(step))


def pages(step):
    return sys.modules["vocab"].vocab4.requested.capability(step.request.node) == "pages"


def searching(step):
    return pages(step) and "the person searches the pages" in scenario(step)


def refusing(step):
    return pages(step) and "artifact name a1 identifies no text" in scenario(step)


@local("WhenRuns")
def when_searched(step):
    if not searching(step):
        return False
    P.write(step.repo)
    W.init(step.repo)
    P.history(step.repo)
    phrases = P.UNMATCHED if "matches no text" in scenario(step) else P.SEARCHES
    step.context["searches"] = [(phrase, step.run("work", "open", "--search", phrase, "--json")) for phrase in phrases]
    return None


def given_back(step):
    """(the search phrase or the artifact name, the content of its response) of each run."""
    if refusing(step):
        runs, outcome = [(name, done) for name, _, done in step.context["pages"]], "refused"
    else:
        runs, outcome = step.context["searches"], "returned"
    assert runs, step.text
    for asked, done in runs:
        assert done.gave(outcome), (step.text, asked, done.stderr)
        page = json.loads(done.stdout)["content"]
        assert page["home"] == {"for": "front page"}, (step.text, asked)      # every page has this link (pages#r40)
        yield asked, page


@local("ThenPrints")
def then_returns(step):
    """`returns the search box`, `the search result` or `the link`, whose Then that follows says what it holds or is for;
    the artifact kind and the artifact title of each artifact the phrase matches; `no matches`."""
    if not (searching(step) or refusing(step)):
        return False
    for asked, page in given_back(step):
        if " the search box " in step.text:
            assert page["search_box"], (step.text, asked, page)
        elif " the search result " in step.text:
            assert page["results"], (step.text, asked, page)
        elif " the link " in step.text:
            assert page["links"], (step.text, asked, page)
        elif "`no matches`" in step.text:
            assert page["no_matches"] is True and page["results"] == [], (step.text, asked, page)
        else:
            key = "kind" if " the artifact kind " in step.text else "title"
            assert key == "kind" or " the artifact title " in step.text, step.text
            assert page["no_matches"] is False, (step.text, asked, page)
            assert [found[key] for found in page["results"]] == [
                getattr(P.known(name), key) for name in P.SEARCHES[asked]], (step.text, asked, page)
    return None


@local("ThenDoes")
def then_does(step):
    """The search box holds the search phrase or the artifact name; the search results are for each artifact the phrase
    matches, in order, and no other; the link is for the front page."""
    if not (searching(step) or refusing(step)) or step.term in ("refuse", "name"):
        return False
    for asked, page in given_back(step):
        if "search box s" in step.text:
            assert page["search_box"] == {"holds": asked}, (step.text, asked, page)
        elif "search result s" in step.text:
            assert [found["for"] for found in page["results"]] == P.SEARCHES[asked], (step.text, asked, page)
        else:
            assert " is for this front page" in step.text, step.text
            assert page["links"] == [{"for": "front page"}], (step.text, asked, page)
    return None
