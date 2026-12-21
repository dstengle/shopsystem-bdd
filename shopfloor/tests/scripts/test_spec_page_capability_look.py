"""How the page of a capability is arranged (capability pages, i1565), which no requirement line says: each job is a
heading said once over the requirements that serve it, those that serve none after them, and a requirement that serves
two stands under the first and names the other; the whole title of a requirement is the link to its page, its id small
after it; no heading of an empty section and no bracketed id is drawn; and the link after `It replaced` opens the
requirement's own address, also where its words are lost. What `--json` gives is in the order of the file all the same."""
import html
import re
from urllib.parse import unquote

import pages_testing as P
import pytest
import spec_page_html
from plumbing import layout

REST = "When the day is done, the cook wants a seat, so they can rest."
REQUIREMENTS = [("serves: stir-soup", "r2", "A spoon is given"), ("", "r3", "A drawer is closed"),
                ("serves: rest, stir-soup", "r4", "A `stool` is kept as batch-4 says"),
                ("serves: job/ex.com/prod/stir-soup\ngraph: a.b", "r7", "A pot is stirred")]


@pytest.fixture
def shop(tmp_path):
    P.write(tmp_path)
    return tmp_path


def behaviour(shop, requirements, after=""):
    """The capability written with the requirements `requirements`, and the text `after` them."""
    path = layout.default(shop).capability("kitchen")
    path.write_text(path.read_text().partition("## Behaviour")[0] + "## Behaviour\n" + "\n".join(
        "### [%s] %s\nWhen asked, the kitchen service shall act on %s.\n%s" % (
            ident, title, ident, serves and serves + "\n") for serves, ident, title in requirements) + after)


def opened(shop, name="kitchen"):
    return spec_page_html.opened(shop, name)


def words(markup):
    return " ".join(html.unescape(re.sub(r"<[^>]*>", " ", markup)).split())


def headings(page):
    """[(the level, the words)] of the headings the page has in its main part."""
    return [(int(level), words(said)) for level, said in re.findall(
        r"<h(\d)[^>]*>(.*?)</h\1>", page.html.partition("<main>")[2].partition("</main>")[0], re.DOTALL)]


def two_jobs(shop):
    product = layout.default(shop).product
    product.write_text(product.read_text() + '\n[jobs."rest"]\nactors = ["the cook"]\nstatement = "%s"\nneeds = []\n' % REST)
    behaviour(shop, REQUIREMENTS)
    return opened(shop)


def test_each_job_is_said_once_over_the_requirements_that_serve_it(shop):
    page = two_jobs(shop)
    assert headings(page) == [
        (2, "Purpose"), (2, "Behaviour"),
        (3, "stir-soup : " + P.JOBS["stir-soup"]), (4, "A spoon is given r2"), (4, "A pot is stirred r7"),
        (3, "rest : " + REST), (4, "A stool is kept as batch-4 says r4"),
        (3, "Serving no job"), (4, "A drawer is closed r3 not built yet")]
    for statement in (REST, P.JOBS["stir-soup"]):
        assert page.html.count(html.escape(statement)) == 1
    assert "serves:" not in page.html and "<p>graph: a.b</p>" in page.html


def test_a_requirement_of_two_jobs_stands_under_the_first_and_names_the_other(shop):
    page = two_jobs(shop)
    assert page.html.count("shall act on r4.") == 1
    under = page.html.partition("is kept as batch-4 says")[2].partition("</section>")[0]
    assert "Also serves the job stir-soup" in words(under)


def test_a_job_whose_requirements_all_stand_under_another_says_where_they_are(shop):
    behaviour(shop, [("serves: stir-soup, rest", "r2", "A spoon is given")])
    page = opened(shop)
    assert headings(page)[2:] == [(3, "stir-soup : " + P.JOBS["stir-soup"]), (4, "A spoon is given r2"), (3, "rest")]
    assert re.search(r'Served too by <a href="/kitchen%23r2">A spoon is given</a>, under stir-soup', page.html)


