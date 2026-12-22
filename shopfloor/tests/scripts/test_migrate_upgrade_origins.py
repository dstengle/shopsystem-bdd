"""migrate_upgrade_origins (i1880) on what the scenarios of upgrades r98-r103 do not build: the opening note alone, and
what this context holds alone, says an origin; each way a note names a review finding; an item of the product, one with
no origin found and one that derived from an item that is gone; the rest of the file as it was, a second run changing
nothing, and an item that does not read left and named."""
import backlog_items
import batch_findings
import batch_plan
import pytest
from plumbing import layout
from upgrades import migrate_upgrade_origins as step

CONTEXT = "ex.org/shop/notes"
HEAD = "---\nid: item/%s/i1\nkind: item\nstatus: idea\nprovenance: %%s\nvalue:\ndepends_on: []\n%%s---\n\n" % CONTEXT
BODY = "# An item\n\n## Notes\n\n%s\nLater: quote-3, batch-7.\n\n## Question\n\nWhat of quote-3?\n"


def _write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)


@pytest.fixture
def notes(tmp_path):
    """A context that holds quotes 1 to 3, batches 7 and 9, and batch 9's review findings f1 and f2."""
    lay = layout.default(tmp_path)
    _write(lay.index, "---\nid: bounded-context/%s\n---\n" % CONTEXT)
    for n in (1, 2, 3):
        _write(lay.quotes / ("%d.md" % n), "")
    for name in ("batch-7", "batch-9"):
        _write(lay.batches / name[6:] / "plan.md", batch_plan.render(batch_plan.Batch(
            name, "batch/%s/%s" % (CONTEXT, name), "merged", "main", "a" * 40, name, None,
            [batch_plan.Task("t1", "i9", "done", name + "-i9")])))
    findings = [batch_findings.Finding(f, "Minor", "observation", "A fault", None, None, "Wrong.") for f in ("f1", "f2")]
    _write(lay.batches / "9" / "review-1.md", batch_findings.render(batch_findings.Review(
        1, "batch-9", "review/%s/batch-9/review-1" % CONTEXT, "none", "a" * 40, "a..b", "clean", "Good.", findings)))
    return lay


def _upgraded(lay, note, header="", provenance="own"):
    """(the item after the step, what a session is told): nothing but its header changed, and run again the step changes
    nothing."""
    path = lay.backlog / "i1.md"
    _write(path, HEAD % (provenance, header) + BODY % note)
    changes = step.plan(lay.folder)
    assert changes.failures == [] and changes.moves == []
    for rel, text in changes.texts.items():
        (lay.folder / rel).write_text(text)
    assert path.read_text().split("\n---\n\n", 1)[1] == BODY % note
    assert step.plan(lay.folder).texts == {}
    return backlog_items.parse(path.read_text(), "i1.md"), changes.notes


@pytest.mark.parametrize("note, wanted", [
    ("The person: quote-1. So quote-1 says.", "quote-1"), ("quote-1 and quote-9, which is not held", "quote-1"),
    ("quote-9", None), ("quote-1, quote-2", None), ("The person asked.", None),
    ("batch-9/f1", "batch-9/f1"), ("Taken out by batch-9 review f2: a fault", "batch-9/f2"), ("(batch-9 f1)", "batch-9/f1"),
    ("f2 of batch-9", "batch-9/f2"), ("batch-7 and batch-9 review f2", "batch-9/f2"), ("batch-9 review f1, f2.", None),
    ("batch-9/f1, quote-1", "quote-1"), ("batch-9/f1, quote-1, quote-2", "batch-9/f1"),
    ("Met in batch-7, 2026-12-01", "batch-7"), ("batch-7 and batch-9", None), ("batch-8", None),
    ("the branch notes/batch-7, batch-7-t1", None), ("batch-7 and batch-8", "batch-7")])
def test_the_opening_note_says_one_thing_this_context_holds(notes, note, wanted):
    item, told = _upgraded(notes, note)
    assert (item.origin, item.provenance) == (wanted, None if wanted else "not-known") and told == []


def test_one_named_after_another_context_is_not_taken(notes):
    origins = step.Origins(notes.folder)
    assert origins.reviewed("adapter batch-7, batch-9; batch-9/f1") == [["batch-9/f1"], ["batch-9"]]


def test_an_item_of_the_product_keeps_its_provenance_and_gets_no_origin_from_its_note(notes):
    item, _ = _upgraded(notes, "quote-1", provenance="product")
    assert (item.origin, item.provenance) == (None, "product")


def test_a_peers_item_with_no_origin_is_of_the_other_bounded_context(notes):
    item, _ = _upgraded(notes, "Asked.", provenance="peer")
    assert (item.origin, item.provenance) == (None, "other-bounded-context")


@pytest.mark.parametrize("note, wanted", [("quote-1", "quote-1"), ("Asked.", None)])
def test_an_item_derived_from_one_that_is_gone_is_read_as_derived_from_none_and_is_named(notes, note, wanted):
    item, told = _upgraded(notes, note, "derives_from: i40\n")
    assert item.origin == wanted and len(told) == 1 and "i1.md" in told[0] and "i40" in told[0]


def test_the_origin_is_written_where_work_writes_it_and_every_other_line_kept(notes):
    _write(notes.backlog / "i2.md", HEAD.replace("/i1\n", "/i2\n") % ("own", "") + BODY % "Asked.")
    _upgraded(notes, "quote-1", "derives_from:\n  - i2\nquotes: [quote-3]\ngo_ahead: granted\n")
    text = (notes.backlog / "i1.md").read_text()
    assert "status: idea\nvalue:\ndepends_on: []\norigin: i2\nquotes: [quote-3]\ngo_ahead: granted\n---\n" in text, text


def test_an_item_with_an_origin_loses_its_provenance_alone(notes):
    item, _ = _upgraded(notes, "quote-1", "origin: quote-2\n")
    assert (item.origin, item.provenance) == ("quote-2", None)


def test_an_item_that_does_not_read_is_left_and_named(notes):
    _write(notes.backlog / "i3.md", "# No header\n\n## Notes\n\nquote-1\n")
    changes = step.plan(notes.folder)
    assert changes.texts == {} and len(changes.notes) == 1 and "i3.md" in changes.notes[0]
