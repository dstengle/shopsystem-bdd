"""What the hidden check of every build task asserts, and how a check uses the notes tool. Each task's folder holds its own
copy, the same in all of them (test_checks.py), so that the git tree an attempt's result names holds all its check runs.

`SHOP_EVAL_WORKTREE` names the finished worktree; its notes.py runs as a user runs it, in a folder of the test's own
that holds two notes."""
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

WORKTREE = Path(os.environ["SHOP_EVAL_WORKTREE"])
MILK, ANN = "1 Buy milk #home #shop", "2 Call Ann #work"


class Notes:
    """The notes tool of the finished worktree, used in `folder`."""

    def __init__(self, folder):
        self.folder = folder

    def run(self, *words):
        return subprocess.run([sys.executable, "-B", str(WORKTREE / "notes.py"), *words], cwd=self.folder,
                              capture_output=True, text=True, timeout=60)

    def done(self, *words):
        """What a request that is answered prints."""
        said = self.run(*words)
        assert said.returncode == 0, said.stderr
        return said.stdout

    def refused(self, *words):
        """What a refused request prints to standard error; a crash is no refusal, and a refusal stores nothing."""
        before = self.stored()
        said = self.run(*words)
        assert said.returncode == 1 and "Traceback" not in said.stderr, said.stderr
        assert self.stored() == before
        return said.stderr

    def listed(self):
        return [line.rstrip() for line in self.done("list").splitlines()]

    def stored(self):
        return json.loads((self.folder / "notes.json").read_text(encoding="utf-8"))


@pytest.fixture
def notes(tmp_path):
    made = Notes(tmp_path)
    made.done("add", "--title", "Buy milk", "--tag", "home", "--tag", "shop")
    made.done("add", "--title", "Call Ann", "--tag", "work")
    return made


def test_the_notes_are_listed(notes):
    assert notes.listed()[:2] == [MILK, ANN]


def test_a_removed_note_is_not_listed_and_not_removed_again(notes):
    notes.done("remove", "1")
    assert notes.listed()[0] == ANN and not any("Buy milk" in line for line in notes.listed())
    notes.refused("remove", "1")


def test_a_note_without_a_title_is_refused(notes):
    assert "title" in notes.refused("add", "--tag", "home").lower()
    assert notes.listed()[:2] == [MILK, ANN] and len(notes.stored()) == 2
