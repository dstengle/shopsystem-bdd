"""chromium_drawings: the real browser on a page the test serves, and each way it draws none. A machine with no browser
fails these tests, with what installs it; none is skipped."""
import socket
import sys

import pytest
from chromium_drawings import opened
from drawings import NoBrowser, NotReachable
from served import serving

PAGE = """<!doctype html><title>Notes</title>
<main>
  <h1>My notes</h1>
  <p style="display:none">hidden words</p>
  <div id="late"></div>
</main>
<script>document.getElementById("late").innerHTML = "<button>Added</button>"</script>
"""
# A page that asks for its data once it is open, and is drawn again with it a while after the answer.
ASKING = """<!doctype html><title>Notes</title><main aria-busy="true">Waiting</main>
<script>fetch("/data").then((answer) => answer.text()).then((text) => setTimeout(() => {
  const main = document.querySelector("main");
  main.textContent = text;
  main.setAttribute("aria-busy", "false");
}, 1500))</script>
"""


def text(pages):
    with serving(pages) as address, opened(address + "/") as (page, _):
        return page.inner_text("main")


def draw(address):
    with opened(address):
        pass


def test_what_a_script_adds_is_drawn_and_what_is_hidden_is_not():
    drawn = text({"/": PAGE})
    assert "My notes" in drawn and "Added" in drawn and "hidden words" not in drawn


def test_a_page_that_asks_for_its_data_is_given_with_the_data_drawn():
    assert text({"/": ASKING, "/data": "note-1"}) == "note-1"


def test_an_address_nothing_listens_at_is_not_reachable():
    with socket.socket() as taken:      # bound and not listening, so that nothing else answers there
        taken.bind(("127.0.0.1", 0))
        with pytest.raises(NotReachable, match="ERR_CONNECTION_REFUSED"):
            draw("http://127.0.0.1:%d/" % taken.getsockname()[1])


def test_what_is_no_address_is_not_reachable():
    with pytest.raises(NotReachable):
        draw("nowhere")


def test_a_browser_that_is_not_installed_is_none(tmp_path, monkeypatch):
    monkeypatch.setenv("PLAYWRIGHT_BROWSERS_PATH", str(tmp_path))
    with pytest.raises(NoBrowser, match="Executable doesn't exist") as why:
        draw("http://127.0.0.1/")
    assert (why.value.browser, why.value.package) == ("chromium", "playwright")


def test_with_no_package_there_is_no_browser(monkeypatch):
    monkeypatch.setitem(sys.modules, "playwright.sync_api", None)
    with pytest.raises(NoBrowser) as why:
        draw("http://127.0.0.1/")
    assert why.value.package == "playwright"
