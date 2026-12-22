"""decision_read (i1782): the judgement decisions listed and design-decisions read whole."""
import decision_read
import pytest
from plumbing import layout
from plumbing.shop_files import Refused

ID = "design-decision/ex.com/prod/ctx/%s"


def write(root, number, slug, tier="judgement", status="accepted"):
    folder = layout.default(root).decisions
    folder.mkdir(parents=True, exist_ok=True)
    text = ("---\nid: %s\nkind: design-decision\nsummary: What %s decides.\nstatus: %s\ntier: %s\n---\n\n# %s\n\n"
            "## Decision\n\nSo.\n" % (ID % slug, slug, status, tier, slug))
    (folder / ("%s-%s.md" % (number, slug))).write_text(text, encoding="utf-8")
    return text


def test_the_judgement_decisions_in_force_are_listed_by_number(tmp_path):
    write(tmp_path, "10000", "latest")
    write(tmp_path, "9999", "earlier")
    write(tmp_path, "0002", "replaced", status="superseded")
    write(tmp_path, "0003", "checked", tier="check")
    found = decision_read.judgement(tmp_path)
    assert [(one.ident, one.summary) for one in found] == [(ID % "earlier", "What earlier decides."),
                                                           (ID % "latest", "What latest decides.")]


def test_several_decisions_are_read_whole_each_once(tmp_path):
    one, two = write(tmp_path, "0001", "one"), write(tmp_path, "0002", "two", status="superseded")
    assert decision_read.read(tmp_path, [ID % "two", "0001", ID % "two"]) == [(ID % "two", two), (ID % "one", one)]


def test_a_short_name_is_the_whole_last_part_of_an_id(tmp_path):
    text = write(tmp_path, "0001", "one")
    write(tmp_path, "0002", "one-more")
    assert decision_read.read(tmp_path, ["one", ID % "one"]) == [(ID % "one", text)]
    with pytest.raises(Refused) as why:
        decision_read.read(tmp_path, ["one", "mor"])
    assert why.value.names == ["design-decision:mor"]


def test_every_decision_that_does_not_exist_is_named(tmp_path):
    write(tmp_path, "0001", "one")
    with pytest.raises(Refused) as why:
        decision_read.read(tmp_path, [ID % "one", ID % "gone", ID % "lost"])
    assert why.value.names == ["design-decision:" + ID % "gone", "design-decision:" + ID % "lost"]
    assert ID % "gone" in str(why.value) and ID % "lost" in str(why.value) and ID % "one" not in str(why.value)
