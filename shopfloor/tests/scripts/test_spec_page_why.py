"""How the page of a requirement says why it is there (capability pages, i1576), which no requirement line says: its
reasons stand together under one heading, above its scenario and apart from what only names it, each once and escaped;
no reason of another requirement is among them; a job with no statement is named all the same; and a requirement with no
reason has no such heading."""
import html
import re

import pages_testing as P
import pages_why_testing as Y
import pytest
import spec_page_html
from plumbing import layout

HEADING = "<h2>Why it is here</h2>"


@pytest.fixture
def shop(tmp_path):
    Y.write(tmp_path)
    return tmp_path


def section(page):
    """The HTML of the one section that says why."""
    (found,) = re.findall(r'<section class="why">.*?</section>', page.html, re.DOTALL)
    assert HEADING in found
    return found


def words(markup):
    return " ".join(html.unescape(re.sub(r"<[^>]*>", " ", markup)).split())


def test_the_reasons_stand_together_above_the_scenario(shop):
    page = spec_page_html.opened(shop, Y.REQUIREMENT)
    why = section(page)
    assert [words(said) for said in re.findall(r"<p.*?</p>", why, re.DOTALL)] == [
        *("It serves the job %s : %s" % job for job in Y.JOBS.items()),
        "Brought by i1 The drawer opens <quietly>, in batch-4",
        *("The person said, in %s : %s" % quote for quote in Y.QUOTES.items()),
        *("It stands on %s : %s" % decision for decision in Y.DECISIONS.items()),
        "Reviewed in %s" % " , ".join(Y.REVIEWS)]
    assert "<the>" not in why and "<guest>" not in why
    assert page.html.index("</main>") < page.html.index(HEADING) < page.html.index("Its scenario") < page.html.index(
        "<h2>Named by</h2>")


def test_no_reason_of_another_requirement_is_among_them(shop):
    why = section(spec_page_html.opened(shop, Y.REQUIREMENT))
    assert not [name for name in Y.OTHERS if name in why]
    other = spec_page_html.opened(shop, Y.OTHER)
    assert other.told["jobs"] == [{"name": name, "statement": said} for name, said in Y.WASHED.items()]
    assert other.told["cites"] == [] and "batch-" not in section(other)


def test_a_retired_requirement_keeps_the_reasons_of_its_item(shop):
    page = spec_page_html.opened(shop, "kitchen#r5")
    assert page.told["jobs"] == [] and [one["name"] for one in page.told["cites"]] == [*Y.QUOTES, *Y.DECISIONS]


def test_a_job_the_product_does_not_hold_is_named(shop):
    layout.default(shop).product.unlink()
    page = spec_page_html.opened(shop, Y.OTHER)
    assert page.told["jobs"] == [{"name": "wash-up", "statement": None}]
    assert words(section(page)) == "Why it is here It serves the job wash-up"


def test_a_requirement_nothing_says_why_of_has_no_such_heading(tmp_path):
    P.write(tmp_path)
    assert HEADING not in spec_page_html.opened(tmp_path, "kitchen#r3").html
