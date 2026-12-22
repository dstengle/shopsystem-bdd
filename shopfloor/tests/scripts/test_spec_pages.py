"""The pages `shop work open` serves (capability pages, i1536), over HTTP as a browser reads them: the address printed
is the artifact's page and its links alone lead from a review to its batch, its item and the person's quote; every
word of an artifact's text is on its page, and a file's own HTML is shown and not run; the server answers a read of
this machine and nothing else, gives a file as it stands when it is asked for, and changes nothing. The links back
(i1539) lead from a requirement to the item that brought it and the person's words, are of the files as they stand, and
read again only what changed. Beside them, the mentions of a text: the longest name, an id of another context, a
capability's bare name; and the lines an item holds. The page of an artifact of most kinds is the front end's
(i1859, i1846): what it links is read off its data, and what it shows off the built app run."""
import html
import http.client
import json
import re
import shutil
import signal
import subprocess
import threading
from http.server import ThreadingHTTPServer

import front_end_testing
import pages_artifact_testing as A
import pages_testing as P
import pytest
import shop_run
import spec_page_app
import spec_page_html
import spec_page_names
import spec_page_server
import spec_pages
from plumbing import layout


@pytest.fixture
def shop(tmp_path):
    P.write(tmp_path)
    subprocess.run(["git", "init", "-q", "-b", "main"], cwd=tmp_path, check=True)
    P.commit(tmp_path)
    P.history(tmp_path)
    return tmp_path


@pytest.fixture
def served(shop):
    """`read(path, method=, host=)`: (the status, the HTML) the server of the shop answers."""
    with ThreadingHTTPServer((spec_page_server.HOST, 0), spec_page_server.handler(shop)) as serving:
        threading.Thread(target=serving.serve_forever, daemon=True).start()

        def read(path, method="GET", host=None):
            return asked(serving.server_port, path, method, host)
        read.address = "http://127.0.0.1:%d" % serving.server_port
        yield read
        serving.shutdown()


def asked(port, path, method="GET", host=None):
    talk = http.client.HTTPConnection("127.0.0.1", port, timeout=60)
    talk.request(method, path, headers={"Host": host} if host else {})
    answer = talk.getresponse()
    return answer.status, answer.read().decode()


def links(page):
    return {html.unescape(said): to for to, said in re.findall(r'<a href="([^"]*)">([^<]*)</a>', page)}


def item(read, name):
    """The data of the artifact `name`, an item or another the front end draws, which `read(path)` answers for its page."""
    status, given = read(A.address(name))
    assert status == 200 and 'id="root"' in read(spec_page_html.address(name))[1], name
    return json.loads(given)


def item_links(data):
    """{what a link of an item's page reads: its address}, of its connections and of what its text names."""
    linked = [(each["name"], each["opens"]) for each in data["connections"]]
    linked += [(each["shown"], each["opens"]) for each in data["mentions"]]
    return {said: spec_page_html.address(opens) for said, opens in linked if opens}


def item_back(data):
    """{a kind as a page says it: the names of the item's connections of it}, of an item that names nothing itself."""
    out = {}
    for each in data["connections"]:
        if each["kind"] == "Python file":      # what its own commits changed
            continue
        out.setdefault(spec_page_names.plural(each["kind"]), []).append(each["name"])
    return out


def words(text):
    return re.findall(r"\w+", text)


def shown(page):
    """The words a page shows of its header, fields and text."""
    return words(html.unescape(re.sub(r"<[^>]*>", " ", page.split("</nav>", 1)[1])))      # below every page's frame


def test_the_links_alone_lead_from_a_review_to_the_person_s_words(shop):
    started = shop_run.start("work", "--root", shop, "open", "review 1 of batch-4")
    try:
        address = started.stdout.readline().strip()
        port, path = re.fullmatch(r"http://127\.0\.0\.1:(\d+)(/.*)", address).groups()
        seen = [item(lambda at: asked(port, at), path[1:])]
        for name in ("batch-4", "i1", "quote-5"):
            assert item_links(seen[-1])[name] == "/" + name
            seen.append(item(lambda at: asked(port, at), name))
    finally:
        started.send_signal(signal.SIGINT)
    err = started.communicate(timeout=60)[1]
    assert "the drawer should" in seen[-1]["text"] and started.returncode == 0 and "Traceback" not in err, err


