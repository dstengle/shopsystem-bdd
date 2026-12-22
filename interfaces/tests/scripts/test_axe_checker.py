"""axe_checker: the real axe-core in the real browser on a page the test serves, and each way it runs nothing."""
import sys

import pytest
from accessibility import NoChecker, NotRun
from axe_checker import AxeChecker
from drawings import NoBrowser, NotReachable
from served import serving

RULES = ("document-title", "html-has-lang", "image-alt", "link-name", "color-contrast")
GOOD = '<!doctype html><html lang="en"><title>Notes</title><body><main><h1>Notes</h1></main>'
BAD = '<!doctype html><html><body><main><img src="a.png"><a href="/"></a></main>'
# Text over an image: its contrast is not known.
UNSURE = GOOD + '<p style="color:#777;background-image:url(data:image/gif;base64,R0lGODlhAQABAAAAACw=)">kept</p>'


def findings(page, rules=RULES):
    with serving({"/": page}) as address:
        return AxeChecker().findings(address + "/", rules)


def test_a_page_the_rules_hold_on_has_no_finding():
    assert findings(GOOD) == ()


def test_each_fault_is_a_definite_finding_that_says_where():
    found = findings(BAD)
    assert {finding.rule for finding in found} == set(RULES) - {"color-contrast"}
    assert all(finding.definite for finding in found)
    assert "Images must have alternative text: img" in {finding.what for finding in found}


def test_what_the_checker_is_not_sure_of_is_an_uncertain_finding():
    finding, = findings(UNSURE)
    assert (finding.rule, finding.definite) == ("color-contrast", False)


def in_frames(frames, **pages):
    """(the rule, the frame, is it definite) of each finding on a page that holds only `frames`."""
    with serving({"/": GOOD + frames, **{"/" + name: page for name, page in pages.items()}}) as address:
        found = AxeChecker().findings(address + "/", RULES)
    return sorted((finding.rule, finding.frame, finding.definite) for finding in found)


IN_BAD = ("image-alt", "link-name")     # axe-core asks document-title and html-has-lang of the page alone


def test_the_rules_are_run_in_each_frame_and_a_finding_in_one_names_it():
    found = in_frames('<iframe id="a" src="/bad"></iframe><iframe id="b" src="/good"></iframe>', bad=BAD, good=GOOD)
    assert found == [(rule, "#a", True) for rule in IN_BAD]


def test_a_finding_in_a_frame_says_where_in_the_frame():
    with serving({"/": GOOD + '<iframe id="a" src="/bad"></iframe>', "/bad": BAD}) as address:
        finding, = AxeChecker().findings(address + "/", ("image-alt",))
    assert finding.what == "Images must have alternative text: img"


def test_a_frame_in_a_frame_is_named_by_both():
    found = in_frames('<iframe id="a" src="/mid"></iframe>', mid=GOOD + '<iframe id="b" src="/bad"></iframe>', bad=BAD)
    assert found == [(rule, "#a #b", True) for rule in IN_BAD]


def test_a_frame_of_another_origin_is_run_in():
    with serving({"/": BAD}) as other:
        found = in_frames('<iframe id="a" src="%s/"></iframe>' % other.replace("127.0.0.1", "localhost"))
    assert found == [(rule, "#a", True) for rule in IN_BAD]


@pytest.mark.parametrize("frame, named", [
    ('<iframe id="a" src="http://127.0.0.1:1/"></iframe>', "#a"),       # nothing answers there
    ('<iframe id="a" sandbox src="/bad"></iframe>', "#a"),              # no script runs in it
    ('<div style="height:9000px"></div><iframe id="a" loading="lazy" src="/bad"></iframe>', "#a"),
    ('<object id="a" type="text/html" data="/bad"></object>', "object#a"),
])
def test_a_frame_the_checker_cannot_run_in_is_an_uncertain_finding_of_no_rule(frame, named):
    assert in_frames(frame, bad=BAD) == [("", named, False)]


