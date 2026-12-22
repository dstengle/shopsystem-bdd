"""backlog_scratch (items r246, i1359): `work ready` lays the item on a scratch copy last and refuses it, naming the
line and its scenario, while a scenario of a new line passes there; one whose scenario fails, or whose line retires
another, is readied; a run that stops before any scenario warns and refuses nothing; the bar's refusal comes first,
with no scratch copy made; and the worktree is gone afterwards."""
import re
import shutil

import backlog_items
import backlog_moves
import backlog_scratch
import pytest
import spec_modules
from backlog_testing import git, state, work, write_item
from plumbing import layout, plugin_home
from plumbing.shop_refused import Refused
from test_backlog_lines import ABANDON, FROBNICATE

TITLE = "An initiative is abandoned"
FIXTURE = layout.located(layout.located(plugin_home.PLACE).script_tests / "fixtures" / "domain-model").spec
RATED = {"value": "high-value", "urgency": "low-urgency", "size": "small"}
ARCHIVED = ("\n## Requirements\n\n### notebook\n\n%s#### [r10] An active note archived is kept\nWhile a note is `active`, "
            "when the person archives the note, the notes service shall keep the note.\n")
STEPS = """from pytest_bdd import given, parsers, scenarios, then, when

scenarios(__import__("os").path.abspath("features/work-queue.feature"))


@given(parsers.re(".*"))
@when(parsers.re(".*"))
def _step():
    pass


@then(parsers.re(".*"))
def _then():
    assert %s
"""


@pytest.fixture
def shaped(ready_repo):
    write_item(ready_repo, "b1", status="shaped")
    return ready_repo


def bound(repo, tmp_path, text):
    """`[batch] tests` that run a test module holding `text`, committed."""
    test = tmp_path / "bound" / "test_bound_steps.py"
    test.parent.mkdir()
    test.write_text(text)
    path = layout.located(repo).delivery
    path.parent.mkdir(exist_ok=True)
    path.write_text("[batch]\ntests = 'python3 -m pytest -q -p work_items -p no:cacheprovider %s'\n" % test)
    git(repo, "add", "-A")
    git(repo, "commit", "-q", "-m", "the tests")


def line(repo, *args):
    done = work(repo, "line", "b1", *args)
    assert done.returncode == 0, done.stderr


def trees(repo):
    return len(git(repo, "worktree", "list").splitlines())


def test_a_line_whose_scenario_passes_is_named_and_nothing_is_changed(shaped, tmp_path):
    bound(shaped, tmp_path, STEPS % "True")
    line(shaped, "--into", "work-queue", "--group", TITLE, ABANDON)
    before = state(shaped)
    with pytest.raises(Refused) as refused:
        backlog_moves.ready(shaped, "b1")
    assert 'work-queue#r5: its scenario "%s" passes' % TITLE in str(refused.value)
    assert refused.value.reason == "scenario succeeding in a scratch copy"
    assert refused.value.names == ["requirement:work-queue#r5", "scenario:%s" % TITLE]
    assert state(shaped) == before and trees(shaped) == 1


def test_a_refusal_names_the_line_by_the_id_the_item_holds(shaped, tmp_path):
    """i1892: a merged batch took the item's `r5`, so the scratch copy holds the line under another id."""
    bound(shaped, tmp_path, STEPS % "True")
    line(shaped, "--into", "work-queue", "--group", TITLE, ABANDON)
    path = layout.located(shaped).capability("work-queue")
    assert "\nretired: []\n" in path.read_text()
    path.write_text(path.read_text().replace("\nretired: []\n", "\nretired: [r5]\n", 1))
    git(shaped, "commit", "-q", "-am", "another r5")
    with pytest.raises(Refused) as refused:
        backlog_moves.ready(shaped, "b1")
    assert refused.value.names == ["requirement:work-queue#r5", "scenario:%s" % TITLE]
    assert 'work-queue#r5: its scenario "%s" passes' % TITLE in str(refused.value)
    assert "[r5]" in backlog_items.find(shaped, "b1").sections["Requirements"]


def test_an_item_whose_graph_line_passes_is_readied(shaped, tmp_path):
    """items r246: a line a graph declaration holds is built by the lay, so its passing scenario refuses nothing; the
    same line of no graph is refused."""
    shutil.copytree(FIXTURE, layout.located(shaped).spec, dirs_exist_ok=True)
    index = layout.located(shaped).index
    index.write_text(re.sub(r"(?m)^id: .*$", "id: bounded-context/ex.com/prod/ctx", index.read_text(), count=1))
    model = spec_modules.path(shaped, "notes")
    model.write_text(model.read_text().replace("\n```", "\ngraph notes.archive\n```"))
    bound(shaped, tmp_path, STEPS.replace("work-queue", "notebook") % "True")
    write_item(shaped, "b1", status="shaped", **RATED, body=ARCHIVED % "graph: [r10 notes.archive]\n\n")
    item, warnings = backlog_moves.ready(shaped, "b1")
    assert item.status == "ready" and not any("could not be run" in w for w in warnings), warnings
    write_item(shaped, "b1", status="shaped", **RATED, body=ARCHIVED % "")
    with pytest.raises(Refused) as refused:
        backlog_moves.ready(shaped, "b1")
    assert refused.value.reason == backlog_scratch.REASON


def test_a_line_whose_scenario_fails_is_readied(shaped, tmp_path):
    bound(shaped, tmp_path, STEPS % "False")
    line(shaped, "--into", "work-queue", "--group", TITLE, ABANDON)
    item, warnings = backlog_moves.ready(shaped, "b1")
    assert item.status == "ready" and not any("could not be run" in w for w in warnings), warnings
    assert trees(shaped) == 1


def test_a_line_that_retires_another_is_not_run(shaped, monkeypatch):
    line(shaped, "--retires", "work-queue#r1", ABANDON)
    monkeypatch.setattr(backlog_scratch, "made", lambda root: pytest.fail("a scratch copy was made"))
    assert backlog_scratch.passing(shaped, backlog_items.find(shaped, "b1")) == ([], [])


def test_a_run_that_stops_before_any_scenario_warns(shaped, tmp_path):
    bound(shaped, tmp_path, "import no_such_module\n")
    line(shaped, "--into", "work-queue", "--group", TITLE, ABANDON)
    item, warnings = backlog_moves.ready(shaped, "b1")
    assert item.status == "ready"
    assert any("could not be run" in w and TITLE in w for w in warnings), warnings
    assert trees(shaped) == 1


def test_the_bar_refuses_first_with_no_scratch_copy(shaped, monkeypatch):
    line(shaped, "--into", "work-queue", FROBNICATE)
    monkeypatch.setattr(backlog_scratch, "passing", lambda *_: pytest.fail("the scenarios were run"))
    with pytest.raises(Refused, match="is not passing"):
        backlog_moves.ready(shaped, "b1")
