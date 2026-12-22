"""conversation_build, the build node of the conversation graph (i1874, i1888), with the opening of a batch stood in: a
picked item the batch does not hold is said, with why; an opening that keeps no item, or a refused go-ahead, starts no
run; no batch is opened for items none of which is ready, nor without the graph library; and the run is started in a
session of its own and not waited for."""
import subprocess
from types import SimpleNamespace

import backlog_items
import batch_start
import conversation_build
import graph_library
import pytest
import tools_grammar
from batch_pick import Pick
from plumbing import layout, plugin_home
from plumbing.shop_refused import Refused


@pytest.fixture
def items(backlog_repo):
    """The repository with the items i1 `ready` and i2 `shaped`."""
    folder = layout.located(backlog_repo).backlog
    folder.mkdir(parents=True)
    for name, status in (("i1", "ready"), ("i2", "shaped")):
        (folder / ("%s.md" % name)).write_text(
            "---\nid: item/ex.com/prod/ctx/%s\nkind: item\nstatus: %s\nprovenance: own\n---\n\n# Item %s\n" % (
                name, status, name))
    for args in (("add", "-A"), ("commit", "-q", "-m", "items")):
        subprocess.run(["git", *args], cwd=backlog_repo, check=True, capture_output=True)
    return backlog_repo


@pytest.fixture
def started(monkeypatch):
    """The runs started, in place of starting them."""
    runs = []
    monkeypatch.setattr(conversation_build, "start_run", lambda _root, batch, _kept: runs.append(batch))
    return runs


@pytest.fixture(autouse=True)
def library(monkeypatch):
    """The graph library installed, whatever this interpreter has."""
    monkeypatch.setattr(graph_library, "installed", lambda: True)


@pytest.fixture
def unopened(started, monkeypatch):
    """No batch may be opened, nor a run started."""
    monkeypatch.setattr(batch_start, "start", lambda _root: pytest.fail("a batch was opened"))
    yield
    assert not started


def opening(monkeypatch, held, pick):
    batch = held and SimpleNamespace(name="batch-3", tasks=[SimpleNamespace(item=name) for name in held])
    monkeypatch.setattr(batch_start, "start", lambda _root: (batch, pick))


def test_a_picked_item_the_batch_does_not_hold_is_said_with_why(items, started, monkeypatch):
    opening(monkeypatch, ["i1"], Pick([], [], []))
    given = conversation_build.built(items, ["i1", "i2"], items)
    assert started == ["batch-3"] and given["names"] == ["item:i1"]
    assert '- i2 "Item i2": it is shaped' in given["conversation answer"].splitlines()
    assert backlog_items.find(items, "i2").go_ahead == "granted"


def test_an_opening_that_keeps_no_item_starts_no_run_and_says_why(items, started, monkeypatch):
    opening(monkeypatch, None, Pick([], [], [(backlog_items.find(items, "i1"), ["it waits for i2"])]))
    given = conversation_build.built(items, ["i1"], items)
    assert not started and "it waits for i2" in given["conversation answer"] and "batch" not in given


def test_a_refused_go_ahead_opens_no_batch(items, started, monkeypatch):
    def refused(*_):
        raise Refused("the item's file has uncommitted changes")
    monkeypatch.setattr(conversation_build, "set_go_ahead", refused)
    monkeypatch.setattr(batch_start, "start", lambda _root: pytest.fail("a batch was opened"))
    given = conversation_build.built(items, ["i1"], items)
    assert not started and "uncommitted changes" in given["conversation answer"]


@pytest.mark.usefixtures("unopened")
def test_items_none_of_which_is_ready_open_no_batch_though_another_item_is(items):
    """batch-551's review 1 f3: i1 is ready, and a batch would build it alone."""
    given = conversation_build.built(items, ["i2"], items)
    said = given["conversation answer"]
    assert '- i2 "Item i2" is shaped' in said.splitlines() and "i1" not in said and "langgraph" not in said
    assert said.endswith("\n\nWhat do you want me to do with it?") and given["names"] == ["item:i2"]


@pytest.mark.usefixtures("unopened")
def test_a_missing_graph_library_opens_no_batch_and_an_item_not_ready_is_still_said(items, monkeypatch):
    monkeypatch.setattr(graph_library, "installed", lambda: False)
    ready = conversation_build.built(items, ["i1"], items)
    assert tools_grammar.install_command() in ready["conversation answer"] and "?" not in ready["conversation answer"]
    both = conversation_build.built(items, ["i2"], items)
    assert tools_grammar.install_command() in both["conversation answer"]
    assert '- i2 "Item i2" is shaped' in both["conversation answer"] and both["conversation answer"].endswith("?")
    assert both["reason"] == graph_library.MISSING and set(graph_library.NAMES) < set(both["names"])


def test_the_run_is_started_in_a_session_of_its_own_and_not_waited_for(tmp_path, monkeypatch):
    asked = {}

    class Started:
        def __init__(self, argv, **kwargs):
            asked.update(kwargs, argv=argv)

        def __getattr__(self, name):
            raise AssertionError("the run is %s" % name)
    monkeypatch.setattr(subprocess, "Popen", Started)
    conversation_build.start_run(tmp_path, "batch-3", tmp_path)
    assert asked["argv"][1:] == [str(plugin_home.script("work")), "--root", str(tmp_path.resolve()), "batch", "run",
                                 "batch-3", "--json"]
    assert asked["start_new_session"] and asked["stdin"] == subprocess.DEVNULL
    assert asked["stdout"].name == str(tmp_path / conversation_build.RUN)
