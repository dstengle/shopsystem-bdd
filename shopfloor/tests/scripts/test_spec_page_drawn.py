"""How the pages are drawn where they were seen to break in a browser (capability pages, i1579), which no requirement line
says: the page of an epic does not name below an item it lists, its `--json` reply keeping every link back; in a table no
id and no status is broken over two lines; each kind's heading is its plural; the code of a Python file, and a table wider
than the page, scroll in a box of their own; and the pages' server and the forward's say nothing of a read."""
import html
import inspect
import re
import subprocess

import pages_epic_testing as E
import pages_testing as P
import pytest
import request_forward
import spec_page_html
import spec_page_names
import spec_page_server
from plumbing import layout
from spec_page_shell import whole
from spec_page_style import CSS as STYLE


@pytest.fixture
def shop(tmp_path):
    E.write(tmp_path)
    return tmp_path


def opened(shop, name):
    return spec_page_html.opened(shop, name)


def rule(selector):
    """What the style of every page says of `selector`, its last rule."""
    return re.findall(r"(?:^|[}\n])%s\{([^}]*)\}" % re.escape(selector), STYLE)[-1]


def kept(page):
    """The texts of a page that are never broken over two lines."""
    return [html.unescape(re.sub(r"<[^>]*>", "", said))
            for said in re.findall(r'<span class="(?:whole|status)">(.*?)</span>', page.html)]


def test_an_epic_names_below_only_what_it_does_not_list(shop):
    for name in ("i21", E.OUTSIDE):
        path = layout.default(shop).backlog / ("%s.md" % name)
        path.write_text(path.read_text() + "\n## Notes\n\nIt is of %s.\n" % E.EPIC)
    page = opened(shop, E.EPIC)
    below = page.html.partition('<section class="back">')[2]
    assert 'href="/%s"' % E.OUTSIDE in below and 'href="/i21"' not in below
    assert page.html.count('href="/i21"') == 1
    assert [link["for"] for link in page.as_dict()["links_back"]] == ["i21", E.OUTSIDE]


def test_an_epic_named_by_its_items_alone_has_no_such_section(shop):
    path = layout.default(shop).backlog / "i21.md"
    path.write_text(path.read_text() + "\n## Notes\n\nIt is of %s.\n" % E.EPIC)
    page = opened(shop, E.EPIC)
    assert "Named by" not in page.html and page.as_dict()["links_back"]


def test_the_ids_and_statuses_of_an_epic_s_table_are_kept_whole(shop):
    E.epic(shop, [*E.ITEMS, "i99"])
    said = kept(opened(shop, E.EPIC))
    for name, status in E.ITEMS.items():
        assert name in said and status in said
    assert "i99" in said        # one the shop does not hold
    assert "white-space:nowrap" in rule(".whole,.status")


def test_the_ids_and_statuses_of_any_other_table_are_kept_whole(shop):
    said = kept(opened(shop, "batch-4"))
    assert {"t1", "i1", "done", "batch-4-i1", "merged"} <= set(said)        # its tasks' table and its fields
    assert "quote-5" in " ".join(kept(opened(shop, "epic-6")))


@pytest.mark.parametrize("name", ["quote-5", "design-decision/drawers-are-oiled", "kitchen"])
def test_the_id_among_the_fields_of_a_page_is_kept_whole(shop, name):
    page = opened(shop, name)
    ident = re.search(r"^id: (.+)$", page.artifact.text, re.MULTILINE).group(1)
    assert ident in kept(page)


@pytest.mark.parametrize("ident", ["item/missingmass.io/shopsystem/shopsystem-bdd/i1579", "capability/a.org/" + "b" * 60,
                                   "design-decision/requests-only-propose", "design-decision/" + "a-" * 60 + "a"])
def test_an_id_is_kept_whole_at_any_length(ident):
    link = '<a href="/%s">%s</a>' % (ident, ident)
    for shown in (ident, link):
        assert whole(shown) == '<span class="whole">%s</span>' % shown
        assert whole("see %s too" % shown) == 'see <span class="whole">%s</span> too' % shown


def test_only_ids_and_statuses_are_kept_whole():
    assert whole("see <b>batch-4</b>, in-batch") == (
        'see <b><span class="whole">batch-4</span></b>, <span class="whole">in-batch</span>')
    assert whole("done") == '<span class="whole">done</span>' and whole("it is done") == "it is done"
    assert whole('<a href="/r-1">r-1</a>') == '<span class="whole"><a href="/r-1">r-1</a></span>'
    assert whole('<a href="/q">review 1 of batch-4</a>') == '<span class="whole"><a href="/q">review 1 of batch-4</a></span>'
    for markup in ("it is %s" % ("o" * 60), "x", ""):
        assert whole(markup) == markup


@pytest.mark.parametrize("kind,several", [("batch", "batches"), ("capability", "capabilities"), ("item", "items"),
                                          ("design-decision", "design-decisions"), ("Python file", "Python files")])
def test_the_plural_of_a_kind(kind, several):
    assert spec_page_names.plural(kind) == several


def test_the_heading_of_the_batches_that_name_an_artifact(shop):
    plan = layout.default(shop).batches / "4" / "plan.md"
    plan.write_text(plan.read_text() + "\nAsked for in quote-5.\n")
    page = opened(shop, "quote-5").html
    assert "<h3>batches</h3>" in page and "batchs" not in page


def test_wide_code_and_wide_tables_scroll_in_their_own_box(tmp_path):
    P.write(tmp_path)
    subprocess.run(["git", "init", "-q", "-b", "main"], cwd=tmp_path, check=True)
    P.commit(tmp_path)
    page = opened(tmp_path, "utensils/spoon.py").html
    assert re.search(r'<div class="scrolled">\n<table class="code">.*?</table>\n</div>', page, re.DOTALL)
    assert "overflow:auto" in rule(".scrolled") and "max-height" in rule(".scrolled")
    assert "display:table" in rule(".code") and "overflow-x:auto" in rule("table")


def test_what_a_server_is_told_of_a_read_is_named_as_unused():
    assert list(inspect.signature(spec_page_server.handler(None).log_message).parameters) == ["self", "_args"]
    assert "def log_message(self, *_args):" in inspect.getsource(request_forward)