@pytest.mark.parametrize("held", P.HELD, ids=lambda h: h.name)
def test_a_page_shows_every_word_of_its_artifact(held, shop, served):
    if held.kind in spec_page_app.KINDS:
        return shows_every_word(held, served)
    status, page = served(spec_page_html.address(held.name))
    assert status == 200 and "%s</strong>" % held.name in page
    text = spec_pages.Shop(shop).find(held.name).text
    if "\nkind: capability\n" in text:      # so is the number of a group, and a job is a heading of its own (i1565)
        text = re.sub(r"(?m)^### \[g\d+\] |^serves:", "", text)
    assert not set(words(text)) - set(shown(page))
    assert not set(words("%s %s %s" % (held.kind, held.title, held.status or ""))) - set(shown(page))


def shows_every_word(held, served):
    """The same of a page the front end draws: its text and title drawn, its fields in the data its header opens to."""
    data = item(served, held.name)
    drawn = front_end_testing.drawn(served.address + spec_page_html.address(held.name))
    fields = [said for field in data["fields"] for said in [field["name"], *(v["said"] for v in field["values"])]]
    seen = set(words(" ".join([*drawn["pieces"], *fields])))
    assert not set(words(data["text"].replace("```text", "```"))) - seen - {"kind", "status"}   # a fence's language is markup
    assert not set(words("%s %s %s %s" % (held.artifact, held.kind, held.title, held.status or ""))) - seen


def test_the_html_of_a_file_is_shown_and_not_run(served):
    page = served("/kitchen%23r5")[1]
    assert "<loudly>" not in page and "&lt;loudly&gt;" in page
    assert "<script>alert(1)</script>" in front_end_testing.drawn(served.address + "/quote-5")["text"]
    assert "The drawer opens <quietly>" in front_end_testing.drawn(served.address + "/i1")["headings"]


def test_the_server_answers_a_read_of_this_machine_and_nothing_else(served):
    assert [served("/i1", method)[0] for method in ("POST", "PUT", "DELETE")] == [501] * 3
    assert served("/i1", "HEAD") == (200, "")
    assert served("/i1", host="elsewhere.example:80")[0] == 403
    assert served("/i1", host="localhost:9999")[0] == 200
    for path in ("/%20", "/i99", "/../../etc/passwd", "/..%2F..%2Fetc%2Fpasswd", "/%3Cb%3E"):
        status, page = served(path)
        assert status == 404 and "<b>" not in page, path


def test_a_page_is_made_from_the_file_as_it_stands(shop, served):
    lay = layout.default(shop)
    path, epic = lay.backlog / "b3.md", lay.epics / "6.md"
    shutil.rmtree(shop / ".git")        # no commit cites b3 and nothing names it: its links are its text's alone
    (lay.backlog / "i2.md").unlink()
    epic.write_text(epic.read_text().replace("[i1, b3]", "[i1]"))
    path.write_text(path.read_text().replace("Noted early.", "Noted again: see epic-6."))
    assert item_links(item(served, "b3")) == {"epic-6": "/epic-6"}


def back(page):
    """{a kind as the page says it: the names of its links back}, in order, {} of a page that has none."""
    _, _, shown = page.partition('<section class="back">')
    return {kind: list(links(some)) for kind, some in re.findall(r"<h3>(\w[\w-]*)</h3>\n(.*?)</ul>", shown, re.DOTALL)}


def test_the_links_alone_lead_from_a_requirement_to_the_person_s_words(served):
    page = served("/kitchen%23r2")[1]
    assert back(page) == {"items": ["i1", "i2"]} and "</a> The drawer opens &lt;quietly&gt;</li>" in page
    assert links(page)["i1"] == "/i1"
    linked = item_links(item(served, "i1"))
    assert linked["r2"] == "/kitchen%23r2"
    assert "the drawer should" in item(served, linked["quote-5"][1:])["text"]


