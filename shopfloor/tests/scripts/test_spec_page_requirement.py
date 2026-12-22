"""What the page of a requirement says of where it came from and what became of it (capability pages, i1557), beside the
scenarios of features/pages.feature: the links alone lead from a retired requirement to the one in its place and on to
its test; a batch the item was put back from is not the one that brought it; the words of a retired requirement are those
its capability's file last held, also when the file moved since and another file has its name, and where they are lost the
page is the capability's and still says what is in its place; and which test modules bind a scenario."""
import re
import subprocess

import pages_artifact_testing as A
import pages_testing as P
import pytest
import spec_page_html
import spec_requirement_history
from plumbing import layout


def git(root, *args):
    subprocess.run(["git", *args], cwd=root, check=True, capture_output=True)


@pytest.fixture
def shop(tmp_path):
    """The shop in a folder of its repository."""
    git(tmp_path, "init", "-q", "-b", "main")
    root = tmp_path / "kitchens"
    root.mkdir()
    P.write(root)
    P.commit(tmp_path)
    P.history(root)
    return root


def opened(shop, name):
    return spec_page_html.opened(shop, name)


def opens(page):
    return [link["opens"] for link in page.links]


def test_the_links_lead_from_a_retired_requirement_to_the_one_in_its_place_and_its_test(shop):
    page = opened(shop, "kitchen#r1")
    assert "Retired from the capability" in page.html and "In its place:" in page.html
    assert "Its scenario" not in page.html and "Brought by" not in page.html      # no item wrote it
    page = opened(shop, opens(page)[-1])
    assert page.name == "kitchen#r2" and "It replaced" in page.html and "says &lt;open&gt;" in page.html
    assert "from pytest_bdd" in opened(shop, next(name for name in opens(page) if "test_" in name)).html


def without_reasons(shop):
    """The shop whose item cites no quote and whose batch has no review, which spec_page_why would link (i1576)."""
    lay = layout.default(shop)
    item = lay.backlog / "i1.md"
    item.write_text(item.read_text().replace(" The person said so in quote-5.", ""))
    (lay.batches / "4" / "review-1.md").unlink()


def test_a_requirement_retired_with_none_in_its_place_links_no_other(shop):
    without_reasons(shop)
    page = opened(shop, "kitchen#r5")
    assert opens(page) == ["kitchen", "i1", "batch-4", "utensils/spoon.py"] and "In its place" not in page.html


def test_a_batch_the_item_was_put_back_from_did_not_bring_it(shop):
    without_reasons(shop)
    batches = layout.default(shop).batches
    plan = (batches / "4" / "plan.md").read_text()
    for number, old, new in (("3", "| done |", "| pending |"), ("5", "status: merged", "status: abandoned"),
                             ("6", "| task |", "| what |"), ("12", "| done |", "| done |")):
        (batches / number).mkdir()
        (batches / number / "plan.md").write_text(plan.replace("batch-4", "batch-" + number).replace(old, new))
    assert [name for name in opens(opened(shop, "kitchen#r2")) if "batch" in name] == ["batch-4", "batch-12"]


def test_the_words_are_those_the_file_last_held_wherever_it_was(shop):
    kitchen = layout.default(shop).capability("kitchen")
    now = kitchen.read_text()
    for words in ("the kitchen service shall\n  keep the last name.", None):
        kitchen.write_text(now + "\n### [g1] Named again\n- [r1] When named, %s\n" % words if words else now)
        P.commit(shop)
    other = shop.parent / "other" / kitchen.relative_to(shop)       # of another context
    other.parent.mkdir(parents=True)
    for text in ("### [g1] Another\n- [r1] When elsewhere, no.\n", "# Kitchen\n"):
        other.write_text(text)
        P.commit(shop.parent)
    git(shop.parent, "mv", "kitchens", "rooms")
    P.commit(shop.parent)
    artifact = opened(shop.parent / "rooms", "kitchen#r1").artifact
    assert (artifact.title, artifact.text) == (
        "Named again", "- [r1] When named, the kitchen service shall\n  keep the last name.\n")


def test_where_the_words_are_lost_the_capability_says_what_is_in_its_place(tmp_path):
    P.write(tmp_path)       # no repository: git holds no word
    page = opened(tmp_path, "kitchen r1")
    assert page.artifact.name == "kitchen" and "kitchen#r1 is retired." in page.html
    assert "In its place: <a href=\"/kitchen%23r2\">" in page.html
    assert "is retired." not in opened(tmp_path, "kitchen").html


