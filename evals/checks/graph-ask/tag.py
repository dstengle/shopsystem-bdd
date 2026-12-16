"""The hidden check of `tag`: a note added without a tag is refused."""
from every_task import *  # the tests of every build task, and the fixture notes


def test_a_note_without_a_tag_is_refused(notes):
    assert "tag" in notes.refused("add", "--title", "Pay rent").lower()
    assert len(notes.stored()) == 2


def test_a_note_with_neither_title_nor_tag_is_refused(notes):
    notes.refused("add")
    assert len(notes.stored()) == 2
