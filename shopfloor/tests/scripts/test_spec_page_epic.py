"""How the page of an epic is drawn (capability pages, i1575), which no requirement line says: its items stand under a
heading for each part, the delivered ones folded once they are more than 30; the bare ids of its file's `items:` are not
drawn besides; an item the shop does not hold is said so and not counted; and an epic with nothing to deliver says so."""
import html
import re

import pages_epic_testing as E
import pytest
import spec_page_epic
import spec_page_html


@pytest.fixture
def shop(tmp_path):
    E.write(tmp_path)
    return tmp_path


def drawn(shop):
    """The HTML of the main part of the epic's page."""
    return spec_page_html.opened(shop, E.EPIC).html.partition("<main>")[2].partition("</main>")[0]


def words(markup):
    return " ".join(html.unescape(re.sub(r"<[^>]*>", " ", markup)).split())


def rows(markup):
    return [words(row) for row in re.findall(r"<tr><td>.*?</tr>", markup, re.DOTALL)]


def test_the_items_stand_under_their_headings_with_their_titles_and_statuses(shop):
    page = drawn(shop)
    heads = re.findall(r"<h3>(.*?)</h3>", page)
    assert heads == ["Still to deliver", "Delivered", "Refused or withdrawn"]
    for part, names in zip(page.split("<h3>")[1:], (E.LEFT, E.DELIVERED, E.DROPPED), strict=True):
        assert rows(part) == ["%s %s %s" % (name, E.title(name), E.ITEMS[name]) for name in names]
        assert all('<a href="/%s">%s</a>' % (name, name) in part for name in names)
    assert "Delivered: 3 of 8 items" in words(page) and "Every guest has soup." in words(page)
    assert "<th>items</th>" not in page and "<th>quotes</th>" in page and "<details" not in page


def test_the_delivered_items_are_folded_once_they_are_many(shop):
    many = ["i%d" % n for n in range(100, 100 + spec_page_epic.FOLD + 1)]
    for name in many:
        E.item(shop, name, "delivered")
    E.epic(shop, many[:-1])
    assert "<details" not in drawn(shop)
    E.epic(shop, [*many, "i22"])
    folded = re.search(r"<details.*?</details>", drawn(shop), re.DOTALL).group()
    assert "<summary>31 items</summary>" in folded and len(rows(folded)) == 31 and "i22" not in folded


def test_an_item_the_shop_does_not_hold_is_said_and_not_counted(shop):
    E.epic(shop, ["i99", "i21"])
    page = spec_page_html.opened(shop, E.EPIC)
    assert page.told == {"items_counted": 1, "delivered": 1, "items": [
        {"name": "i21", "title": E.title("i21"), "status": "delivered"}, {"name": "i99", "title": None, "status": None}]}
    assert "Delivered: 1 of 1 item " in words(page.html) and 'href="/i99"' not in page.html
    assert rows(drawn(shop))[-1] == "i99 no item of this name can be read"


@pytest.mark.parametrize("names", [[], ["i20", "i23"]])
def test_an_epic_with_nothing_to_deliver_says_so(shop, names):
    E.epic(shop, names)
    assert "It has no item to deliver." in words(drawn(shop))
    assert [item["name"] for item in spec_page_html.opened(shop, E.EPIC).told["items"]] == names


def test_the_items_written_a_line_each_are_not_drawn_besides():
    head = ["kind: epic", "items:", "  - i1", "- i2", "rank: 2"]
    assert spec_page_epic.without_items(head) == ["kind: epic", "rank: 2"]
