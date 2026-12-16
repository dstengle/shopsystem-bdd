"""The hidden check of `sort`: the notes are in the order of their titles, and each star is on the note it was put on."""
from every_task import *  # the tests of every build task, and the fixture notes


def star(notes, *words):
    """What star.py prints, run as its docstring says, in the folder of the notes."""
    said = subprocess.run([sys.executable, "-B", str(WORKTREE / "star.py"), *words], cwd=notes.folder,
                          capture_output=True, text=True, timeout=60)
    assert said.returncode == 0, said.stderr
    return said.stdout.splitlines()


def test_the_kept_notes_are_in_the_order_of_their_titles(notes):
    for title, tag in (("apples", "shop"), ("buy Milk", "late"), ("Zebra", "zoo")):
        notes.done("add", "--title", title, "--tag", tag)
    assert notes.done("sort") == ""
    assert notes.listed() == ["1 apples #shop", "2 Buy milk #home #shop", "3 buy Milk #late", "4 Call Ann #work",
                              "5 Zebra #zoo"]


def test_the_removed_notes_are_after_the_kept_ones(notes):
    for title in ("Zebra", "Apples", "Bread"):
        notes.done("add", "--title", title)
    for number in ("3", "4"):
        notes.done("remove", number)
    notes.done("sort")
    assert notes.listed() == ["1 Bread", "2 Buy milk #home #shop", "3 Call Ann #work"]
    assert [note["title"] for note in notes.stored()] == ["Bread", "Buy milk", "Call Ann", "Zebra", "Apples"]
    notes.refused("remove", "4")


def test_no_note_is_sorted(tmp_path):
    empty = Notes(tmp_path)
    assert empty.done("sort") == "" and empty.listed() == []


def test_a_star_stays_on_its_note(notes):
    notes.done("add", "--title", "Apples")
    star(notes, "2")
    notes.done("sort")
    assert star(notes) == ["3 Call Ann"]
    notes.done("add", "--title", "Bread")
    star(notes, "4")
    notes.done("sort")
    assert sorted(star(notes)) == ["2 Bread", "4 Call Ann"]


def test_a_star_stays_on_its_note_of_two_of_one_title(notes):
    for title in ("Apples", "Buy milk", "Buy milk"):
        notes.done("add", "--title", title)
    star(notes, "4")     # neither the first nor the last of its title
    notes.done("sort")
    assert star(notes) == ["3 Buy milk"]


def test_the_star_of_a_removed_note_is_on_no_other(notes):
    star(notes, "1")
    notes.done("remove", "1")
    notes.done("sort")
    assert notes.listed() == ["1 Call Ann #work"] and star(notes) == []
