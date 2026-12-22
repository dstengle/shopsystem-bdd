"""Handlers of the scenario of features/pages.feature on the front end of the work page (i1844, r102): the shop of
pages_data_testing, and its pages' server asked for the work page over HTTP, as a browser asks. Loaded after
pages_handlers_work.py, so its handlers are tried first."""
import re
import sys

import pages_data_testing as T
import spec_page_work
from plumbing import plugin_home

W = sys.modules["shop_work_queue_world"]
local = W.local


def said(step):
    return " / ".join(W.scenario_texts(step))


def mine(step):
    return (sys.modules["vocab"].vocab4.requested.capability(step.request.node) == "pages"
            and "opens this work page" in said(step) and "this work page has the front end " in said(step))


@local("WhenRuns")
def when_opened(step):
    if not mine(step):
        return False
    T.write(step.repo)
    W.init(step.repo)
    step.context["answer"] = T.asked(step.repo, spec_page_work.ADDRESS)
    return None


@local("ThenPrints")
def then_returns(step):
    """The front end the plugin holds: its HTML, and each file that HTML names answered at the address it gives."""
    if not mine(step):
        return False
    status, kind, page = step.context["answer"]
    assert (status, kind) == (200, "text/html; charset=utf-8"), (step.text, status, kind)
    assert page == (plugin_home.WEB / "index.html").read_text(encoding="utf-8"), (step.text, page[:200])
    named = re.findall(r'(?:src|href)="(/[^"]+)"', page)
    assert named, (step.text, page)
    for address in named:
        status, kind, text = T.asked(step.repo, address)
        assert (status, kind) == (200, "text/javascript; charset=utf-8"), (step.text, address, status, kind)
        assert text == (plugin_home.WEB / address[1:]).read_text(encoding="utf-8"), (step.text, address)
    return None
