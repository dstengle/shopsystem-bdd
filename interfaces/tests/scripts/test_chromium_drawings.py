"""chromium_drawings: the real browser on a page the test serves, and each way it draws none. A machine with no browser
fails these tests, with what installs it; none is skipped."""
import socket
import sys

import pytest
from chromium_drawings import ChromiumDrawings
from drawings import NoBrowser, NotReachable
from served import serving

PAGE = """<!doctype html><title>Notes</title>
<nav aria-label="Shop"><a href="/">Home</a></nav>
<main>
  <h1>My   <em>notes</em></h1>
  <a href="/note-1">note-1</a> <span>kept</span>
  <button aria-label="Remove note-1">x</button>
  <p style="display:none">hidden words</p>
  <div id="late"></div>
</main>
<script>document.getElementById("late").innerHTML = "<button>Added</button>"</script>
"""


@pytest.fixture(scope="module")
def drawing():
    with serving({"/": PAGE}) as address:
        return ChromiumDrawings().draw(address + "/")


def under(node, role):
    return [(found.role, found.name) for part in node.below() if part.role == role for found in part.below()]


def test_the_drawing_is_the_whole_page(drawing):
    assert (drawing.role, drawing.name) == ("document", "Notes")


def test_a_place_holds_what_is_drawn_in_it(drawing):
    held = under(drawing, "main")
    for node in [("heading", "My notes"), ("link", "note-1"), ("text", "kept"), ("button", "Remove note-1")]:
        assert node in held
    assert ("link", "Home") not in held and ("link", "Home") in under(drawing, "navigation")


def test_what_a_script_adds_is_drawn_and_what_is_hidden_is_not(drawing):
    names = {node.name for node in drawing.below()}
    assert "Added" in names and "hidden words" not in names


def test_each_text_is_drawn_once(drawing):
    assert [node.role for node in drawing.below() if node.name == "kept"] == ["text"]


def test_an_address_nothing_listens_at_is_not_reachable():
    with socket.socket() as taken:      # bound and not listening, so that nothing else answers there
        taken.bind(("127.0.0.1", 0))
        with pytest.raises(NotReachable, match="ERR_CONNECTION_REFUSED"):
            ChromiumDrawings().draw("http://127.0.0.1:%d/" % taken.getsockname()[1])


def test_what_is_no_address_is_not_reachable():
    with pytest.raises(NotReachable):
        ChromiumDrawings().draw("nowhere")


def test_a_browser_that_is_not_installed_is_none(tmp_path, monkeypatch):
    monkeypatch.setenv("PLAYWRIGHT_BROWSERS_PATH", str(tmp_path))
    with pytest.raises(NoBrowser, match="Executable doesn't exist") as why:
        ChromiumDrawings().draw("http://127.0.0.1/")
    assert (why.value.browser, why.value.package) == ("chromium", "playwright")


def test_with_no_package_there_is_no_browser(monkeypatch):
    monkeypatch.setitem(sys.modules, "playwright.sync_api", None)
    with pytest.raises(NoBrowser) as why:
        ChromiumDrawings().draw("http://127.0.0.1/")
    assert why.value.package == "playwright"
