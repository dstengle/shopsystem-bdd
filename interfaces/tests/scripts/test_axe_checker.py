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
