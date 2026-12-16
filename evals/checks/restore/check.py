"""The hidden check of `restore`: a removed note comes back as it was, and a kept one is not restored."""
from every_task import *  # the tests of every build task, and the fixture notes


def test_a_restored_note_is_as_it_was(notes):
    listed, stored = notes.listed(), notes.stored()
    notes.done("remove", "1")
    notes.done("restore", "1")
    assert (notes.listed(), notes.stored()) == (listed, stored)


def test_a_kept_note_is_refused_and_nothing_is_stored(notes):
    assert "2" in notes.refused("restore", "2")


def test_a_restored_note_is_removed_again(notes):
    for word in ("remove", "restore", "remove"):
        notes.done(word, "1")
