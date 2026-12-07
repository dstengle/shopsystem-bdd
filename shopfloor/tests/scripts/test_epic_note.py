"""The release note's reading of git (b1213), beside features/epics.feature, whose scenarios tag the repository once:
an item delivered before the newest release tag left out and one delivered after it in, every delivered item where no
tag is reachable, the epic that holds one with its status, and a `--since` git does not know refused."""
import backlog_items
import epic
import epic_note
import pytest
from plumbing import layout
from plumbing.shop_files import Refused, git


def put(root, n, status):
    found = backlog_items.Item("b%d" % n, "item/ex.com/prod/ctx/b%d" % n, "Title %d" % n, status, "own")
    path = layout.located(root).backlog / ("b%d.md" % n)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(backlog_items.render(found))


def commit(root, message):
    git(root, "add", "-A")
    git(root, "commit", "-q", "-m", message)


def names(items):
    return [i.name for i in items]


def test_every_delivered_item_where_no_tag_is(backlog_repo):
    put(backlog_repo, 1, "delivered")
    put(backlog_repo, 2, "ready")
    commit(backlog_repo, "items")
    since, moved, loose = epic_note.note(backlog_repo)
    assert since is None and moved == [] and names(loose) == ["b1"]


def test_an_item_delivered_before_the_newest_tag_is_left_out(backlog_repo):
    put(backlog_repo, 1, "delivered")
    put(backlog_repo, 2, "ready")
    put(backlog_repo, 3, "ready")
    commit(backlog_repo, "items")
    git(backlog_repo, "tag", "v0.1.0")
    put(backlog_repo, 2, "delivered")
    put(backlog_repo, 4, "delivered")
    commit(backlog_repo, "delivered")
    since, _, loose = epic_note.note(backlog_repo)
    assert since == "v0.1.0" and names(loose) == ["b2", "b4"]
    assert names(epic_note.note(backlog_repo, "HEAD")[2]) == []


def test_the_epic_that_holds_a_delivered_item_comes_with_its_status(backlog_repo):
    put(backlog_repo, 1, "delivered")
    put(backlog_repo, 2, "delivered")
    found = epic.Epic("epic-1", "epic/ex.com/prod/ctx/epic-1", "closed", "Title", "Goal", items=["b1"])
    path = layout.located(backlog_repo).epics / "1.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(epic.render(found))
    commit(backlog_repo, "epic")
    lines = epic_note.shown(*epic_note.note(backlog_repo))
    assert lines.index('### epic-1 "Title" (closed)') < lines.index("- **Title 1** (b1).") < lines.index(
        "### In no epic") < lines.index("- **Title 2** (b2).")


def test_a_since_git_does_not_know_is_refused(backlog_repo):
    with pytest.raises(Refused, match="v9.9.9"):
        epic_note.note(backlog_repo, "v9.9.9")
