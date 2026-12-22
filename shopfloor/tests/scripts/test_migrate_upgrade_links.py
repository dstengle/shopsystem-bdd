"""migrate_upgrade_links (i1863) on what the scenarios of upgrades r88, r89 and r94-r97 do not build: a quote or a
decision this context does not hold, or one of another context, beside one it holds; each way a note names a decision;
the header written as `work` writes it and the rest of the file as it was; an item that does not read left and named."""
import subprocess

import backlog_items
import pytest
from plumbing import layout, shop_layout
from upgrades import migrate_upgrade_links as step

CONTEXT = "ex.org/shop/%s"
HEAD = "---\nid: item/ex.org/shop/notes/i1\nkind: item\nstatus: idea\nprovenance: own\ndepends_on: []\n%s---\n\n"
BODY = "# An item\n\n## Notes\n\n%s\n\n## Question\n\nWhat of quote-3?\n"


def _context(folder, name, quotes, decisions):
    lay = layout.default(folder)
    for path, text in [(lay.index, "---\nid: bounded-context/%s\n---\n" % (CONTEXT % name)),
                       *((lay.quotes / ("%d.md" % n), "") for n in quotes),
                       *((lay.decisions / ("%04d-d%d.md" % (n, n)), "---\nid: design-decision/%s/d%d\n---\n"
                          % (CONTEXT % name, n)) for n in decisions)]:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
    return lay


@pytest.fixture
def notes(tmp_path):
    """The context folder `notes` of a shop beside `messaging`, and with an adapter spec `depot`."""
    subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
    shop_layout.file(tmp_path).write_text(shop_layout.render({"notes": "notes", "messaging": "messaging"}))
    _context(tmp_path / "messaging", "messaging", (2, 11), (1, 2))
    lay = _context(tmp_path / "notes", "notes", (1, 2, 3, 11), (1, 2, 3, 4))
    _context(lay.adapters / "depot", "notes/adapter/depot", (), (1, 2))
    return lay


def _links(lay, said, header=""):
    """The quotes and decisions the item's header names after the step, which changed nothing else and run again
    changes nothing."""
    path = lay.backlog / "i1.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(HEAD % header + BODY % said)
    changes = step.plan(lay.folder)
    assert changes.notes == [] and changes.failures == [] and changes.moves == []
    for rel, text in changes.texts.items():
        (lay.folder / rel).write_text(text)
    assert path.read_text().split("\n---\n\n", 1)[1] == BODY % said
    assert step.plan(lay.folder).texts == {}
    item = backlog_items.parse(path.read_text(), "i1.md")
    return " ".join([*item.quotes, *(d.removeprefix("design-decision/") for d in item.decisions)])


@pytest.mark.parametrize("said, wanted", [
    ("Said in quote-1 and quote-9.", "quote-1"),
    ("As decision 0001 and decision 0009 say.", "d1"),
    ("As design-decision/d1 and design-decision/gone say.", "d1"),
    ("Not quote-9.", "")])
def test_one_this_context_does_not_hold_is_not_linked(notes, said, wanted):
    assert _links(notes, said) == wanted


@pytest.mark.parametrize("said, wanted", [
    ("The person (messaging quote-11), and quote-1.", "quote-1"),
    ("The person: messaging's quote-11; quote-1.", "quote-1"),
    ("(messaging quote-11, quote-2, quote-3)", "quote-3"),     # messaging holds quote-2 too, and no quote-3
    ("(messaging decision 0001, decision 0003)", "d3"),
    ("Decision 0003 and messaging decision 0001 say so.", "d3"),
    ("messaging design-decision/d1, and design-decision/d3", "d3"),
    ("(adapter decisions 0001 and 0002); decision 0003.", "d3"),
    ("depot decisions 0001-0004, decision 0004", "d4"),
    ("quote/ex.org/shop/messaging/quote-11 and quote/ex.org/shop/notes/quote-1", "quote-1"),
    ("design-decision/ex.org/shop/messaging/d1 and design-decision/ex.org/shop/notes/d2", "d2"),
    ("Sent over messaging (quote-11) by the adapter (decision 0001).", "quote-11 d1"),
    ("As the notes quote-1 says.", "quote-1")])
def test_one_of_another_context_is_not_linked(notes, said, wanted):
    assert _links(notes, said) == wanted


@pytest.mark.parametrize("said, wanted", [
    ("Decisions 0001, 0002 and 0004.", "d1 d2 d4"),
    ("decisions 0002-0004's words", "d2 d3 d4"),
    ("design-decision 0003, 2026-12-16", "d3"),
    ("Decision\n0002 (quote-2: a word).", "quote-2 d2"),
    ("decision 3, decision 00031, quote-1a, my-quote-1 and a file 0001-d1.md", "")])
def test_a_note_names_a_decision_by_its_number_in_a_list_or_a_range(notes, said, wanted):
    assert _links(notes, said) == wanted


def test_the_header_is_as_work_writes_it_with_the_links_it_held_first(notes):
    held = "source: [quote-3]\nquotes: [quote-3]\ncapability: notes\ngo_ahead: granted\n"
    assert _links(notes, "quote-1, quote-3, decision 0002.", held) == "quote-3 quote-1 d2"
    text = (notes.backlog / "i1.md").read_text()
    assert ("source: [quote-3]\nquotes: [quote-3, quote-1]\ndecisions: [design-decision/d2]\ncapability: notes\n"
            in text), text


def test_a_list_written_over_several_lines_is_written_on_one(notes):
    assert _links(notes, "quote-1", "quotes:\n  - quote-3\nserves: x\n") == "quote-3 quote-1"
    assert "depends_on: []\nquotes: [quote-3, quote-1]\nserves: x\n---" in (notes.backlog / "i1.md").read_text()


def test_a_number_two_decisions_have_names_neither(notes):
    (notes.decisions / "0001-e.md").write_text("---\nid: design-decision/ex.org/shop/notes/e\n---\n")
    assert _links(notes, "decision 0001, design-decision/e") == "e"


def test_an_item_that_does_not_read_is_left_and_named(notes):
    assert _links(notes, "quote-1") == "quote-1"
    path = notes.backlog / "i2.md"
    path.write_text("# No header\n\n## Notes\n\nquote-1\n")
    changes = step.plan(notes.folder)
    assert changes.texts == {} and changes.failures == []
    assert len(changes.notes) == 1 and "i2.md" in changes.notes[0], changes.notes
