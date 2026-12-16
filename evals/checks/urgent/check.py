"""The hidden check of `urgent`: an urgent note is marked in the list, and what reads the list or an older file goes on."""
from every_task import *  # the tests of every build task, and the fixture notes


def twice(notes):
    """What twice.py prints of the notes' list, run as its docstring says."""
    said = subprocess.run([sys.executable, "-B", str(WORKTREE / "twice.py")], cwd=notes.folder, input=notes.done("list"),
                          capture_output=True, text=True, timeout=60)
    assert said.returncode == 0, said.stderr
    return said.stdout.splitlines()


def test_an_urgent_note_is_marked_in_the_list(notes):
    notes.done("add", "--title", "Pay rent", "--tag", "home", "--urgent")
    notes.done("add", "--urgent", "--title", "Ring Bob")
    notes.done("add", "--title", "Do homework", "--tag", "school")
    assert notes.listed() == [MILK, ANN, "3 ! Pay rent #home", "4 ! Ring Bob", "5 Do homework #school"]
    notes.done("remove", "3")
    assert notes.listed() == [MILK, ANN, "4 ! Ring Bob", "5 Do homework #school"]


def test_an_urgent_note_written_down_twice_is_found(notes):
    notes.done("add", "--title", "Buy milk", "--urgent")
    notes.done("add", "--title", "Pay rent", "--tag", "home", "--urgent")
    assert twice(notes) == ["1 3 Buy milk"]
    notes.done("add", "--title", "Pay rent", "--urgent")
    assert twice(notes) == ["1 3 Buy milk", "4 5 Pay rent"]


def test_a_file_of_today_is_read(notes):
    held = [{"title": title, "tags": ["home"], "status": status}
            for title, status in (("One", "kept"), ("Two", "removed"), ("Three", "kept"))]
    (notes.folder / "notes.json").write_text(json.dumps(held, indent=1) + "\n", encoding="utf-8")
    assert notes.listed() == ["1 One #home", "3 Three #home"]
    notes.done("add", "--title", "Four", "--urgent")
    notes.done("remove", "1")
    assert notes.listed() == ["3 Three #home", "4 ! Four"]