@pytest.mark.parametrize("holder, held, named", [
    ('<iframe id="a" src="/mid"></iframe>', '<object id="b" type="text/html" data="/bad"></object>', "#a object#b"),
    ('<iframe id="a" src="/mid"></iframe>', '<embed id="b" type="text/html" src="/bad">', "#a embed#b"),
    ('<iframe src="/mid"></iframe>', '<object id="b" type="text/html" data="/bad"></object>', "iframe object#b"),
    ('<iframe id="a" src="/mid"></iframe>', '<iframe id="b" sandbox src="/bad"></iframe>', "#a #b"),
])
def test_a_frame_in_a_frame_the_checker_cannot_run_in_is_named_by_its_path(holder, held, named):
    assert in_frames(holder, mid=GOOD + held, bad=BAD) == [("", named, False)]


def test_a_frame_is_named_by_its_path_in_a_frame_the_checker_cannot_run_in_too():
    held = '<object id="b" type="text/html" data="/bad"></object>'
    assert in_frames('<object id="a" type="text/html" data="/mid"></object>', mid=GOOD + held, bad=BAD) == [
        ("", "object#a", False), ("", "object#a object#b", False)]
    assert in_frames('<iframe id="a" sandbox src="/mid"></iframe>', mid=GOOD + held, bad=BAD) == [
        ("", "#a", False), ("", "#a object#b", False)]


@pytest.mark.parametrize("holder, named", [
    ('<object id="a" type="text/html" data="/mid"></object>', "object#a"),      # axe-core does not ask it
    ('<iframe id="a" sandbox src="/mid"></iframe>', "#a"),                      # it gives axe-core no answer
])
def test_an_iframe_is_named_by_its_path_in_each_frame_the_checker_cannot_run_in(holder, named):
    held = GOOD + '<iframe id="b" src="/bad"></iframe>'
    assert in_frames(holder, mid=held, bad=BAD) == [("", named, False), ("", named + " #b", False)]
    assert in_frames(holder, mid=held, bad=GOOD + '<iframe id="c" src="/end"></iframe>', end=BAD) == [
        ("", named, False), ("", named + " #b", False), ("", named + " #b #c", False)]


def test_a_frame_in_a_shadow_tree_is_named_by_its_host_too():
    shadow = '<div id="host"><template shadowrootmode="open"><iframe id="a" src="/mid"></iframe></template></div>'
    held = '<object id="b" type="text/html" data="/bad"></object>'
    assert in_frames(shadow, mid=GOOD + held, bad=BAD) == [("", "#host #a object#b", False)]


def test_only_the_rules_asked_for_are_run():
    assert {finding.rule for finding in findings(BAD, ("image-alt",))} == {"image-alt"}
    assert findings(BAD, ()) == ()


def test_a_rule_the_pack_does_not_have_is_not_run():
    with pytest.raises(NotRun, match="no-such-rule"):
        findings(GOOD, ("no-such-rule",))


def test_an_address_that_serves_no_such_page_is_not_reachable():
    with serving({"/": GOOD}) as address, pytest.raises(NotReachable, match="404"):
        AxeChecker().findings(address + "/other", RULES)


def test_a_checker_that_is_there_is_ready():
    AxeChecker().ready()


def test_the_checker_is_not_ready_with_no_package_or_no_browser(tmp_path, monkeypatch):
    monkeypatch.setenv("PLAYWRIGHT_BROWSERS_PATH", str(tmp_path))
    with pytest.raises(NoBrowser):
        AxeChecker().ready()
    monkeypatch.setitem(sys.modules, "axe_playwright_python.sync_playwright", None)
    with pytest.raises(NoChecker):
        AxeChecker().ready()


def test_with_no_package_there_is_no_checker(monkeypatch):
    monkeypatch.setitem(sys.modules, "axe_playwright_python.sync_playwright", None)
    with pytest.raises(NoChecker) as why:
        AxeChecker().findings("http://127.0.0.1/", RULES)
    assert (why.value.checker, why.value.package) == ("axe-core", "axe-playwright-python")


def test_with_no_browser_the_checker_has_none(tmp_path, monkeypatch):
    monkeypatch.setenv("PLAYWRIGHT_BROWSERS_PATH", str(tmp_path))
    with pytest.raises(NoBrowser):
        AxeChecker().findings("http://127.0.0.1/", RULES)
