"""batch_graph_run (batches r470-r475, r354, r337, i1470, i1639): what an ended graph's run is read as, its errors; the
response of a batch the graph has nothing to do on, and of one where LangGraph is missing. graph_library: LangGraph
looked for by its own graph module, and the version the plugin pins, the one the LangGraph adapter's provider contract
is kept at. The agent models of a graph compiled for a base revision: the current settings' (decision 0200)."""
import importlib.util
import json
import os
import sys
import types
from pathlib import Path

import batch_graph_run
import batch_plan
import graph_library
import pytest
from backlog_testing import git
from batches_run_paths_testing import context
from plumbing import layout, plugin_home
from plumbing.shop_refused import Refused


def ended(stdout, stderr="", returncode=0):
    return types.SimpleNamespace(stdout=stdout, stderr=stderr, returncode=returncode)


@pytest.mark.parametrize("stdout", ["", "a line", "[]", '{"outcome": null}'])
def test_a_graph_that_prints_no_outcome_is_broken_with_what_it_said_last(stdout):
    final = batch_graph_run.read(ended(stdout, "Traceback\nImportError: no graph\n", 1))
    assert final["outcome"] == "broken"
    assert batch_graph_run.errors(final) == [{"reason": batch_graph_run.ENDLESS, "names": ["ImportError: no graph"]}]


def test_a_killed_graph_is_broken_naming_its_exit():
    assert batch_graph_run.read(ended("", "", -9))["errors"][0]["names"] == ["exit -9"]


def test_a_refused_run_s_errors_are_its_own_else_its_exit_node_s():
    own = {"outcome": "refused", "errors": [{"reason": "r", "names": ["a"], "message": "r: a"}]}
    assert batch_graph_run.errors(batch_graph_run.read(ended(json.dumps(own)))) == [{"reason": "r", "names": ["a"]}]
    ends = {"outcome": "refused", "reason": "r", "names": ["task:t1"]}
    exited = {"outcome": "refused", "reason": "r", "exits": ["n2"],
              "runs": [{"id": "n1", "ends": None}, {"id": "n2", "ends": ends}]}
    assert batch_graph_run.errors(exited) == [{"reason": "r", "names": ["task:t1"]}]
    assert batch_graph_run.errors({"outcome": "done", "reason": None}) == []


@pytest.fixture
def batch(monkeypatch):
    """A batch whose status a test sets, and no graph compiled: a compile fails the test."""
    held = batch_plan.Batch("batch-1", "batch/x/batch-1", "building", "main", "0" * 40, "batch-1", None)
    monkeypatch.setattr(batch_plan, "find", lambda _root, _name: held)
    monkeypatch.setattr(batch_graph_run, "compiled", lambda *_: pytest.fail("compiled"))
    return held


@pytest.mark.parametrize("status, outcome, errors", [
    ("awaiting-merge", "done", []), ("merged", "returned", []),
    ("abandoned", "refused", [{"reason": "batch abandoned", "names": ["batch:batch-1"]}])])
def test_a_batch_with_nothing_to_run_is_answered_from_its_status(batch, monkeypatch, status, outcome, errors):
    """i1639: answered from its status, nothing compiled nor run: done awaiting its merge (r354), refused once it is
    abandoned (r337)."""
    monkeypatch.setattr(graph_library, "installed", lambda: True)
    batch.status = status
    found = batch_graph_run.driven(".", "batch-1")
    assert (found.outcome, found.errors) == (outcome, errors)
    assert found.content == {"batch": "batch-1", "status": status, "instruction": "stop"}


def test_a_batch_awaiting_its_merge_names_its_proposed_change(batch, monkeypatch):
    monkeypatch.setattr(graph_library, "installed", lambda: True)
    batch.status, batch.pull_request = "awaiting-merge", "https://example.com/pull/1"
    found = batch_graph_run.driven(".", "batch-1")
    assert found.outcome == "done" and found.content["names"] == ["proposed change:https://example.com/pull/1"]


def test_a_missing_library_refuses_every_batch_but_one_awaiting_its_merge(batch, monkeypatch):
    monkeypatch.setattr(graph_library, "installed", lambda: False)
    for status in ("building", "in-review"):
        batch.status = status
        with pytest.raises(Refused) as refused:
            batch_graph_run.driven(".", "batch-1")
        assert refused.value.names == list(graph_library.NAMES)
    batch.status = "abandoned"      # r337 and r472 both: the response carries both refusals
    response = batch_graph_run.driven(".", "batch-1")
    assert response.outcome == "refused"
    assert [(e["reason"], e["names"]) for e in response.errors] == [
        (batch_graph_run.ABANDONED, ["batch:batch-1"]), (graph_library.MISSING, list(graph_library.NAMES))]
    batch.status = "awaiting-merge"
    assert batch_graph_run.driven(".", "batch-1").outcome == "done"


def test_a_package_that_only_shares_langgraph_s_name_is_not_it(tmp_path, monkeypatch):
    """LangGraph's checkpoints and prebuilt agents put modules under `langgraph` with no graph of their own."""
    (tmp_path / "langgraph" / "checkpoint").mkdir(parents=True)
    monkeypatch.setenv("XDG_DATA_HOME", str(tmp_path / "data"))     # where `tools install` may have put it
    monkeypatch.setattr(sys, "path", [str(tmp_path)])
    for name in [n for n in sys.modules if n.split(".")[0] == "langgraph"]:
        monkeypatch.delitem(sys.modules, name)
    assert not graph_library.installed()


def test_the_pinned_version_is_the_provider_contract_s():
    held = list((layout.located(plugin_home.PLACE).adapters / graph_library.NAME).glob(
        "provider/**/%s/*/contract.toml" % graph_library.NAME))
    assert [p.parent.name for p in held] == [graph_library.VERSION]


def test_a_compiled_graph_s_agent_models_are_the_current_settings_not_the_base_revision_s(tmp_path):
    """Decision 0200: the specification is the base revision's, the `[agents]` the base checkout's, committed or not."""
    lay = context(tmp_path / "repo")
    os.symlink(plugin_home.HOME, lay.folder / Path(plugin_home.HOME).relative_to(plugin_home.PLACE))
    lay.delivery.parent.mkdir(parents=True, exist_ok=True)
    lay.delivery.write_text('[agents]\nimplementer = "haiku"\nreviewer = "haiku"\n')
    git(lay.folder, "add", "-A")
    git(lay.folder, "commit", "-q", "-m", "the base")
    base = git(lay.folder, "rev-parse", "HEAD").strip()
    lay.delivery.write_text('[agents]\nimplementer = "sonnet"\n')
    held = batch_plan.Batch("batch-1", "batch/x/batch-1", "building", "main", base, "batch-1", None)
    found = importlib.util.spec_from_file_location("graph", batch_graph_run.compiled(lay.folder, held))
    graph = importlib.util.module_from_spec(found)
    found.loader.exec_module(graph)
    nodes = {n["operation"]: n for n in graph.GRAPH["nodes"]}
    assert graph.chosen(nodes["implementers.build"])["model"] == "sonnet"
    assert graph.chosen(nodes["reviews.review"])["model"] == "opus"       # the default: the current settings name none
