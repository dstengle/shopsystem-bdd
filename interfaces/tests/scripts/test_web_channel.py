"""The first channel kept, the web, on its first page: shopfloor's work page, served by the shop program from a small shop
the test makes and drawn by the real browser, passes in its filled and its empty state, and one fault of each kind
planted in it is found."""
import contextlib
import re
import subprocess
import sys
import urllib.request
from pathlib import Path

import channel_file
import pytest
import surface_file
from channels_world import run
from chromium_drawings import ChromiumDrawings
from served import serving

ROOT = Path(__file__).resolve().parents[2]
SHOP = ROOT.parent / "shopfloor" / "plugin" / "scripts" / "shop"
FILE = "---\nid: %s/example.org/sample/notes/%s\nkind: %s\n%s\n---\n\n# %s\n"
TASKS = "\n## Tasks\n\n| task | item | status | branch |\n|---|---|---|---|\n| t1 | %s | %s | notes/batch-%d-%s |\n"
# A batch merged, one being built, an item still to build and a started epic.
FILLED = {
    "backlog/i1.md": FILE % ("item", "i1", "item", "status: delivered\nprovenance: own", "Notes are kept"),
    "backlog/i2.md": FILE % ("item", "i2", "item", "status: ready\nprovenance: own", "Notes are found"),
    "backlog/i3.md": FILE % ("item", "i3", "item", "status: in-batch\nprovenance: own", "Notes are shared"),
    "batches/1/plan.md": FILE % ("batch", "batch-1", "batch", "status: merged\nbase: main", "batch-1")
    + TASKS % ("i1", "done", 1, "i1"),
    "batches/2/plan.md": FILE % ("batch", "batch-2", "batch", "status: building\nbase: main", "batch-2")
    + TASKS % ("i3", "running", 2, "i3"),
    "epics/1.md": FILE % ("epic", "epic-1", "epic", "status: started\nitems: [i1, i2, i3]", "A person keeps notes"),
}


def written(folder, files):
    """The context folder of a small shop that holds the files."""
    index = FILE % ("bounded-context", "notes", "bounded-context", "title: notes", "notes")
    for name, text in {"spec/index.md": index, **{".shop/" + name: text for name, text in files.items()}}.items():
        path = folder / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
    return folder


@contextlib.contextmanager
def opened(root):
    """The address the shop program serves the work page of the context folder at."""
    with subprocess.Popen([sys.executable, str(SHOP), "work", "--root", str(root), "open", "--work"],
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True) as program:
        try:
            address = program.stdout.readline().strip()
            assert address.startswith("http://"), address
            yield address
        finally:
            program.terminate()


@pytest.fixture(scope="module", params=["filled", "empty"])
def served(request, tmp_path_factory):
    """(the kind of state the shop's work page is in, its address)."""
    with opened(written(tmp_path_factory.mktemp("notes"), FILLED if request.param == "filled" else {})) as address:
        yield request.param, address


@pytest.fixture(scope="module")
def filled(tmp_path_factory):
    """The HTML of the filled work page, for a test to plant a fault in."""
    with opened(written(tmp_path_factory.mktemp("planted"), FILLED)) as address:
        with urllib.request.urlopen(address) as page:
            return page.read().decode()


def check(address, kind="filled", root=ROOT):
    return run(root, ChromiumDrawings(), "web", "work", address, kind)


def faults(page, root=ROOT):
    """The faults the check gives of the HTML served as the work page."""
    with serving({"/": page}) as address:
        done = check(address + "/", root=root)
    assert done.stderr == ""
    return [line for line in done.stdout.splitlines() if line.startswith("- ")]


def test_the_work_page_passes_in_each_state(served):
    kind, address = served
    done = check(address, kind)
    assert (done.returncode, done.stdout, done.stderr) == (0, "the page `work` passes\n", "")


def test_the_work_page_fails_as_the_state_it_is_not_in(served):
    kind, address = served
    done = check(address, "empty" if kind == "filled" else "filled")
    assert done.returncode == 1 and "is not drawn in the place `work`" in done.stdout


