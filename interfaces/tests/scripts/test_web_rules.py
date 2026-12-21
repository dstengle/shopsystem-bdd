"""The first registry kept, the web channel's, on its first page: shopfloor's work page, served by the shop program from a
small shop the test makes, holds each standing rule but the one waived, and one fault of each kind planted in it is
found. The page of an item of such a shop is served beside it, and holds each but the two waived on it."""
import urllib.parse
import urllib.request

import channel_file
import pytest
import registry_file
from axe_checker import AxeChecker
from rules_world import run_rules
from served import serving
from test_web_channel import FILLED, ROOT, opened, written

HOLD = "the standing rules of the channel `web` hold on each of its pages"
WAIVED = "link-in-text-block"
STYLED = '<link rel="stylesheet" href="/style.css">'


@pytest.fixture(scope="module")
def filled(tmp_path_factory):
    """The HTML of the filled work page, its style sheet in it, so that it is drawn alike when it is served alone."""
    with opened(written(tmp_path_factory.mktemp("rules"), FILLED)) as address:
        def read(path):
            with urllib.request.urlopen(urllib.parse.urljoin(address, path)) as answer:
                return answer.read().decode()

        page = read("")
        assert page.count(STYLED) == 1
        return page.replace(STYLED, "<style>%s</style>" % read("/style.css"))


@pytest.fixture(scope="module")
def item(tmp_path_factory):
    """The address of the page of an item, the channel's other page, in which no fault is planted."""
    with opened(written(tmp_path_factory.mktemp("item"), FILLED)) as address:
        yield urllib.parse.urljoin(address, "/i3")


@pytest.fixture(autouse=True)
def item_served(item, monkeypatch):
    monkeypatch.setenv("SHOP_ITEM_PAGE", item)


def check(monkeypatch, address, root=ROOT):
    monkeypatch.setenv("SHOP_WORK_PAGE", address)
    return run_rules(root, AxeChecker(), "web")


def faults(monkeypatch, page, root=ROOT):
    with serving({"/": page}) as address:
        done = check(monkeypatch, address + "/", root)
    assert done.stderr == ""
    return [line for line in done.stdout.splitlines() if line.startswith("- ")]


def test_the_filled_work_page_passes(tmp_path, monkeypatch):
    with opened(written(tmp_path, FILLED)) as address:
        done = check(monkeypatch, address)
    assert (done.returncode, done.stderr) == (0, "") and done.stdout.startswith(HOLD + "\n")
    assert "unused: " not in done.stdout


def test_the_empty_work_page_passes_and_needs_no_waiver(tmp_path, monkeypatch):
    with opened(written(tmp_path, {})) as address:
        done = check(monkeypatch, address)
    assert (done.returncode, done.stderr) == (0, "") and done.stdout.startswith(HOLD + "\n")
    assert "unused: the waiver of the standing rule `%s` on the page `work`" % WAIVED in done.stdout


def test_what_the_waiver_lets_off_is_a_fault_without_it(filled, tmp_path, monkeypatch):
    for folder in ("channels", "rules"):
        (tmp_path / folder).mkdir()
        head, *waivers = (ROOT / folder / "web.toml").read_text().split("[[waivers]]\n")
        kept = [waiver for waiver in waivers if 'page = "work"' not in waiver]
        (tmp_path / folder / "web.toml").write_text("[[waivers]]\n".join([head, *kept]))
    found = faults(monkeypatch, filled, tmp_path)
    assert found and all("the standing rule `%s` on the page `work`" % WAIVED in fault for fault in found)


def test_the_page_a_fault_is_planted_in_has_none_before(filled, monkeypatch):
    assert faults(monkeypatch, filled) == []


@pytest.mark.parametrize("drawn, planted, rule", [
    ("<title>", "<title></title><p hidden>", "document-title"),
    ("<html lang=", "<html data-was=", "html-has-lang"),
    ("<main>", '<main><img src="a.png">', "image-alt"),
    ("<main>", '<main><a href="/i1"></a>', "link-name"),
    ("<main>", '<main><p style="color:#ccc;background:#fff">faint</p>', "color-contrast"),
    ("<main>", "<main><button></button>", "button-name"),
])
def test_a_fault_planted_is_found(filled, monkeypatch, drawn, planted, rule):
    assert drawn in filled
    found = faults(monkeypatch, filled.replace(drawn, planted, 1))
    assert any("the standing rule `%s` on the page `work`" % rule in fault for fault in found), found


def test_each_waiver_is_of_a_rule_and_a_page_there_are():
    registry, channel = registry_file.read(ROOT, "web"), channel_file.read(ROOT, "web")
    for waiver in registry.waivers:
        assert waiver.reason and waiver.rule in registry.packs["axe-core"] and waiver.page in channel.pages
