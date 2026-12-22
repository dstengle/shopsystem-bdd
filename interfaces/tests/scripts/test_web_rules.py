"""The first registry kept, the web channel's, on its first page: shopfloor's work page, served by the shop program from a
small shop the test makes, holds each standing rule with no waiver, and one fault of each kind planted in the page the
browser has drawn is found. The page of an item of such a shop is served beside it, and holds each but the one waived on
it. What a waiver lets off is tested on a registry of the test's own."""
import contextlib
import urllib.parse

import axe_checker
import channel_file
import chromium_drawings
import pytest
import registry_file
from axe_checker import AxeChecker
from rules_world import run_rules
from shop_served import FILLED, ROOT, opened, written

HOLD = "the standing rules of the channel `web` hold on each of its pages"
WAIVED = "link-in-text-block"
IN_MAIN = "document.querySelector('main').insertAdjacentHTML('afterbegin', '%s')"
# A style is set by the script: the page's content security policy lets none in with the HTML.
STYLED = "; Object.assign(document.querySelector('main %s').style, %s)"
COLOUR_ALONE = (IN_MAIN % '<p>It is said in <a href="/i1">i1</a> of the shop.</p>'
                + STYLED % ("p a", "{color: '#00c', textDecoration: 'none'}"))


@pytest.fixture(scope="module")
def filled(tmp_path_factory):
    """The address of the filled work page."""
    with opened(written(tmp_path_factory.mktemp("rules"), FILLED)) as address:
        yield address


@pytest.fixture(autouse=True)
def item_served(filled, monkeypatch):
    """The page of an item, the channel's other page, in which no fault is planted."""
    monkeypatch.setenv("SHOP_ITEM_PAGE", urllib.parse.urljoin(filled, "/i3"))


@pytest.fixture
def waiving(tmp_path):
    """The root of a registry of the test's own: the channel's, with a waiver of one rule on the work page added."""
    for folder in ("channels", "rules"):
        (tmp_path / folder).mkdir()
        (tmp_path / folder / "web.toml").write_text((ROOT / folder / "web.toml").read_text())
    with (tmp_path / "rules" / "web.toml").open("a") as registry:
        registry.write('\n[[waivers]]\nrule = "%s"\npage = "work"\nreason = "The test plants it."\n' % WAIVED)
    return tmp_path


def check(monkeypatch, address, root=ROOT):
    monkeypatch.setenv("SHOP_WORK_PAGE", address)
    return run_rules(root, AxeChecker(), "web")


def faults(monkeypatch, address, planted, root=ROOT):
    """The faults the check gives once the script `planted` has changed the work page the browser has drawn."""
    @contextlib.contextmanager
    def changed(asked):
        with chromium_drawings.opened(asked) as (page, response):
            if asked == address:
                page.evaluate("() => { %s }" % planted)
            yield page, response

    monkeypatch.setattr(axe_checker, "opened", changed)
    done = check(monkeypatch, address, root)
    assert done.stderr == ""
    return [line for line in done.stdout.splitlines() if line.startswith("- ")]


def unused_of_the_work_page(done):
    """The lines that say a waiver of the work page is unused: one of another page is not this page's to refuse."""
    return [line for line in done.stdout.splitlines() if line.startswith("unused: ") and "the page `work`" in line]


def test_the_work_page_is_read_with_its_data_drawn(filled):
    with chromium_drawings.opened(filled) as (page, _):
        drawn = page.inner_text("main")
    assert all(name in drawn for name in ("batch-1", "batch-2", "epic-1", "i2", "Notes are shared"))


def test_the_filled_work_page_passes(filled, monkeypatch):
    done = check(monkeypatch, filled)
    assert (done.returncode, done.stderr) == (0, ""), done.stdout
    assert done.stdout.startswith(HOLD + "\n") and unused_of_the_work_page(done) == []


def test_the_empty_work_page_passes(tmp_path, monkeypatch):
    with opened(written(tmp_path, {})) as address:
        done = check(monkeypatch, address)
    assert (done.returncode, done.stderr) == (0, ""), done.stdout
    assert done.stdout.startswith(HOLD + "\n") and unused_of_the_work_page(done) == []


def test_the_work_page_has_no_waiver():
    assert [waiver.rule for waiver in registry_file.read(ROOT, "web").waivers if waiver.page == "work"] == []


def test_what_a_waiver_lets_off_is_a_fault_without_it(filled, waiving, monkeypatch):
    assert faults(monkeypatch, filled, COLOUR_ALONE, waiving) == []
    found = faults(monkeypatch, filled, COLOUR_ALONE)
    assert found and all("the standing rule `%s` on the page `work`" % WAIVED in fault for fault in found)


def test_a_waiver_the_work_page_does_not_need_is_unused(filled, waiving, monkeypatch):
    done = check(monkeypatch, filled, waiving)
    assert (done.returncode, done.stderr) == (0, "")
    assert "unused: the waiver of the standing rule `%s` on the page `work`" % WAIVED in done.stdout


def test_the_page_a_fault_is_planted_in_has_none_before(filled, monkeypatch):
    assert faults(monkeypatch, filled, "") == []


@pytest.mark.parametrize("planted, rule", [
    ("document.title = ''", "document-title"),
    ("document.documentElement.removeAttribute('lang')", "html-has-lang"),
    (IN_MAIN % '<img src="a.png">', "image-alt"),
    ("document.querySelector('main a').textContent = ''", "link-name"),
    (IN_MAIN % "<p>faint</p>" + STYLED % ("p", "{color: '#ccc', background: '#fff'}"), "color-contrast"),
    (IN_MAIN % "<button></button>", "button-name"),
    (COLOUR_ALONE, WAIVED),
])
def test_a_fault_planted_is_found(filled, monkeypatch, planted, rule):
    found = faults(monkeypatch, filled, planted)
    assert any("the standing rule `%s` on the page `work`" % rule in fault for fault in found), found


def test_each_waiver_is_of_a_rule_and_a_page_there_are():
    registry, channel = registry_file.read(ROOT, "web"), channel_file.read(ROOT, "web")
    for waiver in registry.waivers:
        assert waiver.reason and waiver.rule in registry.packs["axe-core"] and waiver.page in channel.pages
