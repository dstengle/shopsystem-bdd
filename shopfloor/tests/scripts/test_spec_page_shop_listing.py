"""`shop work listing shop` (i1867) beyond its scenarios (r131-r133): the browser's search and the terminal's find the same
artifacts, the records among them; what is given of a word that stands in an artifact's fields alone; the whole shop
listed with no search phrase; a long answer given in parts; and a file that cannot be read said."""
import json

import pages_parts_testing as parts
import pages_shop_listing_testing as P
import pytest
import shop_run
import spec_page_search
from plumbing import layout
from spec_page_search_words import around


@pytest.fixture
def shop(tmp_path):
    P.write(tmp_path)
    return tmp_path


def listed(root, *words):
    done = shop_run.run("work", "listing", "shop", *words, cwd=root)
    assert done.outcome == "returned", done.stderr
    return done.stdout


@pytest.mark.parametrize("phrase", [P.PHRASE, "drawer", "drawers are oiled", "i1", "2026-12-15-kettles", "batch 4"])
def test_the_browser_and_the_terminal_find_the_same(shop, phrase):
    page = spec_page_search.opened(shop, phrase).as_dict()["results"]
    found = P.read(listed(shop, "--search", phrase))
    assert sorted((a["for"], a["kind"], a["title"]) for a in page) == sorted(line[:3] for line in found)


def test_the_nearest_stand_first_and_those_equally_near_as_the_page_has_them(shop):
    assert P.read(listed(shop, "--search", P.PHRASE)) == [(a.name, a.kind, a.title, a.passage) for a in P.FOUND]


def test_the_page_of_a_search_gives_the_records_under_their_headings(shop):
    page = spec_page_search.opened(shop, P.PHRASE).html
    assert "<h2>Records (2)</h2>" in page and "<h2>Measurements (1)</h2>" in page


def test_a_word_in_the_fields_alone_is_given_with_the_words_around_it(shop):
    (quote,) = [line for line in P.read(listed(shop, "--search", "drawer m1")) if line[0] == "quote-5"]
    assert "drawer" in quote[3]         # its own words before its fields
    (found,) = P.read(listed(shop, "--search", "epic-9 started"))
    assert found[0] == "epic-9" and "status: started" in found[3]


def test_with_no_words_to_search_the_whole_shop_is_listed(shop):
    lines = P.read(listed(shop))
    names = [line[0] for line in lines]
    assert {"i1", "kitchen", "kitchen#r2", "quote-5", *(found.name for found in P.FOUND)} <= set(names)
    assert len(names) == len(set(names)) and not any(line[3] for line in lines)
    assert P.read(listed(shop, "--search", "?!")) == lines


def test_a_long_answer_is_given_in_parts_that_keep_the_search(tmp_path):
    parts.write(tmp_path)
    notice = parts.NOTICE.search(listed(tmp_path, "--search", "cupboard painted"))
    assert notice[3] == "shop work listing shop --search 'cupboard painted' --part 2"


def test_json_gives_the_answer_as_one_object(shop):
    said = json.loads(listed(shop, "--search", "zebra", "--json"))["content"]
    assert (said["text"], said["next"]) == ("no matches\n", None)


def test_a_file_that_cannot_be_read_is_said(shop):
    (layout.default(shop).quotes / "7.md").write_bytes(b"\xff\xfe")
    said = "quote-7  -  (its file cannot be read)"
    assert listed(shop).splitlines()[-1] == said
    assert listed(shop, "--search", "zebra").splitlines() == ["no matches", said]


@pytest.mark.parametrize("text, passage", [
    ("", ""), ("nothing here", ""), ("Kettles", "Kettles"), ("a b c\nkettle d e f", "…b c kettle d e…"),
    ("a kettle b", "a kettle b"), ("ß ß ß (kettle) ß", "…ß ß (kettle) ß"), ("paragraph kettledrum", "")])
def test_a_passage_is_the_words_around_the_first_place(text, passage):
    assert around(["zebra", "kettle"], 2)(text) == passage
