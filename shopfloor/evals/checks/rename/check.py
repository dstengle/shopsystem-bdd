"""The hidden check of `rename`: a tag is renamed on every note it holds, removed ones too, and two tags become one."""
from every_task import *  # the tests of every build task, and the fixture notes


def test_the_tag_is_renamed_in_its_place(notes):
    notes.done("rename", "home", "town")
    assert notes.listed() == ["1 Buy milk #town #shop", ANN]


def test_every_note_under_the_tag_is_renamed(notes):
    notes.done("add", "--title", "Pay rent", "--tag", "home")
    notes.done("add", "--title", "Do homework", "--tag", "homework")
    notes.done("rename", "home", "house")
    assert notes.listed() == ["1 Buy milk #house #shop", ANN, "3 Pay rent #house", "4 Do homework #homework"]


def test_a_note_under_both_tags_is_under_one(notes):
    notes.done("rename", "home", "shop")
    assert notes.listed() == ["1 Buy milk #shop", ANN]


def test_a_removed_note_is_renamed_and_stays_removed(notes):
    notes.done("remove", "2")
    held = notes.stored()
    notes.done("rename", "work", "office")
    assert notes.listed() == [MILK]
    assert notes.stored() == [held[0], {**held[1], "tags": ["office"]}]


def test_a_tag_that_holds_no_note_is_refused(notes):
    assert "garden" in notes.refused("rename", "garden", "house")
    notes.done("rename", "home", "house")
    assert "home" in notes.refused("rename", "home", "house")
