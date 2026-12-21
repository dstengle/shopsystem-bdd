"""The order the pick tries the ready items in (i1800): no second item of an epic while an item of another epic, or of
none, is left, then the items passed over in rank order; batch_ahead's items and `again` in the same order."""
import backlog_items
import batch_ahead
import batch_estimate
import batch_pick
import epic
import pytest
from backlog_testing import write_item
from plumbing import layout


@pytest.fixture
def repo(ready_repo):
    return ready_repo


def _items(repo, *names, **needs):
    for name in names:
        write_item(repo, name, title="Item %s" % name, status="ready", go_ahead="granted",
                   depends_on=needs.get(name, ""))


def _epic(repo, number, *items):
    folder = layout.located(repo).epics
    folder.mkdir(parents=True, exist_ok=True)
    made = epic.Epic("epic-%d" % number, "epic/ex.com/prod/ctx/epic-%d" % number, "started", "Epic %d" % number,
                     "Its goal.", [], list(items), number)
    (folder / ("%d.md" % number)).write_text(epic.render(made))


def _taken(repo, *names, refused=()):
    """The order `taking` gives the items in, each picked but the `refused`."""
    by_name, picked, order = {i.name: i for i in backlog_items.items(repo)}, [], []
    for item in batch_pick.taking(repo, [by_name[n] for n in names], by_name, picked):
        order.append(item.name)
        if item.name not in refused:
            picked.append(item)
    return order


def test_a_second_item_of_an_epic_comes_after_every_other_epic_and_loose_item(repo):
    _items(repo, "b1", "b2", "b3", "b4", "b5", "b6")
    _epic(repo, 1, "b1", "b2", "b3")
    _epic(repo, 2, "b4", "b5")
    assert _taken(repo, "b1", "b2", "b3", "b4", "b5", "b6") == ["b1", "b4", "b6", "b2", "b3", "b5"]


def test_an_epic_whose_item_was_not_picked_is_not_taken_yet(repo):
    _items(repo, "b1", "b2", "b3")
    _epic(repo, 1, "b1", "b2")
    assert _taken(repo, "b1", "b2", "b3", refused=("b1",)) == ["b1", "b2", "b3"]


def test_an_item_blocked_by_one_passed_over_comes_before_the_rest_passed_over(repo):
    _items(repo, "b1", "b2", "b3", "b4", b4="b2")
    _epic(repo, 1, "b1", "b2", "b3")
    assert _taken(repo, "b1", "b2", "b3", "b4") == ["b1", "b2", "b4", "b3"]


def test_an_item_blocked_by_none_of_them_is_never_taken(repo):
    write_item(repo, "b9", title="Later")
    _items(repo, "b1", "b2", b1="b9")
    assert _taken(repo, "b1", "b2") == ["b2"]


def test_the_states_prepared_ahead_follow_the_order(repo):
    _items(repo, "b1", "b2", "b3")
    _epic(repo, 1, "b1", "b2")
    layout.located(repo).delivery.write_text("batch_size = 2\n")
    assert [i.name for i in batch_ahead._likely(repo)] == ["b1", "b3"]


def test_the_second_pick_follows_the_order(repo, monkeypatch):
    _items(repo, "b1", "b2", "b3")
    _epic(repo, 1, "b1", "b2")
    monkeypatch.setattr(batch_pick.readiness_bar, "check", lambda *a: ([], []))
    kept, *over = [backlog_items.find(repo, n) for n in ("b1", "b2", "b3")]
    layout.located(repo).delivery.write_text("[review]\nsize = %d\n" % (3 * batch_estimate.estimate(kept)))
    assert [i.name for i in batch_pick.again(repo, [kept], over).picked] == ["b3", "b2"]
