"""The connections of an artifact beside their scenario (i1859, pages r108): a row for each way two kinds of artifact are
connected, read from either end; a thing that is gone or has no page here; the origin that is no connection of the item
but one of the thing it came from; and beside them the rest of the data: the value of a field that names an artifact, each
place of the text that names another, its old numbers left out, and who is answered."""
import json

import pages_artifact_testing as A
import pages_batch_testing as B
import pages_data_testing as T
import pytest
from plumbing import layout

ROWS = [(name, kind, things) for name, kinds in A.CONNECTED.items() for kind, things in kinds.items()]


@pytest.fixture(scope="module")
def shop(tmp_path_factory):
    root = tmp_path_factory.mktemp("shop")
    A.write(root)
    return root


@pytest.fixture(scope="module")
def data(shop):
    """`data(name)`: the data of the artifact, each asked of the server once."""
    kept = {}

    def read(name):
        if name not in kept:
            kept[name] = A.read(shop, name)[1]
        return kept[name]
    return read


@pytest.mark.parametrize("name,kind,things", ROWS, ids=lambda v: v if isinstance(v, str) else "")
def test_what_is_connected(data, name, kind, things):
    found = [each for each in data(name)["connections"] if each["connection"] == kind]
    assert [each["name"] for each in found] == things
    for each in found:
        assert (each["kind"], each["title"], each["status"]) == A.THINGS[each["name"]]
        assert each["opens"] == (None if each["name"] in A.NO_PAGE else each["name"])


def test_a_connected_batch_says_its_items_and_no_other_thing_does(data):
    held = {each["name"]: each["items"] for each in data(A.ITEM)["connections"]}
    assert held.pop("batch-9") == [{"name": A.ITEM, "title": A.THINGS[A.ITEM][1], "status": "in-batch"}]
    assert held and not any(held.values())


def test_an_item_of_a_connected_batch_that_cannot_be_read_is_its_name_alone(tmp_path):
    A.write(tmp_path)
    plan = layout.located(tmp_path).batches / "9" / "plan.md"
    plan.write_text(plan.read_text() + "| t2 | i99 | building | c |\n")
    batch = next(each for each in A.read(tmp_path, A.ITEM)[1]["connections"] if each["name"] == "batch-9")
    assert batch["items"][1:] == [{"name": "i99", "title": None, "status": None}]


@pytest.mark.parametrize("name", A.CONNECTED)
def test_nothing_else_is_connected(data, name):
    assert A.connected(data(name)) == A.CONNECTED[name]


def test_the_chain_gives_where_each_thing_opens(data):
    assert [each["opens"] for each in data(A.ITEM)["origins"]] == ["i21", None, "i22", "quote-11"]
    assert data("i1")["origins"] == data("quote-5")["origins"] == []


def test_a_field_s_value_opens_the_artifact_it_names(data):
    given = {field["name"]: field["values"] for field in data(A.ITEM)["fields"]}
    assert {name: [value["said"] for value in values] for name, values in given.items()} == A.FIELDS
    opens = {name: [value["opens"] for value in values] for name, values in given.items() if values}
    assert {name: found for name, found in opens.items() if found != [None]} == {
        "depends_on": ["i1"], "origin": ["i21"], "derives_from": ["b3"], "quotes": ["quote-5"], "decisions": [A.OILED],
        "capability": ["kitchen"]}


@pytest.mark.parametrize("kept,origin,worked_out", [
    ("own", "quote-11", "human"), ("own", None, "not-known"), ("peer", None, "other-bounded-context"),
    ("self", None, "self"), (None, "quote-11", "human")])
def test_who_raised_an_item_is_worked_out_whatever_its_file_keeps(tmp_path, kept, origin, worked_out):
    A.write(tmp_path)
    given = [(key, said) for key, said in (("provenance", kept), ("origin", origin)) if said]
    A.P._file(layout.located(tmp_path).backlog / "i22.md", "item", "i22", (("status", "idea"), *given), "# Hear it\n")
    found = A.read(tmp_path, "i22")[1]
    assert found["provenance"] == worked_out
    if kept:        # the field itself stays as the file has it
        assert [value["said"] for each in found["fields"] if each["name"] == "provenance" for value in each["values"]] == [kept]


def test_an_artifact_that_is_no_item_has_no_provenance(data):
    assert data("quote-5")["provenance"] is None


def test_each_place_of_the_text_that_names_another(data):
    text, mentions = data(A.ITEM)["text"], data(A.ITEM)["mentions"]
    body = [m for m in mentions if m["start"] > text.index("## Notes")]
    assert [(text[m["start"]:m["end"]], m["shown"], m["opens"]) for m in body] == [
        ("quotes 5", "quotes 5", "quote-5"), ("11", "11", "quote-11"), ("decision 0009", "decision 0009", A.OILED),
        ("i1", "i1", "i1"), ("r4", "r4", "kitchen#r4")]


def item(shop, name, text):
    path = layout.located(shop).backlog / (name + ".md")
    path.write_text(path.read_text() + text)


def test_an_old_number_is_no_mention_and_a_thing_that_is_gone_no_connection(tmp_path):
    A.write(tmp_path)
    notes = "\n## Notes\n\nrenumbered by a: kitchen#r2 -> kitchen#r3\nrenumbered by a: kitchen#r3 -> kitchen#r4\n"
    item(tmp_path, "i27", notes)
    found = A.read(tmp_path, "i27")[1]
    assert [m["opens"] for m in found["mentions"] if "#" in m["opens"]] == ["kitchen#r4"]
    lay = layout.located(tmp_path)
    for gone in (lay.backlog / "i1.md", lay.requests / "q3.md", lay.backlog / "i21.md"):
        gone.unlink()
    found = A.read(tmp_path, A.ITEM)[1]
    assert not {"waits for", "requests"} & set(A.connected(found))
    assert found["origins"] == [{"name": "i21", "kind": "item", "title": "i21", "status": None, "opens": None}]
    assert {"depends_on", "request"} <= {field["name"] for field in found["fields"] if field["values"]}


def test_an_item_that_waits_on_the_person_says_its_questions_and_no_other_thing_does(tmp_path):
    B.write(tmp_path)
    for name, (_, items) in B.BATCHES.items():
        found = {each["name"]: each["questions"] for each in A.read(tmp_path, name)[1]["connections"]}
        assert {item: found[item] for item in items} == {item: B.ITEMS[item][1] for item in items}


def test_an_item_opens_by_any_of_its_names_and_only_the_kinds_of_the_front_end_are_its(shop):
    pages = [T.asked(shop, path)[2] for path in ("/i20", "/i20?beside=quote-5", "/item/ex.com/prod/ctx/i20")]
    assert 'id="root"' in pages[0] and pages == [pages[0]] * 3
    assert all('id="root"' not in T.asked(shop, path)[2] for path in (
        "/kitchen", "/kitchen%23r2", "/utensils/spoon.py", "/i99", "/"))


def test_only_a_read_of_this_machine_is_answered(shop):
    assert T.asked(shop, A.address("i20"), "HEAD") == (200, "application/json", "")
    assert T.asked(shop, A.address("i20"), "POST")[0] == 501
    assert T.asked(shop, A.address("i20"), host="elsewhere.example")[0] == 403
    for path in ("/artifact.json", "/artifact.json?name="):
        status, kind, text = T.asked(shop, path)
        assert (status, kind, json.loads(text)["name"]) == (404, "application/json", "")
