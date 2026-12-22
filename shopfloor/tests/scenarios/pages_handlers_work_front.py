"""Handlers of the scenarios of features/pages.feature on the front end of the work page (i1844, r102, r103): the shop of
pages_data_testing, and its pages' server asked for the work page over HTTP, as a browser asks; or, of a work page with
no data object, the built app that server answers run (front_end_testing), the server giving `null` for the data. Loaded
after pages_handlers_work.py, so its handlers are tried first."""
import re
import sys
from unittest import mock

import front_end_testing
import pages_data_testing as T
import spec_page_work
import spec_page_work_data
from plumbing import plugin_home

W = sys.modules["shop_work_queue_world"]
local = W.local


def said(step):
    return " / ".join(W.scenario_texts(step))


def no_data(step):
    return "this work page has no data object" in said(step)


def mine(step):
    return (sys.modules["vocab"].vocab4.requested.capability(step.request.node) == "pages"
            and "opens this work page" in said(step)
            and (no_data(step) or "this work page has the front end " in said(step)))


@local("WhenRuns")
def when_opened(step):
    if not mine(step):
        return False
    T.write(step.repo)
    W.init(step.repo)
    if no_data(step):
        with mock.patch.object(spec_page_work_data, "gathered", return_value=None):
            assert T.asked(step.repo, spec_page_work_data.ADDRESS)[2] == "null", step.text
            with front_end_testing.served(step.repo) as address:
                step.context["shown"] = front_end_testing.drawn(address + spec_page_work.ADDRESS)
    else:
        step.context["answer"] = T.asked(step.repo, spec_page_work.ADDRESS)
    return None


@local("ThenPrints")
def then_returns(step):
    """The front end the plugin holds: its HTML, and each file that HTML names answered at the address it gives; or the
    page the front end shows, whose Then that follows says what it holds."""
    if not mine(step):
        return False
    if no_data(step):
        assert " the page " in step.text and step.context["shown"]["text"], (step.text, step.context["shown"])
        return None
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


@local("ThenDoes")
def then_does(step):
    """The page holds `work not read`, and none of what it shows of its data."""
    if not mine(step):
        return False
    shown = step.context["shown"]
    words = re.search(r" holds `([^`]+)`", step.text).group(1)
    assert words in shown["text"] and shown["links"] == shown["headings"] == [], (step.text, shown)
    return None
