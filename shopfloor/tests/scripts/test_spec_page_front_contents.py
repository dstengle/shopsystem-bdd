"""The way from the top of the front page to each of its sections (i1581): one line of links, straight under what the page
says of the product, to the sections that are on the page, in their order, each section's heading with the id its link
names; a capability's purpose straight under its name and its counts; and nothing of it in what `--json` gives."""
import re

import pages_front_testing as F
import pytest
import spec_page_front
import spec_page_style
from plumbing import layout

LINKS = [("what-it-is-for", "What it is for"), ("what-it-does", "What it does"), ("in-flight", "In flight"),
         ("what-changed-recently", "What changed recently")]


@pytest.fixture
def shop(tmp_path):
    F.write(tmp_path)
    return tmp_path


def contents(page):
    """(the HTML before the page's one line of links, [(the id a link names, what it reads)], the HTML after it)."""
    before, line, after = re.fullmatch(r'(.*)<nav class="contents"[^>]*>(.*?)</nav>(.*)', page, re.DOTALL).groups()
    assert '<nav class="contents"' not in before
    return before, re.findall(r'<a href="#([^"]*)">([^<]*)</a>', line), after


def headings(page):
    """[(its id, what it reads)] of the headings of the page's sections, in order."""
    return re.findall(r'<h2 id="([^"]*)">([^<]*)</h2>', page)


def test_the_links_stand_under_the_product_and_name_each_section_in_order(shop):
    page = spec_page_front.opened(shop).html
    before, links, after = contents(page)
    assert links == LINKS == headings(after) and page.count("<h2") == len(LINKS)
    assert before.endswith("<p>For the cook, the guest</p>\n") and "<main>" in after


def test_a_section_that_is_not_on_the_page_has_no_link(shop):
    layout.default(shop).product.write_text('id = "ex.com/prod"\npurpose = "A meal."\n')
    before, links, after = contents(spec_page_front.opened(shop).html)
    assert before.endswith('<p class="purpose">A meal.</p>\n') and links == LINKS[1:] == headings(after)


def test_with_no_product_the_links_stand_under_the_words_that_say_so(tmp_path):
    F.write(tmp_path, product=False)
    before, links, after = contents(spec_page_front.opened(tmp_path).html)
    assert before.endswith("<p>In this shop no product is described yet.</p>\n")
    assert links == LINKS[1:] == headings(after)


def test_an_empty_shop_has_the_links_too(tmp_path):
    _, links, after = contents(spec_page_front.opened(tmp_path).html)
    assert links == LINKS[1:] == headings(after)


def test_a_purpose_follows_its_capability_with_no_empty_line_between(shop):
    page = spec_page_front.opened(shop).html
    assert ('<span class="count">2 of 3 built</span> <span class="unbuilt">1 not built yet</span>\n'
            '<div class="what"><p>What the kitchen does.</p></div>') in page
    assert ".what>*{margin:0}" in spec_page_style.CSS and spec_page_style.ADDRESS in page


def test_the_links_within_the_page_are_not_in_the_json_reply(shop):
    given = spec_page_front.opened(shop).as_dict()
    assert set(given) == {"kind", "title", "product", "product_unread", "no_product", "home", "work",
                          "search_box", "capabilities", "merged", "links"}
    assert given["links"] and all({"for", "opens", "kind", "title"} <= set(link) for link in given["links"])
    assert not any("#" in link["opens"] for link in given["links"])
