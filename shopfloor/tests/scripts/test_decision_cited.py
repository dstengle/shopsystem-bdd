"""decision_cited's decision numbers read off an item's text and product_rework's rework slice id (i1698)."""
from types import SimpleNamespace

import decision_cited
import product_rework
from product_layer import WORDS


def test_a_number_a_list_and_a_range_are_read():
    text = "epic-20 (decision 0219); decisions 0216-0218 and 0101, 0102, and 0103; not 2026-12-17"
    assert decision_cited.numbers(text) == {"0219", "0216", "0217", "0218", "0101", "0102", "0103"}


def test_a_word_that_is_no_decision_names_none():
    assert decision_cited.numbers("Refined 2026-12-17 under directive-32") == set()


def test_an_item_naming_a_longer_id_that_starts_with_the_decision_s_id_does_not_cite_it():
    short = "design-decision/ex.com/prod/ctx/u4-is-checked"
    longer = SimpleNamespace(source=[], decisions=(), sections={"Notes": "Stands on %s-enforced-by-its-test." % short})
    exact = SimpleNamespace(source=[], decisions=(), sections={"Notes": "Stands on %s." % short})
    assert not decision_cited._item_cites(longer, {short}, None)
    assert decision_cited._item_cites(exact, {short}, None)


def test_the_rework_slice_id_is_of_the_slice_id_form():
    ident = product_rework.slice_id("design-decision/ex.com/prod/ctx/0219-slices", "notes.Add Note", "prod/keep-notes")
    assert ident == "rework-0219-slices-notes-add-note-keep-notes"
    assert WORDS.fullmatch(ident)
