"""How the page of an epic is drawn by the built app (capability pages, i1575, i1846), which no requirement line says: its
items stand under a heading for each part, those past the first few folded once a part holds many; the bare ids of its
file's `items:` are not drawn besides; an item the shop does not hold is not counted and no link; and an epic with
nothing to deliver says so."""
import front_end_testing
import pages_artifact_testing as A
import pages_epic_testing as E
import pytest
import spec_page_html


@pytest.fixture
def shop(tmp_path):
    E.write(tmp_path)
    return tmp_path


def drawn(shop):
    """What the page of the epic shows."""
    with front_end_testing.served(shop) as address:
        return front_end_testing.drawn("%s/%s" % (address, E.EPIC))


def test_the_items_stand_under_their_headings_with_their_titles_and_statuses(shop):
    page = drawn(shop)
    heads = ["Still to deliver (5)", "Delivered (3)", "Refused or withdrawn (2)"]
    assert page["headings"][:5] == ["The soup is served", "Connected to", *heads]
    pieces = page["pieces"]
    starts = [pieces.index(head) for head in heads]
    for start, end, names in zip(starts, [*starts[1:], len(pieces)], (E.LEFT, E.DELIVERED, E.DROPPED), strict=True):
        part = [said for said in pieces[start:end] if said in E.ITEMS or said in map(E.title, E.ITEMS)]
        assert part == [said for name in names for said in (name, E.title(name))]
        assert all(E.ITEMS[name] in pieces[start:end] for name in names)
    assert {"/" + name for name in E.ITEMS} <= set(page["links"])
    assert "Delivered: 3 of 8 items" in page["paragraphs"] and "Every guest has soup." in page["paragraphs"]
    assert [pieces.count(name) for name in E.ITEMS] == [1] * len(E.ITEMS)      # not the bare ids besides


def test_the_delivered_items_are_folded_once_they_are_many(shop):
    many = ["i%d" % n for n in range(100, 131)]
    for name in many:
        E.item(shop, name, "delivered")
    E.epic(shop, [*many, "i22"])
    page = drawn(shop)
    assert "Delivered (31)" in page["headings"] and "25 more" in page["text"]
    assert [name for name in many if "/" + name in page["links"]] == many[:6] and "/i22" in page["links"]


def test_an_item_the_shop_does_not_hold_is_said_and_not_counted(shop):
    E.epic(shop, ["i99", "i21"])
    assert spec_page_html.opened(shop, E.EPIC).told == {"items_counted": 1, "delivered": 1, "items": [
        {"name": "i21", "title": E.title("i21"), "status": "delivered"}, {"name": "i99", "title": None, "status": None}]}
    page = drawn(shop)
    assert "Delivered: 1 of 1 item" in page["paragraphs"] and "/i99" not in page["links"]
    fields = {field["name"]: field["values"] for field in A.read(shop, E.EPIC)[1]["fields"]}
    assert fields["items"] == [{"said": "i99", "opens": None}, {"said": "i21", "opens": "i21"}]


@pytest.mark.parametrize("names", [[], ["i20", "i23"]])
def test_an_epic_with_nothing_to_deliver_says_so(shop, names):
    E.epic(shop, names)
    assert "It has no item to deliver." in drawn(shop)["paragraphs"]
    assert [item["name"] for item in spec_page_html.opened(shop, E.EPIC).told["items"]] == names
