import contextlib
import io

import pytest
from pytest_bdd import given, parsers, scenarios, then, when

scenarios("../../features/notes.feature")


@pytest.fixture
def world(tmp_path, request, monkeypatch):
    """The program run in this process, each request of the note storage port it makes recorded in `asked`."""
    monkeypatch.syspath_prepend(str(request.config.rootpath))
    import notes as program
    import store
    world = {"dir": tmp_path, "program": program, "store": store, "asked": [],
             "notes": [], "tags": {}, "removed": []}
    for name in ("store", "fetch"):
        monkeypatch.setattr(store, name, recorded(world, name, getattr(store, name)))
    return world


def recorded(world, name, operation):
    def asked(root, *args):
        world["asked"].append((name, *args))
        return operation(root, *args)
    return asked


def notes(world, *args):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = world["program"].main(["--root", str(world["dir"]), *args])
    world["run"] = {"code": code, "stdout": out.getvalue(), "stderr": err.getvalue()}
    return world["run"]


def saved(world):
    return world["store"].fetch(world["dir"])


def kept(world):
    """The notes the Givens name, added before a request that reads them; what the When asks of the port is
    recorded from here on."""
    for n in world["notes"]:
        notes(world, "add", "--title", "Note " + n, "--tag", "kept-under")
    for n in world["removed"]:
        notes(world, "remove", str(world["notes"].index(n) + 1))
    world["asked"].clear()


@given(parsers.parse("a note {n}"))
def a_note(world, n):
    world["notes"].append(n)


@given(parsers.parse("the status of the note {n} is `{value}`"))
def status_already(world, n, value):
    if value == "removed":
        world["removed"].append(n)


@given(parsers.parse("a tag {t}"))
def a_tag(world, t):
    world["tags"][t] = "tag-" + t


@given(parsers.parse("the notes service stores the note {n}"))
def storing(world, n):
    """The request the reply of the When is to: the note's add, which the When makes."""
    assert n in world["notes"]


@given("the notes service fetches the notes")
def fetching(world):
    """The request the reply of the When is to: the list, which the When makes."""


@when(parsers.parse("the person adds a note {n} with a title and the tag {t}"))
def add_with_tag(world, n, t):
    notes(world, "add", "--title", "Note " + n, "--tag", world["tags"][t])


@when(parsers.parse("the person adds a note {n} without a title"))
def add_without_title(world, n):
    notes(world, "add")


@when(parsers.parse("the person adds a note {n} without a tag"))
def add_without_tag(world, n):
    notes(world, "add", "--title", "Note " + n)


@when("the person lists the notes")
def list_notes(world):
    kept(world)
    notes(world, "list")


@when(parsers.parse("the person removes the note {n}"))
def remove(world, n):
    kept(world)
    notes(world, "remove", str(world["notes"].index(n) + 1))


@when(parsers.parse("the person restores the note {n}"))
def restore(world, n):
    kept(world)
    notes(world, "restore", str(world["notes"].index(n) + 1))


@when(parsers.parse("the note storage service completes the request to store the note {n}"))
def stored(world, n):
    kept(world)


@when("the note storage service returns the request to fetch the notes")
def fetched(world):
    kept(world)
    notes(world, "list")


@then(parsers.parse("the note {n} is under the tag {t}"))
def under_tag(world, n, t):
    assert saved(world)[-1]["tags"] == [world["tags"][t]]


@then(parsers.parse("the notes service stores the note {n}"))
def stores(world, n):
    assert world["run"]["code"] == 0
    asked = [a for a in world["asked"] if a[0] == "store"]
    assert asked and asked[-1][2]["title"] == "Note " + n


@then("the notes service fetches the notes")
def fetches(world):
    assert world["run"]["code"] == 0 and ("fetch",) in world["asked"]


@then(parsers.parse("the notes service keeps the note {n}"))
def keeps(world, n):
    notes(world, "list")
    assert world["run"]["code"] == 0 and "Note " + n in world["run"]["stdout"]


@then("the notes service refuses this request")
def refuses(world):
    assert world["run"]["code"] == 1


@then("the notes service names the title")
def names_title(world):
    assert "--title" in world["run"]["stderr"]


@then("the notes service names the tag")
def names_tag(world):
    assert "--tag" in world["run"]["stderr"]


@then(parsers.parse("the notes service returns the note {n}"))
def returns(world, n):
    assert world["run"]["code"] == 0 and "Note " + n in world["run"]["stdout"]


@then(parsers.parse("the notes service sets the status of the note {n} to `{value}`"))
def sets_status(world, n, value):
    assert saved(world)[world["notes"].index(n)]["status"] == value
