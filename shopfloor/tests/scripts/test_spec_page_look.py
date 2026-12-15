"""The look of every page (i1595, direction D): each links the one shared stylesheet (spec_page_style), which the pages'
server gives and its policy lets load, and holds no style of its own; each holds the left menu, the shop's name over Work,
Product, Requirements, Goals and Decisions, with the search box beside the page; and the stylesheet holds direction D's
font, palette and segmented progress bar, in place of the rules the page modules kept of their own."""
import re
import threading
from http.client import HTTPConnection
from http.server import ThreadingHTTPServer

import pages_front_testing as F
import pytest
import spec_page_capability
import spec_page_code
import spec_page_front
import spec_page_search
import spec_page_server
import spec_page_style

PATHS = ["/", "/i1", "/kitchen", "/kitchen%23r2", "/quote-5", "/batch-4/review-1", "/?search=", "/?search=drawer",
         "/?search=zebra", "/no/such/page"]
MENU = re.compile(r'<nav class="menu" aria-label="Shop">(.*?)</nav>', re.DOTALL)
ENTRY = re.compile(r'<a class="m" href="([^"]+)"><svg aria-hidden="true"[^>]*>.*?</svg>([^<]+)</a>')


@pytest.fixture
def served(tmp_path):
    """`read(path, host=)`: (the status, the text, the headers) the server of the shop answers."""
    F.write(tmp_path)
    with ThreadingHTTPServer((spec_page_server.HOST, 0), spec_page_server.handler(tmp_path)) as serving:
        threading.Thread(target=serving.serve_forever, daemon=True).start()
        yield lambda path, host=None: asked(serving.server_port, path, host)
        serving.shutdown()


def asked(port, path, host=None):
    talk = HTTPConnection("127.0.0.1", port, timeout=10)
    talk.request("GET", path, headers={"Host": host} if host else {})
    answer = talk.getresponse()
    return answer.status, answer.read().decode(), answer.headers


def test_every_page_links_the_shared_stylesheet_and_holds_no_style_of_its_own(served):
    link = '<link rel="stylesheet" href="%s">' % spec_page_style.ADDRESS
    for path in PATHS:
        _, page, _ = served(path)
        assert page.count(link) == 1 and "<style" not in page and " style=" not in page, path
    assert served("/i1", "elsewhere.example")[1].count(link) == 1


def test_every_page_holds_the_menu_before_its_search_box(served):
    for path in PATHS:
        _, page, _ = served(path)
        menu = MENU.search(page)
        assert menu and '<a class="home" href="/">' in menu.group(1), path
        assert [shown for _, shown in ENTRY.findall(menu.group(1))] == [
            "Work", "Product", "Requirements", "Goals", "Decisions"], path
        assert menu.end() < page.index('<form class="search"'), path


def test_the_menu_s_entries_lead_to_pages_the_shop_has(served):
    _, page, _ = served("/")
    for address, shown in ENTRY.findall(MENU.search(page).group(1)):
        status, opened, _ = served(address.replace("&amp;", "&").partition("#")[0])
        assert status == 200, shown
        anchor = address.partition("#")[2]
        assert not anchor or 'id="%s"' % anchor in opened, shown


def test_the_server_gives_the_stylesheet_and_its_policy_lets_it_load(served):
    status, text, headers = served(spec_page_style.ADDRESS)
    assert status == 200 and text == spec_page_style.CSS
    assert headers["Content-Type"].startswith("text/css")
    for path in PATHS:
        policy = served(path)[2]["Content-Security-Policy"]
        assert "style-src 'self'" in policy and "unsafe-inline" not in policy, path


def test_the_stylesheet_holds_direction_d_s_font_palette_and_progress_bar():
    css = spec_page_style.CSS
    assert re.search(r"body\{[^}]*font:[^};]*Inter,", css)
    for colour in ("#f4f5f8", "#151a26", "#1d4ed8", "#dfe7fb", "#2c8a4b", "#4f74e8", "#d5d9e3"):
        assert colour in css, colour
    assert re.search(r"\.bar\{[^}]*display:flex", css) and re.search(r"\.bar span\{[^}]*flex:1", css)
    assert re.search(r"(?:^|\})nav\.menu\{", css, re.MULTILINE)


def test_no_page_module_keeps_style_rules_of_its_own():
    for module in (spec_page_code, spec_page_capability, spec_page_front, spec_page_search):
        assert not hasattr(module, "STYLE"), module.__name__
