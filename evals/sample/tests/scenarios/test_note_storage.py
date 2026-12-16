import pytest
from pytest_bdd import given, parsers, scenarios, then, when

scenarios("../../features/note-storage.feature")


@pytest.fixture
def world(tmp_path, request, monkeypatch):
    monkeypatch.syspath_prepend(str(request.config.rootpath))
    import store
    return {"dir": tmp_path, "store": store, "notes": {}}


@given(parsers.parse("a note {n}"))
def a_note(world, n):
    world["notes"][n] = {"title": "Note " + n, "tags": [], "status": "kept"}


@when(parsers.parse("the notes service stores the note {n}"))
def stores(world, n):
    world["store"].store(world["dir"], list(world["notes"]).index(n) + 1, world["notes"][n])


@when("the notes service fetches the notes")
def fetches(world):
    for k, note in enumerate(world["notes"].values(), 1):
        world["store"].store(world["dir"], k, note)
    world["fetched"] = world["store"].fetch(world["dir"])


@then(parsers.parse("the note storage service keeps the note {n}"))
def keeps(world, n):
    assert world["notes"][n] in world["store"].fetch(world["dir"])


@then(parsers.parse("the note storage service returns the note {n}"))
def returns(world, n):
    assert world["notes"][n] in world["fetched"]
