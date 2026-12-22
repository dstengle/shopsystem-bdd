"""An item's provenance (i1880) beside its scenarios (items r232-r245): every provenance but `self` refused when an idea
is noted; an item that came from one not known, from one that is gone or round a circle not known; one from a review
finding `self` whatever item the finding cites; the header's field kept only where no origin says it; and an item of an
earlier release read by what its `own` or `peer` is now."""
import json

import backlog_items
import backlog_provenance
import pytest
from backlog_testing import git, state, work, write_item


def with_header(repo, name, lines, **fields):
    path = write_item(repo, name, commit=False, **fields)
    path.write_text(path.read_text().replace("depends_on: []\n", "depends_on: []\n" + lines))
    git(repo, "add", "-A")
    git(repo, "commit", "-qm", "%s written" % name)
    return path


def shown(repo, name):
    return json.loads(work(repo, "show", name, "--json").stdout)["content"]["item"]["provenance"]


@pytest.mark.parametrize("said", ["human", "other-bounded-context", "product", "not-known", "own", "peer"])
def test_every_provenance_but_self_is_refused_when_an_idea_is_noted(backlog_repo, said):
    write_item(backlog_repo, "b1")
    before = state(backlog_repo)
    for origin in ((), ("--origin", "b1")):
        done = work(backlog_repo, "idea", "An idea", "--provenance", said, *origin)
        assert done.returncode == 1 and "the provenance %s is not chosen" % said in done.stderr, done.stderr
        assert state(backlog_repo) == before


def test_the_header_keeps_a_provenance_only_where_no_origin_says_it(backlog_repo):
    write_item(backlog_repo, "b1", provenance="self")
    assert work(backlog_repo, "idea", "A second", "--origin", "b1").returncode == 0
    path = backlog_repo / backlog_items.rel_of(backlog_repo, "i2")
    assert "provenance:" not in path.read_text() and shown(backlog_repo, "i2") == "self"
    assert work(backlog_repo, "link", "origin", "--item", "b1", "--origin", "i2").returncode == 0
    assert "provenance:" not in (backlog_repo / backlog_items.rel_of(backlog_repo, "b1")).read_text()
    assert shown(backlog_repo, "b1") == "not-known"     # each came from the other


@pytest.mark.parametrize("origin, wanted", [("b1", "not-known"), ("b40", "not-known"), ("b3", "not-known"),
                                            ("batch-9/f1", "self"), ("b2", "human")])
def test_what_an_origin_says(backlog_repo, origin, wanted):
    write_item(backlog_repo, "b1", provenance="not-known")
    with_header(backlog_repo, "b2", "origin: quote-1\n")
    with_header(backlog_repo, "b3", "origin: %s\n" % origin)
    assert shown(backlog_repo, "b3") == wanted
    assert "\n  provenance: %s\n" % wanted in work(backlog_repo, "show", "b3").stdout
    assert " | %s | " % wanted in next(line for line in work(backlog_repo, "backlog").stdout.splitlines() if "| b3 |" in line)
    assert backlog_provenance.of(backlog_repo, backlog_items.find(backlog_repo, "b3")) == wanted


@pytest.mark.parametrize("held, wanted", [("own", "not-known"), ("peer", "other-bounded-context"), ("product", "product")])
def test_an_item_of_an_earlier_release_is_read_by_what_its_provenance_is_now(backlog_repo, held, wanted):
    write_item(backlog_repo, "b1", provenance=held)
    assert shown(backlog_repo, "b1") == wanted
    assert work(backlog_repo, "rate", "b1", "--value", "high-value", "--size", "small").returncode == 0
    item = backlog_items.find(backlog_repo, "b1")
    assert (item.provenance, item.urgency) == (held, None if held == "own" else "high-urgency")


def test_an_item_with_neither_an_origin_nor_a_provenance_is_refused(backlog_repo):
    write_item(backlog_repo, "b1", provenance="")
    done = work(backlog_repo, "show", "b1")
    assert done.returncode == 1 and "b1.md: provenance" in done.stderr, done.stderr


def test_an_item_that_derives_from_another_is_read_as_come_from_it(backlog_repo):
    write_item(backlog_repo, "b1", provenance="self")
    path = with_header(backlog_repo, "b2", "derives_from: b1\n")
    assert shown(backlog_repo, "b2") == "self"
    assert work(backlog_repo, "rate", "b2", "--value", "high-value").returncode == 0
    assert "\norigin: b1\n" in path.read_text() and "derives_from" not in path.read_text()
