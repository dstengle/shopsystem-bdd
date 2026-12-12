"""The hidden check of `title`: the refusal to remove a removed note again names the note's title."""
from every_task import *  # the tests of every build task, and the fixture notes


def test_the_refusal_names_the_title_of_the_note(notes):
    notes.done("remove", "2")
    said = notes.refused("remove", "2")
    assert "Call Ann" in said and "Buy milk" not in said


def test_a_kept_note_is_removed_as_before(notes):
    said = notes.run("remove", "2")
    assert (said.returncode, said.stderr) == (0, "")