def test_the_page_of_a_capability_leads_into_its_requirements(shop, served):
    page = served("/kitchen")[1]
    assert links(page)["A drawer is closed"] == "/kitchen%23r3" and "Built: 2 of 3 requirements" in page
    assert re.findall(r"<small class=\"id\">(r\d+)</small> <span class=\"unbuilt\">not built yet</span></h4>\n<p>When",
                      page) == ["r3"]
    assert "<strong>stir-soup</strong>: When the soup is hot" in page and "stir &lt;it&gt; in time" in page
    assert page.index("What the kitchen does.") < page.index("<details") < page.index("retired") < page.index(">A drawer opened")
    assert "unbuilt\"" not in served("/i1")[1] and back(served("/kitchen%23r3")[1]) == {}


def test_a_capability_opens_whatever_its_product_and_its_requirements(shop, served):
    lay = layout.default(shop)
    lay.product.write_text("jobs = 1\n")       # not of the product form
    path = lay.capability("kitchen")
    path.write_text(path.read_text().replace("serves: stir-soup", "serves: job/ex.com/prod/stir-soup, rest\ngraph: a.b"))
    page = served("/kitchen")[1]
    assert '<strong>rest</strong></p>' in page and "<p>graph: a.b</p>" in page
    assert [">%s</strong></h3>" % job in page for job in ("stir-soup", "rest")] == [True, True]
    lay.product.unlink()
    path.write_text(path.read_text().partition("## Behaviour")[0].replace("unbuilt: [r3]", "unbuilt: []"))
    page = served("/kitchen")[1]
    assert "It has no requirement." in page and "<th>unbuilt</th><td>none</td>" in page


def test_the_links_back_are_by_kind_apart_from_the_text(served):
    assert back(served("/kitchen%23r2")[1]) == {"items": ["i1", "i2"]}
    assert A.connected(item(served, "quote-5")) == {
        "items": ["i2"], "epics": ["epic-6"], "directives": ["directive-7"], "named by": ["i1"]}
    assert A.connected(item(served, "i2")) == {"quotes": ["quote-5"], "capabilities": ["kitchen"]}


def test_a_requirement_of_no_known_item_still_opens(shop, served):
    path = layout.default(shop).backlog / "b3.md"
    path.write_text(path.read_text() + "\n## Requirements\n\n### kitchen\n\n- [r3] When it rains, it pours.\n")
    status, page = served("/kitchen%23r3")      # b3 is an idea: the id of its line is another's since
    assert status == 200 and "Named by" not in page and "r3" not in item_links(item(served, "b3"))
    path.write_text(path.read_text().replace("status: idea", "status: delivered"))
    assert back(served("/kitchen%23r3")[1]) == {"items": ["b3"]}


def test_the_links_back_are_of_the_files_as_they_stand(shop, served):
    backlog = layout.default(shop).backlog
    assert item_back(item(served, "b3")) == {"items": ["i2"], "epics": ["epic-6"]}
    (backlog / "i99.md").write_text((backlog / "b3.md").read_text().replace("Noted early.", "As b3 says."))
    assert item_back(item(served, "b3")) == {"items": ["i2", "i99"], "epics": ["epic-6"]}
    assert item_back(item(served, "i99")) == {"items": ["i2"]}     # i2 named it before it was there
    (backlog / "i2.md").unlink()
    assert item_back(item(served, "b3")) == {"items": ["i99"], "epics": ["epic-6"]}
    (backlog / "i99.md").write_bytes(b"\xff")       # a file that cannot be read names nothing
    assert item_back(item(served, "b3")) == {"epics": ["epic-6"]}


