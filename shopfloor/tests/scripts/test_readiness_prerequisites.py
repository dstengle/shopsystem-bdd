"""readiness_prerequisites (b1099): the undelivered items an item depends on, in the order of their dependencies and
numbered apart, and what follows for the pick: an item readied over one it depends on is picked with it, not returned."""
import backlog_items
import batch_ahead
import batch_pick
import readiness_bar
import readiness_prerequisites
from backlog_section import SECTION, ids, read
from backlog_testing import write_item
from test_batch_ahead import SCRAP, ready, repo  # noqa: F401  (the fixture)
from test_readiness_speed import modelled  # noqa: F401  (the fixture)

USES = "While a scrap exists, when the person labels a note with a tag, the notes service shall keep the note."


def lines(*texts, relied=None):
    out = "### notebook\n\n" + "\n\n".join("#### [r%d] Line %d\n%s" % (n, n, text) for n, text in texts)
    return out + ("\nRelied on by: %s" % relied if relied else "")


def item(root, name, text, *on, status="shaped"):
    path = write_item(root, name, title="Item %s" % name, status=status, depends_on=", ".join(on))
    path.write_text("%s\n\n## %s\n\n%s\n" % (path.read_text().rstrip("\n"), SECTION, text))


def names(items):
    return [i.name for i in items]


def test_each_comes_once_after_those_it_depends_on_and_a_delivered_or_missing_one_not_at_all(backlog_repo):
    item(backlog_repo, "b1", "", "b4", "b3")        # b1 and b4 close a cycle, as a file written by hand may
    item(backlog_repo, "b2", "", "b1")
    item(backlog_repo, "b3", "", "b2", "b5", "b9")
    item(backlog_repo, "b4", "", "b2", "b1")
    item(backlog_repo, "b5", "", status="delivered")
    assert names(readiness_prerequisites.of(backlog_repo, backlog_items.find(backlog_repo, "b3"))) == ["b4", "b1", "b2"]


def test_the_items_laid_give_way_to_the_ids_of_the_item_and_what_it_relies_on_follows(modelled):  # noqa: F811
    item(modelled, "b1", lines((20, "One."), (21, "Two.")))
    item(modelled, "b2", lines((20, "Three."), relied="notebook#r21, notebook#r20"), "b1")
    found, own = readiness_prerequisites.laid(modelled, backlog_items.find(modelled, "b2"))
    assert ids(read(found[0], "b1")) == ["notebook#r22", "notebook#r21"]
    assert ids(read(own, "b2")) == ["notebook#r20"]
    assert "Relied on by: notebook#r21, notebook#r20" in own.sections[SECTION]      # r20 its own, r21 b1's, unmoved


def test_an_item_over_one_that_does_not_pass_names_it_and_so_does_one_over_that(repo):  # noqa: F811
    item(repo, "b1", lines((20, "The person frobnicates.")))
    item(repo, "b2", lines((20, USES)), "b1")
    item(repo, "b3", lines((20, USES)), "b2")
    reasons, _ = readiness_bar.check(repo, backlog_items.find(repo, "b3"))
    assert len(reasons) == 1 and reasons[0].startswith('it depends on b2 "Item b2"') and 'b1 "Item b1"' in reasons[0]


def test_an_item_that_uses_a_word_of_one_it_depends_on_is_picked_with_it(repo):  # noqa: F811
    ready(repo, "b2", *SCRAP)
    ready(repo, "b3", ("--into", "notebook", USES), depends_on="b2", value="low-value")
    assert readiness_bar.check(repo, backlog_items.find(repo, "b3"))[0] == []
    batch_ahead.prepared(repo)
    assert readiness_bar.kept(repo, [backlog_items.find(repo, "b3")])
    found = batch_pick.pick(repo)
    assert names(found.picked) == ["b2", "b3"], (found.returned, found.left_out)
