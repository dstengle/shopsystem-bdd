"""The pages `shop work open` serves (capability pages, i1536), over HTTP as a browser reads them: the address printed
is the artifact's page and its links alone lead from a review to its batch, its item and the person's quote; every
word of an artifact's text is on its page, and a file's own HTML is shown and not run; the server answers a read of
this machine and nothing else, gives a file as it stands when it is asked for, and changes nothing. Beside them, the
mentions of a text: the longest name, an id of another context, a capability's bare name."""
import html
import http.client
import re
import signal
import threading
from http.server import ThreadingHTTPServer

import pages_testing as P
import pytest
import shop_run
import spec_page_html
import spec_page_server
import spec_pages
from plumbing import layout


@pytest.fixture
def shop(tmp_path):
    P.write(tmp_path)
    return tmp_path


@pytest.fixture
def served(shop):
    """`read(path, method=, host=)`: (the status, the HTML) the server of the shop answers."""
    with ThreadingHTTPServer((spec_page_server.HOST, 0), spec_page_server.handler(shop)) as serving:
        threading.Thread(target=serving.serve_forever, daemon=True).start()

        def read(path, method="GET", host=None):
            return asked(serving.server_port, path, method, host)
        yield read
        serving.shutdown()


def asked(port, path, method="GET", host=None):
    talk = http.client.HTTPConnection("127.0.0.1", port, timeout=10)
    talk.request(method, path, headers={"Host": host} if host else {})
    answer = talk.getresponse()
    return answer.status, answer.read().decode()


def links(page):
    return dict((html.unescape(said), to) for to, said in re.findall(r'<a href="([^"]*)">([^<]*)</a>', page))


def words(text):
    return re.findall(r"\w+", text)


def shown(page):
    """The words a page shows of its header, fields and text."""
    return words(html.unescape(re.sub(r"<[^>]*>", " ", page.split("<body>")[1])))


def test_the_links_alone_lead_from_a_review_to_the_person_s_words(shop):
    started = shop_run.start("work", "--root", shop, "open", "review 1 of batch-4")
    try:
        address = started.stdout.readline().strip()
        port, path = re.fullmatch(r"http://127\.0\.0\.1:(\d+)(/.*)", address).groups()
        seen = [asked(port, path)[1]]
        for name in ("batch-4", "i1", "quote-5"):
            status, page = asked(port, links(seen[-1])[name])
            assert status == 200, name
            seen.append(page)
    finally:
        started.send_signal(signal.SIGINT)
    out, err = started.communicate(timeout=20)
    assert "the drawer should" in seen[-1] and started.returncode == 0 and "Traceback" not in err, err


@pytest.mark.parametrize("held", P.HELD, ids=lambda h: h.name)
def test_a_page_shows_every_word_of_its_artifact(held, shop, served):
    status, page = served(spec_page_html.address(held.name))
    assert status == 200 and "%s</strong>" % held.name in page
    text = spec_pages.Shop(shop).find(held.name).text.replace("```text", "```")     # a fence's language is markup
    assert not set(words(text)) - set(shown(page))
    assert not set(words("%s %s %s" % (held.kind, held.title, held.status or ""))) - set(shown(page))


def test_the_html_of_a_file_is_shown_and_not_run(served):
    page = served("/quote-5")[1]
    assert "<script" not in page and "&lt;script&gt;alert(1)" in page
    assert "<h1>The drawer opens &lt;quietly&gt;</h1>" in served("/i1")[1]


def test_the_server_answers_a_read_of_this_machine_and_nothing_else(served):
    assert [served("/i1", method)[0] for method in ("POST", "PUT", "DELETE")] == [501] * 3
    assert served("/i1", "HEAD") == (200, "")
    assert served("/i1", host="elsewhere.example:80")[0] == 403
    assert served("/i1", host="localhost:9999")[0] == 200
    for path in ("/", "/i99", "/../../etc/passwd", "/..%2F..%2Fetc%2Fpasswd", "/%3Cb%3E"):
        status, page = served(path)
        assert status == 404 and "<b>" not in page, path


def test_a_page_is_made_from_the_file_as_it_stands(shop, served):
    path = layout.default(shop).backlog / "b3.md"
    path.write_text(path.read_text().replace("Noted early.", "Noted again: see epic-6."))
    assert links(served("/b3")[1]) == {"epic-6": "/epic-6"}


def test_the_mentions_of_a_text(shop):
    held = spec_pages.Shop(shop)

    def said(text, alone=False):
        return [(text[a:b], found.name) for a, b, found in held.mentions(text, alone)]
    assert said("decisions\n0009, batch-4-i1, xi1, i12 and i1.") == [
        ("decisions\n0009", "design-decision/drawers-are-oiled"), ("i1", "i1")]
    assert said("quote/ex.com/prod/ctx/quote-5, quote/else.com/prod/ctx/quote-5") == [
        ("quote/ex.com/prod/ctx/quote-5", "quote-5")]
    assert said("the kitchen, the capability kitchen, the kitchen capability") == [("kitchen", "kitchen")] * 2
    assert (said("kitchen"), said("kitchen", alone=True)) == ([], [("kitchen", "kitchen")])


def test_the_markdown_the_files_use_is_rendered():
    class Nothing:
        def mentions(self, text, alone=False):
            return []
    write = spec_page_html.Writer(Nothing(), None).blocks
    assert write(["| a | b |", "|---|---|", "| 1 \\| 2 | `x` |"]) == (
        "<table>\n<tr><th>a</th><th>b</th></tr>\n<tr><td>1 | 2</td><td><code>x</code></td></tr>\n</table>")
    assert write(["- one", "  more", "", "- **two**", "  - three", "", "after"]) == (
        "<ul>\n<li>one\nmore</li>\n<li>two</li>\n</ul>\n<p>after</p>".replace(
            "<li>two</li>", "<li><strong>two</strong>\n<ul>\n<li>three</li>\n</ul></li>"))
    assert write(["````text", "```", "# x", "````", "> q", "3. c"]) == (
        '<pre>```\n# x</pre>\n<blockquote><p>q</p></blockquote>\n<ol>\n<li value="3">c</li>\n</ol>')
