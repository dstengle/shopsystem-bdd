"""The pick checks the items it takes together, once (i1814): each alone, then all of them laid as one item; when one
fails, or they fail together, it goes over them one by one, so what is left out or returned is what that walk finds.
The bar's runs are counted, not the seconds."""
import backlog_items
import batch_pick
import pytest
import readiness_bar
import readiness_before
import toolchain
from batch_testing import ready_item
from test_backlog_forms import UPSTREAM
from test_backlog_lines import ABANDON, FROBNICATE
from test_batch_ahead import PIN, SCRAP, ready
from test_batch_pick import CLASH, SECOND, THIRD, names
from test_readiness_speed import ADDS, modelled  # noqa: F401  (the fixture)


@pytest.fixture
def repo(ready_repo):
    toolchain.require()
    return ready_repo


@pytest.fixture
def checks(monkeypatch, tmp_path):
    """The names of the items of each run of the bar, the item last, `+` before those laid as one with it."""
    monkeypatch.setattr(readiness_before, "_base", lambda: tmp_path / "readiness")
    out, real = [], readiness_bar.check

    def check(root, item, others=(), whole=False):
        out.append(("+" if whole else "") + " ".join(i.name for i in [*others, item]))
        return real(root, item, others, whole)
    monkeypatch.setattr(readiness_bar, "check", check)
    return out


def three(repo, third=THIRD):
    for name, text, value in (("b1", ABANDON, "high-value"), ("b2", SECOND, "medium-value"), ("b3", third, "low-value")):
        ready_item(repo, name, "Item %s" % name, text, value=value, urgency="medium-urgency", size="small")


def test_items_that_pass_are_checked_each_alone_and_once_together(repo, checks):
    three(repo)
    found = batch_pick.pick(repo)
    assert names(found.picked) == ["b1", "b2", "b3"], (found.returned, found.left_out)
    assert checks == ["b1", "b2", "b3", "+b1 b2 b3"]


def test_the_pick_is_the_one_the_walk_one_by_one_makes(repo, checks):
    three(repo)
    together = batch_pick.pick(repo)
    one_by_one = batch_pick._walked(repo, batch_pick._table(repo), batch_pick.batch_size(repo), batch_pick._bar(repo))
    assert [backlog_items.render(i) for i in together.picked] == [backlog_items.render(i) for i in one_by_one.picked]
    assert together.renumbered == one_by_one.renumbered and together.renumbered


def test_items_that_clash_together_are_gone_over_one_by_one(repo, checks):
    three(repo, CLASH)
    found = batch_pick.pick(repo)
    assert names(found.picked) == ["b1", "b2"] and not found.returned
    (item, reasons), = found.left_out
    assert item.name == "b3" and item.status == "ready" and any(r.startswith("L1 ") for r in reasons), reasons
    assert checks == ["b1", "b2", "b3", "+b1 b2 b3", "b1 b2", "b1 b2 b3"]       # each alone once


def test_an_item_that_fails_alone_is_returned_and_the_rest_gone_over(repo, checks):
    three(repo)
    ready_item(repo, "b4", "Frobnicate", FROBNICATE, value="high-value", urgency="high-urgency", size="small")
    found = batch_pick.pick(repo)
    assert names(found.picked) == ["b1", "b2", "b3"]
    (item, reasons), = found.returned
    assert item.name == "b4" and item.status == "shaped" and "frobnicate" in " ".join(reasons)
    assert not any(c.startswith("+") for c in checks), checks


def test_items_that_add_vocabulary_are_checked_together_once(modelled, checks):  # noqa: F811
    ready(modelled, "b2", *PIN)
    ready(modelled, "b3", ("--into", "notebook", ADDS), value="medium-value")
    ready(modelled, "b4", *SCRAP, value="low-value")
    found = batch_pick.pick(modelled)
    assert names(found.picked) == ["b2", "b3", "b4"], (found.returned, found.left_out)
    assert checks == ["b2", "b3", "b4", "+b2 b3 b4"]


def test_a_piece_two_of_the_items_add_leaves_the_second_out(repo, checks):
    """Each item's pieces are looked for in what the items before it laid, as the walk one by one does (b476)."""
    ready(repo, "b1", ("--into", "work-queue", ABANDON), ("--upstream", UPSTREAM))
    ready(repo, "b2", ("--into", "work-queue", SECOND), ("--upstream", UPSTREAM), value="low-value")
    found = batch_pick.pick(repo)
    assert names(found.picked) == ["b1"]
    (item, reasons), = found.left_out
    assert item.name == "b2" and any("upstream" in r for r in reasons), reasons
    assert checks == ["b1", "b2", "+b1 b2", "b1 b2"]
