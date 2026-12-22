"""The data of the work page the pages' server gives (i1843): the lists `shop work open --work --json` gives are the same
ones, as the page is drawn from them; the server answers it on the terms of every page, to a read of this machine alone;
it is of the files as they stand; and what cannot be read or is not there yet is null, in the form the contract states."""
import json
import tomllib

import pages_batch_testing as B
import pages_data_testing as T
import pytest
import spec_page_work
import spec_page_work_data
from plumbing import layout, plugin_home

CONTRACT = tomllib.loads((layout.located(plugin_home.PLACE).adapter_contracts / "pages.toml").read_text())
FORM = CONTRACT["components"]["schemas"]["WorkPageData"]


@pytest.fixture
def shop(tmp_path):
    T.write(tmp_path)
    return tmp_path


def read(shop):
    status, kind, text = T.asked(shop, spec_page_work_data.ADDRESS)
    assert (status, kind) == (200, "application/json")
    return json.loads(text)


def test_the_page_gives_the_lists_of_the_data(shop):
    data, page = read(shop), spec_page_work.opened(shop).as_dict()
    assert data == T.EXPECTED and {name: page[name] for name in data} == data


def test_only_a_read_of_this_machine_is_answered(shop):
    assert T.asked(shop, spec_page_work_data.ADDRESS, "HEAD") == (200, "application/json", "")
    assert T.asked(shop, spec_page_work_data.ADDRESS, "POST")[0] == 501
    assert T.asked(shop, spec_page_work_data.ADDRESS, host="elsewhere.example")[0] == 403


def test_what_cannot_be_read_or_is_not_there_yet_is_null(shop):
    lay = layout.located(shop)
    (lay.backlog / "i44.md").unlink()
    plan = lay.batches / "8" / "plan.md"
    plan.write_text(plan.read_text().replace("status: merged", "status: building"))
    B.batch(shop, "batch-20", "merged", ["i45"])        # its merge in no commit yet
    data = read(shop)
    building = {batch["name"]: batch for batch in data["building"]}
    assert building["batch-15"]["items"][0] == {"name": "i44", "title": None, "status": None}
    assert "batch-8" in building and data["merged"][0] == {"name": "batch-20", "title": "batch-20", "merge_date": None}
    assert T.departures(data, FORM, CONTRACT) == []


def test_an_item_is_given_by_its_plain_title(shop):
    path = layout.located(shop).backlog / "i51.md"
    path.write_text(path.read_text().replace("status: ready\n", "status: ready\nplain_title: Stir the soup\n"))
    assert [i["title"] for i in read(shop)["prioritized"] if i["name"] == "i51"] == ["Stir the soup"]


def test_a_departure_from_the_form_is_told():
    data = json.loads(json.dumps(T.EXPECTED))
    data["prioritized"][0]["status"] = "idea"
    data["merged"][0]["colour"] = "red"
    del data["building"][0]["pull_request"]
    data["upcoming"] = None
    assert sorted(T.departures(data, FORM, CONTRACT)) == [
        "data.building[0] lacks pull_request", "data.merged[0] has colour, of no property",
        "data.prioritized[0].status is none of ['ready', 'shaped']", "data.upcoming is no array"]