def test_the_page_a_fault_is_planted_in_has_none_before(filled):
    assert faults(filled) == []


@pytest.mark.parametrize("drawn, planted, element", [
    ('<span class="status">building</span>', "", "batch.status"),
    ('<span class="status">in-batch</span>', "", "item.status"),
    (">epic-1</a>", ">the epic</a>", "epic"),
])
def test_an_element_no_longer_drawn_is_found(filled, drawn, planted, element):
    assert drawn in filled
    found = faults(filled.replace(drawn, planted))
    assert any(fault.startswith("- the element `%s` is not drawn in the place `work`" % element) for fault in found), found


def undrawn(page):
    """The elements the check finds not drawn in the HTML served as the work page, no other fault among them."""
    found = [re.match("- the element `(.+?)` is not drawn in the place `work`", fault) for fault in faults(page)]
    assert all(found), found
    return {each.group(1) for each in found}


def without(page, drawn, left=""):
    """The page with `drawn`, a regular expression of what it holds once, taken away and `left` in its place."""
    planted, times = re.subn(drawn, left, page, flags=re.DOTALL)
    assert times == 1, (drawn, times)
    return planted


def test_the_batch_being_built_taken_away_is_found(filled):
    """The batch merged last and the item still to build stay, and are not taken for it and its items."""
    page = without(filled, '<h3><a href="/batch-2">.*?</table>', '<p class="none">No batch.</p>')
    assert ">batch-1</a>" in page and ">i2</a>" in page
    assert undrawn(page) == {"batch", "batch.status", "item", "item.status", "title"}


def test_an_item_title_taken_away_is_found(filled):
    """The titles of the epic and of the item still to build stay, and are not taken for it."""
    page = without(filled, "Notes are shared")
    assert "A person keeps notes" in page and "Notes are found" in page
    assert undrawn(page) == {"title"}


@pytest.mark.parametrize("drawn, element", [
    ('<a href="/batch-2">batch-2</a>', "batch"),
    ('(?<=<td><span class="whole">)<a href="/i3">i3</a>', "item"),
    ('<a href="/epic-1">epic-1</a>', "epic"),
])
def test_a_link_taken_away_is_found(filled, drawn, element):
    """Each of the other links stays, and is not taken for it."""
    assert element in undrawn(without(filled, drawn))


@pytest.mark.parametrize("name, element", [(r"batch-\d+", "link"), (r"i\d+", "pages.open")])
def test_the_names_of_a_kind_no_longer_links_are_found(filled, name, element):
    """The names stay. One name alone no longer a link is not told from the others of its kind (web.toml says why)."""
    page, times = re.subn('<a href="/%s">(%s)</a>' % (name, name), r"\1", filled)
    assert times > 1
    assert undrawn(page) == {element}


def test_a_shop_with_no_started_epic_passes(tmp_path):
    files = {name: text for name, text in FILLED.items() if not name.startswith("epics/")}
    with opened(written(tmp_path, files)) as address:
        done = check(address)
    assert (done.returncode, done.stdout, done.stderr) == (0, "the page `work` passes\n", "")


def test_a_place_no_longer_drawn_is_found(filled):
    found = faults(filled.replace("<main>", "<div>").replace("</main>", "</div>"))
    assert len(found) == 1 and found[0].startswith("- the place `work` is not drawn")


def test_an_element_the_channel_says_nothing_of_is_found(filled, tmp_path):
    for folder, name in (("surfaces", "work-page.toml"), ("channels", "web.toml")):
        text = (ROOT / folder / name).read_text()
        (tmp_path / folder).mkdir()
        (tmp_path / folder / name).write_text(text.replace('element = "epic"', 'element = "epoch"'))
    assert faults(filled, tmp_path) == ["- the channel says no role and name for the element `epic` in the place `work`"]


def test_the_channel_says_each_element_of_each_state_and_no_other():
    """An element the surface no longer shows is no fault of a page, so what the channel says of it is held here."""
    place, = channel_file.read(ROOT, "web").pages["work"]
    states = surface_file.read(ROOT, place.surface).states
    assert set(place.elements) == {name for state in states for name in (*state.shows, *state.offers)}
