"""b883 (batches r232): the items the review limit left out tried again by batch_pick's `again` once an item picked
before them is given back at opening: picked after the kept items when they fit without the given-back item's
estimate, left out when they still do not, and the first taken whatever its estimate when nothing is kept."""
import re

import backlog_items
import batch_estimate
import batch_pick
import pytest
import toolchain
from backlog_testing import git
from batch_testing import ready_item
from plumbing import layout
from test_backlog_lines import ABANDON
from test_batch_pick import SECOND, THIRD, names


@pytest.fixture
def repo(ready_repo):
    toolchain.require()
    ready_item(ready_repo, "b1", "Given back", ABANDON, value="high-value", urgency="high-urgency", size="large")
    ready_item(ready_repo, "b2", "Kept", SECOND, value="medium-value", urgency="medium-urgency", size="small")
    ready_item(ready_repo, "b3", "Displaced", THIRD, value="low-value", urgency="low-urgency", size="small")
    return ready_repo


def _limit(repo, size):
    layout.located(repo).delivery.write_text("[review]\nsize = %d\n" % size)
    git(repo, "add", "-A")
    git(repo, "commit", "-q", "-m", "limit")


def _estimate(repo, name):
    return batch_estimate.estimate(backlog_items.find(repo, name))


def _kept(pick, name):
    return next(i for i in pick.picked if i.name == name)


def test_an_item_the_given_back_one_displaced_is_picked_after_the_kept(repo):
    _limit(repo, _estimate(repo, "b1") + _estimate(repo, "b2"))
    first = batch_pick.pick(repo)
    assert sorted(names(first.picked)) == ["b1", "b2"] and first.over == ("b3",), (first.returned, first.left_out)
    kept = _kept(first, "b2")
    found = batch_pick.again(repo, [kept], [i for i, _ in first.left_out])
    assert names(found.picked) == ["b3"] and not found.left_out, (found.returned, found.left_out)
    ids = [re.findall(r"\[([gr]\d+)\]", i.sections["Requirements"]) for i in (kept, found.picked[0])]
    assert not set(ids[0]) & set(ids[1]), ids      # renumbered past the kept item's ids


def test_an_item_that_still_exceeds_the_limit_stays_left_out(repo):
    _limit(repo, _estimate(repo, "b1") + _estimate(repo, "b2"))
    first = batch_pick.pick(repo)
    found = batch_pick.again(repo, first.picked, [i for i, _ in first.left_out])     # both kept: no share freed
    assert names(found.picked) == [] and found.over == ("b3",), (found.returned, found.left_out)


def test_with_nothing_kept_the_first_item_is_picked_whatever_its_estimate(repo):
    _limit(repo, 1)
    first = batch_pick.pick(repo)
    over = [i for i, _ in first.left_out]
    assert len(first.picked) == 1 and names(over) == list(first.over) and len(over) == 2
    found = batch_pick.again(repo, [], over)
    assert names(found.picked) == names(over[:1]) and found.over == (over[1].name,), (found.returned, found.left_out)
