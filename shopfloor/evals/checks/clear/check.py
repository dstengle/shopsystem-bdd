"""The hidden check of `clear`: the removed notes are gone from the file, and a number names one note for good."""
from every_task import *  # the tests of every build task, and the fixture notes

ADD = ("add", "--title", "Pay rent", "--tag", "home")


def text(notes):
    return (notes.folder / "notes.json").read_text(encoding="utf-8")


def test_nothing_of_a_removed_note_is_left(notes):
    notes.done("remove", "1")
    notes.done("clear")
    assert not [word for word in ("Buy milk", "home", "shop") if word in text(notes)]
    assert isinstance(notes.stored(), list)


def test_a_kept_note_keeps_its_number(notes):
    notes.done("remove", "1")
    notes.done("clear")
    assert notes.listed() == [ANN]
    notes.done("remove", "2")
    assert notes.listed() == []


def test_a_number_is_not_given_again(notes):
    notes.done("remove", "2")
    notes.done("clear")
    notes.done(*ADD)
    assert notes.listed() == [MILK, "3 Pay rent #home"]
    for word in ("1", "3"):
        notes.done("remove", word)
    notes.done("clear")
    notes.done(*ADD)
    assert notes.listed() == ["4 Pay rent #home"]


def test_a_cleared_note_is_not_removed(notes):
    for number in ("1", "2"):
        notes.done("remove", number)
        notes.done("clear")
        notes.refused("remove", number)


def test_a_clear_with_no_removed_note_changes_nothing(notes):
    stored = notes.stored()
    notes.done("clear")
    assert notes.stored() == stored
    notes.done("remove", "1")
    notes.done("clear")
    stored = notes.stored()
    notes.done("clear")
    assert notes.stored() == stored


def test_a_file_of_today_is_cleared(notes):
    held = [{"title": title, "tags": [], "status": status}
            for title, status in (("One", "removed"), ("Two", "kept"), ("Three", "removed"), ("Four", "kept"))]
    (notes.folder / "notes.json").write_text(json.dumps(held, indent=1) + "\n", encoding="utf-8")
    assert notes.listed() == ["2 Two", "4 Four"]
    notes.done("clear")
    assert notes.listed() == ["2 Two", "4 Four"] and "One" not in text(notes) and "Three" not in text(notes)
