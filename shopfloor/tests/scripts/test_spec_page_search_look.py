"""What the person reads of a search (capability pages, i1571): a word finds its other forms, an artifact the phrase names
or titles stands first, the others under a heading for each kind with how many of it were found, the first of many shown
and the rest folded, what is retired after what is live and marked, and a name too long for a file is the name of nothing."""
import re
import threading
from http.client import HTTPConnection
from http.server import ThreadingHTTPServer
from urllib.parse import quote, urlencode

import pages_front_testing as F
import pages_testing as P
import pytest
import spec_page_search
import spec_page_server
from plumbing import layout
from spec_page_search_words import forms, holding

SECTION = re.compile(r"<h2>(.*?) \((\d+)\)</h2>\n(.*?)</section>", re.DOTALL)
LINK = re.compile(r'<li><span class="kind">[^<]*</span> <a href="[^"]*">([^<]*)</a>')
LONG = "a" * 300


@pytest.fixture
def shop(tmp_path):
    F.write(tmp_path)
    return tmp_path


def item(root, number, title, notes="Nothing."):
    layout.default(root).backlog.joinpath("i%d.md" % number).write_text(
        "---\nid: item/%s/i%d\nkind: item\nstatus: idea\n---\n\n# %s\n\n## Notes\n\n%s\n" % (
            P.CONTEXT, number, title, notes))


def found(root, phrase):
    return [result["for"] for result in spec_page_search.opened(root, phrase).as_dict()["results"]]


def sections(root, phrase):
    """[(the heading, how many it says, the artifacts under it)] of the page of the search."""
    return [(kind, int(count), LINK.findall(listed))
            for kind, count, listed in SECTION.findall(spec_page_search.opened(root, phrase).html)]


@pytest.mark.parametrize("same", [
    ("remove", "removes", "removed", "removing"), ("note", "notes", "noted", "noting"),
    ("entry", "entries"), ("retry", "retries", "retried", "retrying"), ("match", "matches", "matched", "matching"),
    ("stop", "stops", "stopped", "stopping"), ("submit", "submits", "submitted", "submitting"),
    ("status", "statuses"), ("open", "opens", "opened", "opening"), ("agree", "agrees", "agreed", "agreeing"),
    ("class", "classes"), ("cache", "caches", "cached", "caching"), ("type", "types", "typed", "typing")])
def test_a_word_finds_each_of_its_forms(same):
    for word in same:
        for other in same:
            assert holding([word])("It is %s, then." % other.upper()), (word, other)


@pytest.mark.parametrize("word, text", [
    ("graph", "paragraph paragraphs graphic"), ("notes", "not"), ("noted", "not"), ("used", "us"), ("status", "statu"),
    ("string", "str"), ("hoping", "hop"), ("draw", "drawer"), ("run", "runs running"), ("i12", "i1 i123 i12s"),
    ("2026", "20261"), ("kitchen#r2", "kitchen#r22"), ("graph-runner", "graph-runners"), ("this", "thi")])
def test_a_word_finds_no_other_word(word, text):
    assert not holding([word])(text)


def test_only_a_word_of_four_letters_or_more_has_forms():
    for word in ("run", "i1234", "1234", "graph-runner", "kitchen#r2"):
        assert forms(word) == [word]


def test_a_search_finds_a_word_in_its_other_forms(shop):
    item(shop, 20, "Removing a spoon")
    item(shop, 21, "Another", "The cook removes it.")
    for phrase in ("remove", "removed", "REMOVES", "removing"):
        assert found(shop, phrase) == ["i20", "i21"], phrase


def test_what_the_phrase_names_or_titles_stands_first(shop):
    lay = layout.default(shop)
    F._capability(lay, "soup-stove", (("retired", "[]"), ("unbuilt", "[]")))
    item(shop, 20, "Soup stove of the kitchen")
    item(shop, 21, "The kettle sings")
    item(shop, 22, "Kettle", "See the kettle sings, of soup-stove.")
    for phrase in ("soup stove", "Soup  Stove", "soup-stove"):
        assert found(shop, phrase)[0] == "soup-stove", phrase
    assert found(shop, "the KETTLE sings")[0] == "i21"
    assert found(shop, "drawers are oiled")[0] == "design-decision/drawers-are-oiled"     # before the item that says it
    assert found(shop, "batch 4")[0] == "batch-4"
    page = spec_page_search.opened(shop, "drawers are oiled").html
    assert LINK.findall(page)[0] == "design-decision/drawers-are-oiled"
    assert page.index("design-decision/drawers-are-oiled</a>") < page.index("<h2>")


