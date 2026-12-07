"""The roadmap's orders (b1209), beside features/epics.feature, whose scenarios cannot tell them from the items' and
epics' numbers: items of no dependency between them by value, the highest first; a dependency before its value; epics
by rank, an unranked one after the ranked; and an epic's file keeping its rank."""
import backlog_items
import epic
import epic_roadmap


def item(n, value=None, depends_on=()):
    return backlog_items.Item("b%d" % n, "item/ex.com/prod/ctx/b%d" % n, "Title %d" % n, "idea", "own", value=value,
                              depends_on=depends_on)


def an_epic(n, rank=None, status="started"):
    name = "epic-%d" % n
    return epic.Epic(name, "epic/ex.com/prod/ctx/%s" % name, status, "Title %d" % n, "Goal %d" % n, rank=rank)


def names(items):
    return [i.name for i in items]


def test_items_of_no_dependency_go_by_value_the_highest_first():
    items = [item(1, "low-value"), item(2), item(3, "high-value"), item(4, "medium-value")]
    assert names(epic.ordered(items, epic_roadmap.by_value)) == ["b3", "b4", "b1", "b2"]


def test_a_prerequisite_goes_before_an_item_of_higher_value():
    items = [item(1, "high-value", depends_on=("b2",)), item(2, "low-value"), item(3, "low-value")]
    assert names(epic.ordered(items, epic_roadmap.by_value)) == ["b2", "b1", "b3"]


def test_a_high_value_item_of_no_dependency_goes_before_a_low_value_prerequisite():
    items = [item(1, "high-value", depends_on=("b3",)), item(2, "high-value"), item(3, "low-value")]
    assert names(epic.ordered(items, epic_roadmap.by_value)) == ["b2", "b3", "b1"]


def test_epics_go_by_rank_and_an_unranked_one_last():
    epics = [an_epic(1), an_epic(2, 3), an_epic(3, 1)]
    assert [e.name for e in sorted(epics, key=epic_roadmap.by_rank)] == ["epic-3", "epic-2", "epic-1"]


def test_an_epic_file_keeps_its_rank():
    ranked, rel = an_epic(4, 2), "4.md"
    assert epic.parse(epic.render(ranked), rel) == ranked
    assert epic.parse(epic.render(an_epic(5)), rel).rank is None
