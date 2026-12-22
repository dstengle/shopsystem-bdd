"""An item's links by type (i1858) beside its scenarios (items r194-r209): the header's lists read back as written, a
value of another form refused, a link made twice kept once, one whose quote is gone taken out, and `--json`."""
import json
import shlex
import sys

import backlog_items
import pytest
from backlog_testing import git, state, work, write_item
from plumbing import layout, shop_files

DECISION = "---\nid: design-decision/ex.com/prod/ctx/one-form\nstatus: accepted\n---\n\n# One form\n"


def item_file(repo, name="b1"):
    return repo / backlog_items.rel_of(repo, name)


def with_header(repo, lines):
    path = item_file(repo)
    path.write_text(path.read_text().replace("depends_on: []\n", "depends_on: []\n" + lines))
    git(repo, "add", "-A")
    git(repo, "commit", "-qm", "b1 linked")


def with_decision(repo):
    folder = layout.located(repo).decisions
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "0007-one-form.md").write_text(DECISION)
    git(repo, "add", "-A")
    git(repo, "commit", "-qm", "a decision")


def test_every_list_of_links_reads_back_as_written():
    item = backlog_items.Item(name="i3", ident="item/x/i3", title="T", status="idea", provenance="own",
                              requests=("q1", "q2"), quotes=("quote-1",),
                              decisions=("design-decision/one-form",))
    text = backlog_items.render(item)
    assert "\nrequest: [q1, q2]\n" in text
    assert "\nquotes: [quote-1]\ndecisions: [design-decision/one-form]\n" in text
    assert backlog_items.parse(text, "i3.md") == item
    assert item.request == "q1"
    older = text.replace("provenance: own\n", "").replace("request: [", "derives_from: [i1, b2]\nrequest: [")
    assert backlog_items.parse(older, "i3.md").origin == "i1"     # an item split off before i1880


@pytest.mark.parametrize("line", ["quotes: quote-1", "quotes: [q1]", "decisions: [one-form]", "derives_from: [q1]",
                                  "request: [i1]", "reports: [12]"])
def test_a_link_of_another_form_is_refused_naming_its_field(line):
    item = backlog_items.Item(name="i3", ident="item/x/i3", title="T", status="idea", provenance="own")
    text = backlog_items.render(item).replace("depends_on: []\n", "depends_on: []\n%s\n" % line)
    with pytest.raises(shop_files.Refused, match="i3.md: %s" % line.split(":")[0]):
        backlog_items.parse(text, "i3.md")


@pytest.mark.parametrize("given", ["one-form", "0007", "design-decision/one-form",
                                   "design-decision/ex.com/prod/ctx/one-form"])
def test_a_decision_is_named_by_its_short_name_however_it_is_given_and_once(backlog_repo, given):
    write_item(backlog_repo, "b1")
    with_decision(backlog_repo)
    done = work(backlog_repo, "link", "decision", "--item", "b1", "--decision", given)
    assert done.returncode == 0, done.stderr
    assert backlog_items.find(backlog_repo, "b1").decisions == ("design-decision/one-form",)
    before = state(backlog_repo)
    assert work(backlog_repo, "link", "decision", "--item", "b1", "--decision", given).returncode == 0
    assert state(backlog_repo) == before


def test_a_link_to_a_quote_that_is_gone_is_still_taken_out(backlog_repo):
    write_item(backlog_repo, "b1")
    with_header(backlog_repo, "quotes: [quote-4, quote-5]\n")
    done = work(backlog_repo, "unlink", "--item", "b1", "--quote", "quote-4")
    assert done.returncode == 0, done.stderr
    assert backlog_items.find(backlog_repo, "b1").quotes == ("quote-5",)


@pytest.mark.parametrize("said", [
    "GraphQL: Could not resolve to an issue or pull request with the number of 7. (repository.issue)",
    "GraphQL: Could not resolve to a Repository with the name 'ex/mistyped'. (repository)"])
def test_a_report_of_no_issue_or_no_repository_is_refused_naming_it(backlog_repo, tmp_path, monkeypatch, said):
    write_item(backlog_repo, "b1")
    stand_in = tmp_path / "no_such_gh.py"
    stand_in.write_text("import sys\nsys.exit(%r)\n" % said)
    monkeypatch.setenv("SHOPSYSTEM_WORK_GH", shlex.join([sys.executable, str(stand_in)]))
    before = state(backlog_repo)
    url = "https://github.com/ex/mistyped/issues/7"
    done = work(backlog_repo, "link", "report", "--item", "b1", "--report", url)
    assert done.returncode != 0
    assert "there is no report %s" % url in done.stderr
    assert state(backlog_repo) == before


def test_unlink_takes_one_thing(backlog_repo):
    write_item(backlog_repo, "b1")
    before = state(backlog_repo)
    assert "one of the arguments" in work(backlog_repo, "unlink", "--item", "b1").stderr
    assert "not allowed with" in work(backlog_repo, "unlink", "--item", "b1", "--quote", "quote-1", "--decision",
                                      "one-form").stderr
    assert state(backlog_repo) == before


def test_json_gives_every_link_by_type(backlog_repo):
    write_item(backlog_repo, "b1")
    write_item(backlog_repo, "b2", depends_on="b1")
    with_header(backlog_repo, "quotes: [quote-4]\n")
    links = json.loads(work(backlog_repo, "show", "b1", "--json").stdout)["content"]["item"]["links"]
    assert links == {"depends_on": [], "quotes": ["quote-4"], "decisions": [], "reports": [],
                     "requests": [], "depended_on_by": ["b2"], "merged_into": [], "epic": [], "batches": []}