def test_the_results_stand_under_their_kinds_with_how_many(shop):
    item(shop, 20, "Of no such thing", "A drawer.")
    item(shop, 21, "Of a drawer")
    P.code(shop, "utensils/drawer.py", "# the drawer")
    P.subprocess.run(["git", "init", "-q"], cwd=shop, check=True)
    P.commit(shop)
    listed = sections(shop, "drawer")
    kinds = [kind for kind, _, _ in listed]
    assert kinds == ["Capabilities", "Requirements", "Items", "Epics", "Batches", "Design-decisions", "Directives",
                     "Quotes", "Reviews", "Handoffs", "Python files"]
    assert all(count == len(names) for _, count, names in listed)
    items = dict((kind, names) for kind, _, names in listed)["Items"]
    assert items == ["i1", "i21", "i2", "i20"]      # those titled by the word, then those whose text holds it
    assert [name for _, _, names in listed for name in names] == found(shop, "drawer")


def test_a_kind_of_many_shows_the_first_and_folds_the_rest(shop):
    for count, folded in ((20, 0), (25, 5)):
        for number in range(100, 100 + count):
            item(shop, number, "A kettle")
        ((kind, said, names),) = sections(shop, "kettle")
        page = spec_page_search.opened(shop, "kettle").html
        assert (kind, said, names) == ("Items", count, ["i%d" % n for n in range(100, 100 + count)])
        shown, _, rest = page.partition("<details>")
        assert len(LINK.findall(shown)) == 20 and len(LINK.findall(rest)) == folded
        assert ("<summary>%d more</summary>" % folded in rest) == bool(folded)


def test_what_is_retired_stands_after_what_is_live_and_is_marked(shop):
    (listed,) = [names for kind, _, names in sections(shop, "person") if kind == "Requirements"]
    assert listed == ["kitchen#r2", "kitchen#r3", "kitchen#r4", "kitchen#r5"]
    (listed,) = [names for kind, _, names in sections(shop, "slammed") if kind == "Requirements"]
    assert listed == ["kitchen#r5"]
    lines = [line for line in spec_page_search.opened(shop, "person").html.splitlines() if "kitchen%23" in line]
    assert [">retired</span>" in line for line in lines] == [False, False, False, True]
    (line,) = [line for line in spec_page_search.opened(shop, "cellar").html.splitlines()
               if '">cellar</a>' in line and "Cellar" in line][:1]
    assert ">retired</span>" in line


def test_a_retired_requirement_titled_by_the_word_stands_after_a_live_one_that_is_not(shop):
    at = layout.default(shop).capability("kitchen")
    at.write_text(at.read_text().replace("shall keep the key.", "shall keep the slammed key."))
    (listed,) = [names for kind, _, names in sections(shop, "slammed") if kind == "Requirements"]
    assert listed == ["kitchen#r4", "kitchen#r5"]


def test_a_name_too_long_for_a_file_is_the_name_of_nothing(shop):
    assert found(shop, LONG) == [] and found(shop, " ".join(["word"] * 90)) == []
    with ThreadingHTTPServer((spec_page_server.HOST, 0), spec_page_server.handler(shop)) as serving:
        threading.Thread(target=serving.serve_forever, daemon=True).start()
        answers = []
        for path in ("/" + LONG, "/" + LONG + quote("#r2"), "/?" + urlencode({"search": LONG})):
            talk = HTTPConnection(spec_page_server.HOST, serving.server_port, timeout=10)
            talk.request("GET", path)
            answer = talk.getresponse()
            answers.append((answer.status, answer.read().decode()))
        serving.shutdown()
    assert [status for status, _ in answers] == [404, 404, 200]
    assert "is the name of no artifact" in answers[0][1] and "<p>no matches</p>" in answers[2][1]
