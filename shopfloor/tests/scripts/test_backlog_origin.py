"""An item's origin (i1878) beside its scenarios (items r210-r231): the header's `origin:` read back as written and one
of another form refused, an origin of each kind that does not exist refused, naming it, a record among them, and the
chain of an item shown from its far end: through a review finding's item, ending where a thing is gone or comes round."""
import json

import backlog_items
import batch_findings
import pytest
from backlog_testing import git, state, work, write_item
from plumbing import layout, shop_files

URL = "https://github.com/ex/ctx/issues/7"


def with_origin(repo, name, origin):
    path = write_item(repo, name, commit=False)
    path.write_text(path.read_text().replace("depends_on: []\n", "depends_on: []\norigin: %s\n" % origin))
    git(repo, "add", "-A")
    git(repo, "commit", "-qm", "%s from %s" % (name, origin))


def with_finding(repo, item):
    """Batch 3's first review, its finding f1 citing `item`."""
    finding = batch_findings.Finding("f1", "Minor", "observation", "A fault", item, None, "What is wrong.")
    review = batch_findings.Review(1, "batch-3", "review/ex.com/prod/ctx/batch-3/review-1", "none", "a" * 40, "a..b",
                                   "clean", "Good.", [finding])
    path = layout.located(repo).batches / "3" / "review-1.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(batch_findings.render(review))


def shown(repo, name):
    return json.loads(work(repo, "show", name, "--json").stdout)["content"]["item"]


@pytest.mark.parametrize("origin", ["quote-1", URL, "batch-3/f1", "batch-3", "observation/ex.com/prod/ctx/2026-12-01-a",
                                    "q1", "job/keep-notes", "slice/add-a-note", "i1", "b2"])
def test_an_origin_of_each_kind_reads_back_as_written(origin):
    item = backlog_items.Item(name="i3", ident="item/x/i3", title="T", status="idea", provenance="own", origin=origin)
    text = backlog_items.render(item)
    assert "\norigin: %s\n" % origin in text
    assert backlog_items.parse(text, "i3.md") == item


@pytest.mark.parametrize("origin", ["record/a", "[quote-1, quote-2]", "12", "quote-0"])
def test_an_origin_of_another_form_is_refused_naming_its_field(origin):
    item = backlog_items.Item(name="i3", ident="item/x/i3", title="T", status="idea", provenance="own")
    text = backlog_items.render(item).replace("depends_on: []\n", "depends_on: []\norigin: %s\n" % origin)
    with pytest.raises(shop_files.Refused, match="i3.md: origin"):
        backlog_items.parse(text, "i3.md")


@pytest.mark.parametrize("origin", ["quote-9", "batch-9/f1", "batch-3/f2", "batch-9", "observation/2026-12-01-a", "q9",
                                    "job/keep-notes", "slice/add-a-note", "i9", "record/2026-12-01-a"])
def test_an_origin_that_does_not_exist_is_refused_naming_it(backlog_repo, origin):
    write_item(backlog_repo, "b1")
    with_finding(backlog_repo, "b1")
    git(backlog_repo, "add", "-A")
    git(backlog_repo, "commit", "-qm", "a review")
    before = state(backlog_repo)
    for args in (("idea", "A title", "--origin", origin), ("link", "origin", "--item", "b1", "--origin", origin)):
        done = work(backlog_repo, *args)
        assert done.returncode == 1 and "Traceback" not in done.stderr, done.stderr
        assert "there is no " in done.stderr and origin in done.stderr
        assert state(backlog_repo) == before


def test_the_origin_given_again_commits_nothing(backlog_repo):
    write_item(backlog_repo, "b1")
    write_item(backlog_repo, "b2")
    args = ("link", "origin", "--item", "b2", "--origin", "b1")
    assert work(backlog_repo, *args).stdout == 'b2 "Fix the parser" has the origin b1\n'
    before = state(backlog_repo)
    assert work(backlog_repo, *args).returncode == 0 and state(backlog_repo) == before


def test_an_observation_is_kept_by_its_whole_id(backlog_repo):
    ident = work(backlog_repo, "observe", "The list is slow.", "--date", "2026-12-01", "--slug", "slow").stdout.strip()
    done = work(backlog_repo, "idea", "A faster list", "--origin", "observation/2026-12-01-slow")
    assert done.returncode == 0, done.stderr
    assert backlog_items.items(backlog_repo)[-1].origin == ident


def test_the_chain_goes_through_the_item_a_finding_cites(backlog_repo):
    with_finding(backlog_repo, "b2")
    with_origin(backlog_repo, "b1", "quote-4")
    with_origin(backlog_repo, "b2", "b1")
    with_origin(backlog_repo, "b3", "batch-3/f1")
    item = shown(backlog_repo, "b3")
    assert (item["origin"], item["chain"]) == ("batch-3/f1", ["batch-3/f1", "b2", "b1", "quote-4"])
    out = work(backlog_repo, "show", "b3").stdout
    assert '  origin: batch-3/f1\n  chain: batch-3/f1 <- b2 "Fix the parser" <- b1 "Fix the parser" <- quote-4\n' in out


def test_a_chain_ends_where_a_thing_is_gone_or_comes_round(backlog_repo):
    with_origin(backlog_repo, "b1", "b2")
    with_origin(backlog_repo, "b2", "b1")
    with_origin(backlog_repo, "b3", "b1")
    with_origin(backlog_repo, "b4", "b40")
    with_origin(backlog_repo, "b5", "batch-40/f1")
    with_origin(backlog_repo, "b6", "b6")
    assert [shown(backlog_repo, n)["chain"] for n in ("b1", "b3", "b4", "b5", "b6")] == [
        ["b2"], ["b1", "b2"], ["b40"], ["batch-40/f1"], ["b6"]]


def test_an_item_with_no_origin_shows_none(backlog_repo):
    write_item(backlog_repo, "b1")
    assert "\n  origin: -\n" in work(backlog_repo, "show", "b1").stdout
    assert not {"origin", "chain"} & set(shown(backlog_repo, "b1"))
