"""The search as a browser reads it (capability pages, i1558): every page has one search box, which asks this server
with no script and which the pages' policy lets ask; from any page a few words lead to a requirement and to its item; a
wrong address gives its name back as a search, with the front page a link away; what was asked is shown escaped and
never run; and `shop work open --search` prints the address of the page of that search."""
import html
import re
import signal
import threading
from http.client import HTTPConnection
from http.server import ThreadingHTTPServer
from urllib.parse import urlencode

import pages_front_testing as F
import pages_testing as P
import pytest
import shop_run
import spec_page_search
import spec_page_server
from plumbing import layout

BOX = re.compile(r'<form class="search" role="search" action="(/)" method="get"><input type="search" name="(\w+)" '
                 r'value="([^"]*)"')
HOME = re.compile(r'<a class="home" href="([^"]*)">([^<]*)</a>')       # the link for the front page every page has
MENU = re.compile(r'<nav class="menu" aria-label="Shop">.*?</nav>', re.DOTALL)        # every page's menu, its links


@pytest.fixture
def shop(tmp_path):
    F.write(tmp_path)
    return tmp_path


@pytest.fixture
def served(shop):
    """`read(path, host=)`: (the status, the HTML, the headers) the server of the shop answers."""
    with ThreadingHTTPServer((spec_page_server.HOST, 0), spec_page_server.handler(shop)) as serving:
        threading.Thread(target=serving.serve_forever, daemon=True).start()
        yield lambda path, host=None: asked(serving.server_port, path, host)
        serving.shutdown()


def asked(port, path, host=None):
    talk = HTTPConnection("127.0.0.1", port, timeout=10)
    talk.request("GET", path, headers={"Host": host} if host else {})
    answer = talk.getresponse()
    return answer.status, answer.read().decode(), answer.headers


def search(page, phrase):
    """The address the search box of `page` asks for `phrase`, as a browser sends it."""
    action, name, _ = BOX.search(page).groups()
    return "%s?%s" % (action, urlencode({name: phrase}))


def holds(page):
    """What each search box of the page holds."""
    return [html.unescape(value) for _, _, value in BOX.findall(page)]


def test_every_page_has_one_search_box_that_the_policy_lets_ask(served):
    for path in ["/", "/epic-6", "/kitchen", "/kitchen%23r2", "/quote-5", "/batch-4/review-1", "/?search=", "/?search=drawer",
                 "/?search=zebra", "/no/such/page"]:
        _, page, headers = served(path)
        assert len(holds(page)) == 1 and "<script" not in page, path
        assert headers["Content-Security-Policy"].endswith("; form-action 'self'"), path
    assert holds(served("/i1", "elsewhere.example")[1]) == [""]


def test_every_page_links_the_front_page_by_the_shop_s_name_before_its_search_box(served, shop):
    for path in ["/", "/epic-6", "/kitchen", "/kitchen%23r2", "/quote-5", "/batch-4/review-1", "/epic-12",
                 "/utensils/spoon.py", "/?search=", "/?search=drawer", "/?search=zebra", "/no/such/page"]:
        page = served(path)[1]
        assert HOME.findall(page) == [("/", "Kitchen")], path
        content = page.index("<h1>" if "<h1>" in page else "<p>")
        assert HOME.search(page).start() < BOX.search(page).start() < content, path
    assert "<h1>prod</h1>" in served(HOME.search(served("/epic-6")[1]).group(1))[1]
    assert HOME.findall(served("/i1", "elsewhere.example")[1]) == [("/", "This shop")]     # another host is told no name
    index = layout.default(shop).index
    index.write_text(index.read_text().replace("# Kitchen", "# Pots & <pans>"))
    assert HOME.findall(served("/epic-6")[1]) == [("/", "Pots &amp; &lt;pans&gt;")]


def test_a_few_words_lead_from_any_page_to_the_requirement_and_its_item(served):
    for path in ("/", "/quote-5", "/no-such-page"):
        status, page, _ = served(search(served(path)[1], "spoon gives"))
        assert status == 200 and holds(page) == ["spoon gives"]
        assert '<span class="kind">requirement</span> <a href="/kitchen%23r2">kitchen#r2</a> A drawer opened gives' in page
        assert '<span class="kind">item</span> <a href="/i1">i1</a> The drawer opens &lt;quietly&gt;</li>' in page
        assert page.index('href="/kitchen%23r2"') < page.index('href="/i1"')     # its title before another's text


def test_a_wrong_address_offers_its_name_as_a_search_and_the_front_page(served):
    status, page, _ = served("/kitchen%20%22drawer%22")
    assert status == 404 and holds(page) == ['kitchen "drawer"'] and "is the name of no artifact" in page
    assert served(search(page, holds(page)[0]))[0] == 200
    front = re.search(r'<a href="([^"]*)">the front page</a>', page).group(1)
    assert "<h1>prod</h1>" in served(front)[1]


def test_what_is_searched_is_shown_and_never_run(served):
    for phrase in ('"><script>alert(2)</script>', "zebra & <b>"):
        page = served("/?" + urlencode({"search": phrase}))[1]
        assert holds(page) == [phrase] and "<p>no matches</p>" in page and "<script" not in page and "<b>" not in page


def test_a_search_of_no_words_gives_the_search_box_alone(served, shop):
    for phrase in ("", "  ", "?!"):
        page = MENU.sub("", served("/?" + urlencode({"search": phrase}))[1], count=1)
        assert holds(page) == [phrase] and "no matches" not in page and "<a " not in page
        assert spec_page_search.opened(shop, phrase).as_dict()["no_matches"] is False


def test_a_search_is_of_the_files_as_they_stand(served, shop):
    path = layout.default(shop).backlog / "b3.md"
    assert "no matches" in served("/?search=zebra")[1]
    path.write_text(path.read_text().replace("Noted early.", "Noted by a Zebra."))
    assert 'href="/b3"' in served("/?search=zebra")[1]
    path.write_bytes(b"\xff")       # a file that cannot be read matches nothing
    assert "no matches" in served("/?search=zebra")[1]


def test_the_command_prints_the_address_of_the_search(shop):
    started = shop_run.start("work", "--root", shop, "open", "--search", "spoon & gives")
    try:
        port, path = re.fullmatch(r"http://127\.0\.0\.1:(\d+)(/.*)", started.stdout.readline().strip()).groups()
        page = asked(port, path)[1]
    finally:
        started.send_signal(signal.SIGINT)
    err = started.communicate(timeout=20)[1]
    assert holds(page) == ["spoon & gives"] and 'href="/kitchen%23r2"' in page and "Traceback" not in err, err


@pytest.mark.parametrize("name", P.NOTHING[:2])
def test_a_name_refused_says_how_to_search_for_it(shop, name):
    started = shop_run.start("work", "--root", shop, "open", name)
    out, err = started.communicate(timeout=20)
    assert out == "" and "shop work open --search %s\n" % name in err and err.endswith("outcome: refused\n"), err
