"""Handlers of the scenarios of features/pages.feature on the data of the work page (i1843, r95-r101): the shop of
pages_data_testing, which has something in every list, and its pages' server asked for the data over HTTP, as the front
end asks. Loaded after pages_handlers_work.py, so its handlers are tried first. Every Then checks the whole of the list
its scenario is of: each thing the shop holds that the line is of, with all the line gives of it, in order, and no
other."""
import json
import sys
import tomllib

import pages_data_testing as T
from plumbing import layout

W = sys.modules["shop_work_queue_world"]
local = W.local
ADDRESS = "/work.json"


def said(step):
    return " / ".join(W.scenario_texts(step))


def mine(step):
    return (sys.modules["vocab"].vocab4.requested.capability(step.request.node) == "pages"
            and "reads the data of this work page" in said(step))


@local("WhenRequests")
def when_read(step):
    if not mine(step):
        return False
    T.write(step.repo)
    W.init(step.repo)
    step.context["before"] = state(step)
    step.context["answer"] = T.asked(step.repo, ADDRESS)
    return None


sys.modules["vocab"].handler("WhenRequests", "pages.read data")(when_read)     # claims `features vocab --check` sees


def state(step):
    """What an answer that changes nothing leaves: the last commit, and every file outside git's own, as it was."""
    files = {str(p.relative_to(step.repo)): (p.read_bytes(), p.stat().st_mtime_ns) for p in step.repo.rglob("*")
             if p.is_file() and ".git" not in p.relative_to(step.repo).parts}
    return W.head(step.repo), files


def data(step):
    """The data object the server answered."""
    status, kind, text = step.context["answer"]
    assert (status, kind) == (200, "application/json"), (step.text, status, kind, text[:200])
    return json.loads(text)


def lists(step):
    """The lists the scenario's line is of, by its Givens; every one of a line of any work list."""
    text = said(step)
    if "the work list " in text:
        return list(T.EXPECTED)
    if "the epic e1 is `started`" in text:
        return ["upcoming"]
    if "is not `merged`" in text:
        return ["building"]
    if "is `delivered`" in text:
        return ["completed"]
    return ["merged"] if "is `merged`" in text else ["prioritized"]


def checked(step):
    """The data object, each list the scenario is of the one the shop has, entry by entry."""
    found = data(step)
    for name in lists(step):
        assert found.get(name) == T.EXPECTED[name], (step.text, name, found.get(name))
    return found


@local("ThenChangesNothing")
def then_changes_nothing(step):
    if not mine(step):
        return False
    data(step)
    assert state(step) == step.context["before"], step.text
    return None


@local("ThenPrints")
def then_returns(step):
    """The data object, a list, or what a list gives of an item, an epic or a batch."""
    if not mine(step):
        return False
    checked(step)
    return None


@local("ThenPrintsNot")
def then_returns_not(step):
    """No list, epic, item, pull request or merge date but those of the shop's work page."""
    if not mine(step):
        return False
    found = checked(step)
    assert set(found) == set(T.EXPECTED), (step.text, list(found))
    return None


@local("ThenDoes")
def then_does(step):
    """The data object conforms to the form the pages' contract states; an item precedes another; an item has its title."""
    if not mine(step):
        return False
    found = checked(step)
    if " conforms to " in step.text:
        this = layout.located(sys.modules["vocab"].vocab4.requested.ROOT)       # this context, not the shop served
        contract = tomllib.loads((this.adapter_contracts / "pages.toml").read_text())
        answer = contract["paths"][ADDRESS]["get"]["responses"]["200"]["content"]["application/json"]["schema"]
        assert T.departures(found, answer, contract) == [], step.text
    else:
        assert " precedes " in step.text or " has the title " in step.text, step.text
    return None