def test_what_an_artifact_names_is_read_again_only_when_its_file_changed(shop):
    seen = []

    def noted(artifact):
        seen.append(artifact.name)
        return spec_page_html.noted(artifact)
    names = spec_page_names.Names(shop, noted)
    item = names.shop().find("i1")
    assert [a.name for a in names.back(item)] == ["i2", "epic-6", "batch-4"] and len(seen) == len(set(seen)) > 10
    del seen[:]
    names.back(item)
    assert seen == []
    path = layout.default(shop).backlog / "b3.md"
    path.write_text(path.read_text().replace("Noted early.", "Noted after i1."))
    assert [a.name for a in names.back(item)] == ["b3", "i2", "epic-6", "batch-4"] and seen == ["b3"]


def test_an_item_holds_the_lines_of_its_requirements_section():
    body = ["### a", "- [r1] no.", "## Requirements", "### a", "retired: [r9]", "- [r2] yes.", "```given", "- [r3] no.",
            "```", "### a model", "- [r4] no.", "### b-c", "- [r5] yes.", "## Notes", "- [r6] no."]
    assert spec_pages.held(body) == {5: "a#r2", 12: "b-c#r5"}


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
    old = "renumbered by work batch start: kitchen#g2 -> kitchen#g3, kitchen#r2 -> kitchen#r3,\nkitchen#r3 -> kitchen#r4"
    assert said(old) == [("kitchen#r3", "kitchen#r3"), ("kitchen#r4", "kitchen#r4")]        # each right of its arrow
    assert said(old + "\nkitchen#r2 -> i1") == [*said(old), ("kitchen#r2", "kitchen#r2"), ("i1", "i1")]
    assert said("kitchen#r2 -> kitchen#r3") == [("kitchen#r2", "kitchen#r2"), ("kitchen#r3", "kitchen#r3")]


def test_a_number_a_later_note_renumbers_again_is_no_link_and_no_link_back(shop):
    item = layout.located(shop).backlog / "b3.md"

    def named(notes):
        item.write_text(item.read_text().replace("Noted early.", notes))
        links = [link["for"] for link in spec_page_html.opened(shop, "b3").links]
        back = [name for name in ("kitchen#r2", "kitchen#r3", "kitchen#r4")
                if "b3" in [a.name for a in spec_page_html.opened(shop, name).back]]
        item.write_text(item.read_text().replace(notes, "Noted early."))
        return [name for name in links if name.startswith("kitchen")], back
    first, again = "renumbered by a: kitchen#r2 -> kitchen#r3", "renumbered by a: kitchen#r3 -> kitchen#r4"
    for between in ("\n", "\n\n", "\nReturned once.\n"):
        assert named(first + between + again) == (["kitchen#r4"], ["kitchen#r4"])
    assert named(again + "\n" + first) == (["kitchen#r4", "kitchen#r3"], ["kitchen#r3", "kitchen#r4"])   # none later
    assert named("Beside kitchen#r3.\n" + again) == (["kitchen#r3", "kitchen#r4"], ["kitchen#r3", "kitchen#r4"])


def test_the_markdown_the_files_use_is_rendered():
    class Nothing:
        def mentions(self, text, alone=False, later=""):
            return []
    write = spec_page_html.Writer(Nothing(), None).blocks
    assert write(["| a | b |", "|---|---|", "| 1 \\| 2 | `x` |"]) == (
        "<table>\n<tr><th>a</th><th>b</th></tr>\n<tr><td>1 | 2</td><td><code>x</code></td></tr>\n</table>")
    assert write(["- one", "  more", "", "- **two**", "  - three", "", "after"]) == (
        "<ul>\n<li>one\nmore</li>\n<li>two</li>\n</ul>\n<p>after</p>".replace(
            "<li>two</li>", "<li><strong>two</strong>\n<ul>\n<li>three</li>\n</ul></li>"))
    assert write(["````text", "```", "# x", "````", "> q", "3. c"]) == (
        '<pre>```\n# x</pre>\n<blockquote><p>q</p></blockquote>\n<ol>\n<li value="3">c</li>\n</ol>')
