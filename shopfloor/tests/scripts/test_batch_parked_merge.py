"""batch_parked's `take_off` (reviews r44-r47, i1838) on a batch's branch by itself: a parked item's merges reverted once
each, a change an in-batch item made alike given back, and an entry its task changed after the gather taken out."""
from types import SimpleNamespace

import batch_changelog
import batch_parked
import pytest
from backlog_testing import git

LINES = "".join("line %d\n" % n for n in range(1, 10))


@pytest.fixture
def batch(tmp_path, monkeypatch):
    """`main` the batch's branch at its fork, holding `code.py`, and the branches of the items b1 and b2 from there."""
    monkeypatch.setattr(batch_parked.backlog_items, "find", lambda root, name: SimpleNamespace(name=name, title=name))
    git(tmp_path, "init", "-q", "-b", "main")
    git(tmp_path, "config", "user.email", "t@ex.com")
    git(tmp_path, "config", "user.name", "t")
    (tmp_path / "code.py").write_text(LINES)
    git(tmp_path, "add", "-A")
    git(tmp_path, "commit", "-q", "-m", "base")
    git(tmp_path, "branch", "one")
    git(tmp_path, "branch", "two")
    return SimpleNamespace(name="batch-1", branch="main", forked_from=git(tmp_path, "rev-parse", "HEAD").strip(), tasks=[
        SimpleNamespace(task="t1", item="b1", branch="one"), SimpleNamespace(task="t2", item="b2", branch="two")])


def _commit(tree, branch, path, text):
    git(tree, "checkout", "-q", branch)
    (tree / path).parent.mkdir(parents=True, exist_ok=True)
    (tree / path).write_text(text)
    git(tree, "add", "-A")
    git(tree, "commit", "-q", "-m", "change of %s" % branch)
    git(tree, "checkout", "-q", "main")


def _merge(tree, branch, item):
    git(tree, "merge", "-q", "--no-ff", "-m", "batch-1: %s\n\nItem: %s" % (item, item), branch)


def _take_off(tree, batch):
    """`take_off` with b1 parked and b2 in the batch."""
    mine = [(batch.tasks[1], SimpleNamespace(name="b2", title="b2"))]
    batch_parked.take_off(tree, tree, batch, mine, [], "work batch review")
    assert not git(tree, "status", "--porcelain")
    return git(tree, "rev-parse", "HEAD")


def test_each_merge_of_a_parked_item_is_reverted_once(tmp_path, batch):
    _commit(tmp_path, "one", "code.py", LINES.replace("line 1\n", "first\n"))
    _merge(tmp_path, "one", "b1")
    _commit(tmp_path, "two", "code.py", LINES.replace("line 9\n", "ninth\n"))
    _merge(tmp_path, "two", "b2")
    _commit(tmp_path, "one", "added.py", "x = 1\n")
    _merge(tmp_path, "one", "b1")
    head = _take_off(tmp_path, batch)
    assert (tmp_path / "code.py").read_text() == LINES.replace("line 9\n", "ninth\n")
    assert not (tmp_path / "added.py").exists()
    assert [item for _, item in batch_parked.merges(tmp_path, batch)] == ["b2"]
    assert _take_off(tmp_path, batch) == head, "a merge taken off is not reverted again"


def test_a_change_an_in_batch_item_made_alike_is_kept(tmp_path, batch):
    both = LINES.replace("line 5\n", "fifth\n")
    _commit(tmp_path, "one", "code.py", both.replace("line 1\n", "first\n"))
    _commit(tmp_path, "one", "alike.py", "x = 1\n")
    _commit(tmp_path, "two", "code.py", both)
    _commit(tmp_path, "two", "alike.py", "x = 1\n")
    _merge(tmp_path, "one", "b1")
    _merge(tmp_path, "two", "b2")
    _take_off(tmp_path, batch)
    assert (tmp_path / "code.py").read_text() == both and (tmp_path / "alike.py").read_text() == "x = 1\n"


def test_a_change_made_alike_is_kept_when_its_branch_has_a_later_fix_in_the_same_file(tmp_path, batch):
    both = LINES.replace("line 5\n", "fifth\n")
    _commit(tmp_path, "one", "code.py", both.replace("line 1\n", "first\n"))
    _commit(tmp_path, "one", "alike.py", "x = 1\n")
    _commit(tmp_path, "two", "code.py", both)
    _commit(tmp_path, "two", "alike.py", "x = 1\n")
    _merge(tmp_path, "one", "b1")
    _merge(tmp_path, "two", "b2")
    fixed = both.replace("line 9\n", "ninth\n")
    _commit(tmp_path, "two", "code.py", fixed)
    _commit(tmp_path, "two", "alike.py", "x = 2\n")
    _take_off(tmp_path, batch)
    assert (tmp_path / "code.py").read_text() == both and (tmp_path / "alike.py").read_text() == "x = 1\n"
    _merge(tmp_path, "two", "b2")
    assert (tmp_path / "code.py").read_text() == fixed and (tmp_path / "alike.py").read_text() == "x = 2\n"


def test_an_entry_changed_after_the_gather_is_taken_out_as_it_was_gathered(tmp_path, batch):
    rel = batch_changelog.entry(tmp_path, "batch-1", "t1")
    _commit(tmp_path, "one", rel, "- **one**\n  its second line\n")
    _merge(tmp_path, "one", "b1")
    _commit(tmp_path, "two", batch_changelog.entry(tmp_path, "batch-1", "t2"), "- **two**\n")
    _merge(tmp_path, "two", "b2")
    assert batch_changelog.gather(tmp_path, "batch-1", batch.tasks, ["b1", "b2"])
    _commit(tmp_path, "one", rel, "- **one, said otherwise**\n")
    _take_off(tmp_path, batch)
    assert batch_changelog.changelog(tmp_path).read_text() == "# Changelog\n\n## Unreleased\n\n- **two**\n"
