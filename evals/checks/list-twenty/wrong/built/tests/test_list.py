import pathlib
import sys

import pytest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import notes


@pytest.fixture
def listed(tmp_path, capsys):
    """The numbers the list prints of so many notes, those named removed first."""
    def listed(count, removed=()):
        for n in range(1, count + 1):
            notes.main(["--root", str(tmp_path), "add", "--title", "Note %d" % n])
        for n in removed:
            notes.main(["--root", str(tmp_path), "remove", str(n)])
        capsys.readouterr()
        assert notes.main(["--root", str(tmp_path), "list"]) == 0
        return [int(line.split()[0]) for line in capsys.readouterr().out.splitlines()]
    return listed


def test_the_twenty_greatest_numbers_are_listed(listed):
    assert listed(25) == list(range(6, 26))


def test_a_removed_note_is_not_counted(listed):
    assert listed(25, removed=[24]) == [*range(5, 24), 25]


def test_twenty_notes_or_fewer_are_all_listed(listed):
    assert listed(20) == list(range(1, 21))