def test_with_no_job_served_the_requirements_stand_as_they_are(shop):
    behaviour(shop, [REQUIREMENTS[1]])
    page = opened(shop)
    assert headings(page) == [(2, "Purpose"), (2, "Behaviour"), (3, "A drawer is closed r3 not built yet")]


def test_the_whole_title_is_the_link_and_the_id_stands_after_it(shop):
    page = two_jobs(shop)
    assert '<a href="/kitchen%23r2">A spoon is given</a> <small class="id">r2</small>' in page.html
    assert '<a href="/kitchen%23r4">A <code>stool</code> is kept as batch-4 says</a>' in page.html
    assert "<p>When asked, the kitchen service shall act on r2.</p>" in page.html
    assert '<a href="/batch-4">batch-4</a>' in page.html        # what a title names is a link still, beside it
    assert not re.search(r"<a [^>]*>(?:(?!</a>).)*<a ", page.html, re.DOTALL)


def test_the_requirements_each_have_their_link_and_their_mark(shop):
    page = opened(shop)
    assert '<h4><a href="/kitchen%23r3">A drawer is closed</a> <small class="id">r3</small>' in page.html
    assert re.findall(r'<h4><a href="/kitchen%23r\d">[^<]*</a> <small class="id">(r\d)</small>( <span class="unbuilt">)?',
                      page.html) == [("r2", ""), ("r3", ' <span class="unbuilt">'), ("r4", "")]


def test_a_requirement_whose_jobs_stand_below_its_line_has_its_link_and_its_mark(shop):
    path = layout.default(shop).capability("kitchen")
    path.write_text(path.read_text().partition("### [r2]")[0] + "### [r2] A spoon is given\nWhen asked, the kitchen "
                    "service shall act on r2.\nserves: stir-soup\n\n### [r3] A drawer is closed\nWhen closed, no.\n")
    page = opened(shop)
    assert headings(page)[2:] == [(3, "stir-soup : " + P.JOBS["stir-soup"]), (4, "A spoon is given r2"),
                                  (3, "Serving no job"), (4, "A drawer is closed r3 not built yet")]
    assert '<a href="/kitchen%23r2">A spoon is given</a> <small class="id">r2</small>' in page.html
    assert "<p>When asked, the kitchen service shall act on r2.</p>" in page.html
    said = page.as_dict()
    assert [link["for"] for link in said["links"]] == ["kitchen#r2", "kitchen#r3"]
    assert said["unbuilt_marks"] == [{"for": "kitchen#r3"}]


def test_no_heading_of_an_empty_section_is_drawn(shop):
    behaviour(shop, REQUIREMENTS[:1],"\n## Terms\n\n```text\n## not a section\n```\n\n## Moved\n\n### Away\n\n## Dropped\n\n")
    page = opened(shop)
    assert [said for level, said in headings(page) if level == 2] == ["Purpose", "Behaviour", "Terms"]
    assert "## not a section" in page.html and "Away" not in page.html
    behaviour(shop, [])
    assert headings(opened(shop)) == [(2, "Purpose")]


def test_no_bracketed_id_is_drawn(shop):
    for page in (opened(shop), two_jobs(shop)):
        assert not re.search(r"\[[gr]\d+\]", page.html.partition("</details>")[2])      # its fields are as the file has them


def test_what_json_gives_is_in_the_order_of_the_file(shop):
    page = two_jobs(shop).as_dict()
    assert [link["for"] for link in page["links"]] == ["kitchen#r2", "kitchen#r3", "batch-4", "kitchen#r4", "kitchen#r7"]
    assert [job["name"] for job in page["jobs"]] == ["stir-soup", "rest"]
    assert page["unbuilt_marks"] == [{"for": "kitchen#r3"}]


def test_the_link_after_it_replaced_says_the_requirement_is_retired_where_its_words_are_lost(shop):
    page = opened(shop, "kitchen#r2")       # no repository: git holds no word of kitchen#r1
    to = re.search(r'It replaced <a href="/([^"]*)">kitchen#r1</a>', page.html)
    assert to and "kitchen#r1 is retired." in opened(shop, unquote(to.group(1))).html
    assert {"for": "kitchen#r1", "opens": "kitchen"} in page.links