def test_the_test_modules_that_bind_the_scenario(shop):
    tests = (shop / P.module(shop)).parent
    (tests / "test_one.py").write_text("from pytest_bdd import scenario as bound\n\n\n@bound('kitchen.feature', "
                                       "'A drawer opened gives its spoon')\ndef test_it():\n    pass\n")
    (tests / "test_other.py").write_text("from pytest_bdd import scenarios\nscenarios('pantry.feature')\n")
    (tests / "test_broken.py").write_text("scenarios('kitchen.feature'\n")
    P.commit(shop)
    (tests / "test_new.py").write_text("from pytest_bdd import scenarios\nscenarios('kitchen.feature')\n")
    page = opened(shop, "kitchen#r2")
    assert [name.rpartition("/")[2] for name in opens(page) if "test_" in name] == ["test_kitchen.py", "test_one.py"]
    assert "test_new.py</p>" not in page.html and "test_new.py," in page.html       # named: git does not hold it yet
    (shop / P.module(shop)).unlink()
    (tests / "test_one.py").unlink()
    (tests / "test_new.py").unlink()
    assert "No test runs it." in opened(shop, "kitchen#r2").html


def test_what_the_lines_of_an_item_write_and_retire():
    body = ["retires: [r9 r8]", "## Requirements", "### a", "retired: [r1, r2]", "retires: [r3 r1, b-c#r5 r2]",
            "#### [g3] Three", "- [r3] yes.", "```given", "retires: [r3 r7]", "```", "### b-c", "#### [g5] Five",
            "- [r5] also.", "### a model", "- [r6] no."]
    assert spec_requirement_history.written(body) == (
        {"a#r3": ("Three", "- [r3] yes.\n"), "b-c#r5": ("Five", "- [r5] also.\n")}, [("a#r3", "a#r1"), ("b-c#r5", "a#r2")])


def ungrouped(shop):
    """The shop whose item and capability hold each requirement under its own heading, in no group (i1760)."""
    lay = layout.default(shop)
    item, kitchen = lay.backlog / "i1.md", lay.capability("kitchen")
    item.write_text(re.sub(r"#### \[g\d\] (.*)\n- (\[r\d\]) ", r"#### \2 \1\n", item.read_text()))
    text = kitchen.read_text().partition("### [r2]")[0]
    kitchen.write_text(text + "### [r2] A drawer opened gives its spoon\n%s\nserves: stir-soup\n" % P.LINE)
    P.commit(shop)


def test_a_requirement_in_no_group_links_the_item_the_batch_and_the_python_files_that_brought_it(shop):
    without_reasons(shop)
    ungrouped(shop)
    assert {"i1", "batch-4", "utensils/spoon.py"} <= set(opens(opened(shop, "kitchen#r2")))
    gone = opened(shop, "kitchen#r5").artifact      # retired, its words the item's
    assert (gone.title, gone.text) == ("A drawer is slammed", P.SLAMMED + "\n")


def test_the_page_of_an_item_links_its_requirement_in_no_group(shop):
    ungrouped(shop)
    page = opened(shop, "i1")
    assert {"kitchen#r2", "kitchen#r5"} <= set(opens(page))
    data = A.read(shop, "i1")[1]
    said = [(data["text"][m["start"] - 1:m["end"] + 1], m["opens"]) for m in data["mentions"]]
    assert ("[r2]", "kitchen#r2") in said and ("[r5]", "kitchen#r5") in said


def test_the_words_of_a_requirement_in_no_group_are_those_the_file_last_held(shop):
    kitchen = layout.default(shop).capability("kitchen")
    now = kitchen.read_text()
    kitchen.write_text(now.partition("### [r2]")[0] + "### [r1] Named alone\nWhen named, the kitchen service shall\n"
                       "keep the name.\n\n### [r2] Opened\n%s\n" % P.LINE)
    P.commit(shop)
    kitchen.write_text(now)
    P.commit(shop)
    artifact = opened(shop, "kitchen#r1").artifact
    assert (artifact.title, artifact.text) == (
        "Named alone", "When named, the kitchen service shall\nkeep the name.\n")


def test_what_the_lines_of_an_item_in_no_group_write():
    body = ["## Requirements", "### a", "#### [r3] Three", "", "When three, yes.", "```given", "x", "```",
            "#### [r4] Four", "When four, yes.", "### b", "#### [g5] Five", "- [r5] also."]
    assert spec_requirement_history.written(body)[0] == {
        "a#r3": ("Three", "When three, yes.\n"), "a#r4": ("Four", "When four, yes.\n"), "b#r5": ("Five", "- [r5] also.\n")}
    assert spec_requirement_history.held(body) == {2: "a#r3", 8: "a#r4", 12: "b#r5"}
